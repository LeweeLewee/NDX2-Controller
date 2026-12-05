import Foundation
import Security
import CryptoKit

struct KeychainFailure: Error {
    let status: OSStatus
}

struct TLSFailure: Error {
    let networkCode: Int
    let trustStep: String // selected only from local constant labels
    let trustCode: Int?
    var message: String {
        "Certificate or TLS verification failed (URL \(networkCode); \(trustStep)" +
        (trustCode.map { " \($0)" } ?? "") + ")."
    }
}

struct PairingFailure: Error {
    enum Stage: String {
        case savedEnrollment = "Read saved enrollment"
        case existingEnrollment = "Existing enrollment"
        case input = "Check address and trust"
        case savePending = "Save pending enrollment"
        case connect = "Connect to bridge"
        case response = "Validate bridge reply"
        case savePaired = "Save paired enrollment"
    }
    let stage: Stage
    let cause: Error
    var message: String {
        let detail: String
        if let error = cause as? TLSFailure {
            detail = error.message
        } else if let error = cause as? KeychainFailure {
            detail = "Keychain status \(error.status)."
        } else if let error = cause as? URLError {
            switch error.code {
            case .timedOut: detail = "Connection timed out."
            case .cannotConnectToHost, .cannotFindHost: detail = "Bridge address could not be reached."
            case .notConnectedToInternet: detail = "Network unavailable; check Wi-Fi and Local Network permission."
            case .serverCertificateUntrusted, .serverCertificateHasBadDate, .serverCertificateHasUnknownRoot,
                 .serverCertificateNotYetValid, .secureConnectionFailed:
                detail = "Certificate or TLS verification failed (URL \(error.code.rawValue))."
            case .appTransportSecurityRequiresSecureConnection: detail = "iOS transport policy rejected the connection."
            default: detail = "Network error \(error.code.rawValue)."
            }
        } else if stage == .existingEnrollment {
            detail = "A saved or pending enrollment already exists."
        } else if let error = cause as? BridgeFailure, error == .unauthenticated {
            detail = "Bridge rejected the code; it may be incorrect or expired."
        } else {
            detail = "Could not complete this step."
        }
        // Never include localizedDescription/userInfo: these can contain URLs or secrets.
        return "\(stage.rawValue): \(detail)" +
            ([.savePending, .connect, .response, .savePaired, .existingEnrollment].contains(stage)
             ? " Check bridge enrollment before forgetting or retrying." : "")
    }
}

struct TrustReplacementFailure: Error {
    let stage: String
    let cause: Error
    var message: String {
        let detail: String
        if let error = cause as? TLSFailure { detail = error.message }
        else if let error = cause as? KeychainFailure { detail = "Keychain status \(error.status)." }
        else if let error = cause as? URLError { detail = "Network error \(error.code.rawValue)." }
        else if cause as? BridgeFailure == .unauthenticated { detail = "Bridge rejected the saved pairing." }
        else if cause as? BridgeFailure == .expired { detail = "A fresh player snapshot could not be verified." }
        else if stage == "Read saved pairing" { detail = "No usable paired enrollment; local recovery is required." }
        else { detail = "Verification could not complete." }
        return stage + ": " + detail + " Saved binding retained."
    }
}

struct Enrollment: Codable, Equatable {
    var origin: URL
    var anchors: [Data]
    var state: String
    var device: String?
    var credential: String?
    var trustGeneration: Int?
    var trustDigest: String {
        SHA256.hash(data: anchors.reduce(into: Data()) { $0.append($1) }).map { String(format: "%02x", $0) }.joined()
    }
    func renewing(_ update: JSONValue) throws -> Enrollment {
        guard state == "paired", credential != nil,
              let generation = update["generation"].number,
              generation > (trustGeneration ?? 0), generation <= 2147483647,
              let pem = update["trust_pem"].text, pem.utf8.count <= 8192,
              let digest = update["sha256"].text else { throw BridgeFailure.invalidResponse }
        let next = try Self.certificates(Data(pem.utf8))
        guard next.count <= 4, Set(next).count == next.count,
              Set(anchors).isSubset(of:Set(next)) else { throw BridgeFailure.invalidResponse }
        var candidate = self
        candidate.anchors = next; candidate.trustGeneration = generation
        guard candidate.trustDigest == digest else { throw BridgeFailure.invalidResponse }
        return candidate
    }
    static func origin(_ text: String) throws -> URL {
        guard let c = URLComponents(string: text), c.scheme == "https", c.host != nil,
              c.user == nil, c.password == nil, c.query == nil, c.fragment == nil,
              c.path.isEmpty || c.path == "/", let url = c.url else { throw BridgeFailure.notConfigured }
        return url
    }
    static func certificates(_ raw: Data) throws -> [Data] {
        guard raw.count <= 65536 else { throw BridgeFailure.oversized }
        if SecCertificateCreateWithData(nil, raw as CFData) != nil { return [raw] }
        let pem = String(decoding: raw, as: UTF8.self)
        let result = pem.components(separatedBy: "-----BEGIN CERTIFICATE-----").dropFirst().compactMap { part -> Data? in
            guard let body = part.components(separatedBy: "-----END CERTIFICATE-----").first,
                  let data = Data(base64Encoded: body.filter { !$0.isWhitespace }),
                  SecCertificateCreateWithData(nil, data as CFData) != nil else { return nil }
            return data
        }
        guard !result.isEmpty, result.count <= 8 else { throw BridgeFailure.notConfigured }
        return result
    }
}

enum SecureEnrollment {
    private static let query: [String: Any] = [kSecClass as String: kSecClassGenericPassword,
        kSecAttrService as String: "StillWater.bridge", kSecAttrAccount as String: "enrollment-v1"]
    static func load() throws -> Enrollment? {
        guard !RuntimeMode.demoOnly else { throw BridgeFailure.notConfigured }
        var q = query; q[kSecReturnData as String] = true
        var item: CFTypeRef?
        let status = SecItemCopyMatching(q as CFDictionary, &item)
        if status == errSecItemNotFound { return nil }
        guard status == errSecSuccess else { throw KeychainFailure(status:status) }
        guard let data = item as? Data, data.count <= 100000 else { throw BridgeFailure.notConfigured }
        let record = try JSONDecoder().decode(Enrollment.self, from: data)
        guard try Enrollment.origin(record.origin.absoluteString).host == record.origin.host,
              !record.anchors.isEmpty, record.anchors.count <= 8,
              record.anchors.allSatisfy({ SecCertificateCreateWithData(nil, $0 as CFData) != nil }),
              ["pending", "paired", "revoked"].contains(record.state) else { throw BridgeFailure.notConfigured }
        return record
    }
    static func save(_ value: Enrollment) throws {
        guard !RuntimeMode.demoOnly else { throw BridgeFailure.notConfigured }
        let data = try JSONEncoder().encode(value)
        let attrs: [String: Any] = [kSecValueData as String: data,
            kSecAttrAccessible as String: kSecAttrAccessibleAfterFirstUnlockThisDeviceOnly]
        let status = SecItemUpdate(query as CFDictionary, attrs as CFDictionary)
        if status == errSecItemNotFound {
            var q = query; attrs.forEach { q[$0.key] = $0.value }
            let added = SecItemAdd(q as CFDictionary, nil)
            guard added == errSecSuccess else { throw KeychainFailure(status:added) }
        } else if status != errSecSuccess { throw KeychainFailure(status:status) }
    }
    static func renew(expected: Enrollment, candidate: Enrollment) throws {
        // No await between comparison and persistence: stale clients cannot undo
        // revocation, a manual replacement, or forgetting on the main actor.
        guard try load() == expected else { throw BridgeFailure.notConfigured }
        try save(candidate)
    }
    static func forget() throws {
        guard !RuntimeMode.demoOnly else { throw BridgeFailure.notConfigured }
        let status = SecItemDelete(query as CFDictionary)
        guard status == errSecSuccess || status == errSecItemNotFound else { throw KeychainFailure(status:status) }
    }
}

final class PinnedTrust: NSObject, URLSessionDelegate, URLSessionTaskDelegate {
    private var record: Enrollment
    private let recordLock = NSLock()
    func update(_ value: Enrollment) { recordLock.lock(); record = value; recordLock.unlock() }
    private let diagnosticLock = NSLock()
    private var diagnosticStep = "trust callback not reached"
    private var diagnosticCode: Int?
    init(_ record: Enrollment) { self.record = record }
    private func note(_ step: String, _ code: Int? = nil) {
        diagnosticLock.lock(); defer { diagnosticLock.unlock() }
        diagnosticStep = step; diagnosticCode = code
    }
    func resetDiagnostic() { note("trust callback not reached") }
    func failure(_ error: URLError) -> TLSFailure {
        diagnosticLock.lock(); defer { diagnosticLock.unlock() }
        return TLSFailure(networkCode:error.code.rawValue,trustStep:diagnosticStep,trustCode:diagnosticCode)
    }
    func urlSession(_ session: URLSession, didReceive challenge: URLAuthenticationChallenge,
                    completionHandler: @escaping (URLSession.AuthChallengeDisposition, URLCredential?) -> Void) {
        evaluate(challenge, completionHandler:completionHandler)
    }
    func urlSession(_ session: URLSession, task: URLSessionTask, didReceive challenge: URLAuthenticationChallenge,
                    completionHandler: @escaping (URLSession.AuthChallengeDisposition, URLCredential?) -> Void) {
        evaluate(challenge, completionHandler:completionHandler)
    }
    private func evaluate(_ challenge: URLAuthenticationChallenge,
                          completionHandler: @escaping (URLSession.AuthChallengeDisposition, URLCredential?) -> Void) {
        recordLock.lock(); let record = self.record; recordLock.unlock()
        note("trust callback reached")
        guard challenge.protectionSpace.authenticationMethod == NSURLAuthenticationMethodServerTrust,
              challenge.protectionSpace.host.lowercased() == record.origin.host?.lowercased(),
              let trust = challenge.protectionSpace.serverTrust else {
            note("challenge identity rejected"); completionHandler(.cancelAuthenticationChallenge, nil); return
        }
        let certificates = record.anchors.compactMap { SecCertificateCreateWithData(nil, $0 as CFData) }
        guard !certificates.isEmpty, certificates.count == record.anchors.count else {
            note("imported anchors invalid"); completionHandler(.cancelAuthenticationChallenge, nil); return
        }
        let policy = SecPolicyCreateSSL(true, challenge.protectionSpace.host as CFString)
        let steps: [(String, () -> OSStatus)] = [
            ("SSL policy", { SecTrustSetPolicies(trust, policy) }),
            ("imported anchors", { SecTrustSetAnchorCertificates(trust, certificates as CFArray) }),
            ("exclusive anchors", { SecTrustSetAnchorCertificatesOnly(trust, true) }),
            ("local chain", { SecTrustSetNetworkFetchAllowed(trust, false) })
        ]
        for (label, apply) in steps {
            let status = apply()
            guard status == errSecSuccess else {
                note(label,Int(status)); completionHandler(.cancelAuthenticationChallenge, nil); return
            }
        }
        var error: CFError?
        guard SecTrustEvaluateWithError(trust, &error) else {
            note("certificate evaluation",error.map { CFErrorGetCode($0) })
            completionHandler(.cancelAuthenticationChallenge, nil); return
        }
        note("certificate accepted")
        completionHandler(.useCredential, URLCredential(trust: trust))
    }
    func urlSession(_ session: URLSession, task: URLSessionTask, willPerformHTTPRedirection response: HTTPURLResponse,
                    newRequest request: URLRequest, completionHandler: @escaping (URLRequest?) -> Void) { completionHandler(nil) }
}

@MainActor final class BridgeClient: BridgeTransport {
    private var record: Enrollment
    private let trust: PinnedTrust
    private let session: URLSession
    private let persistRevocation: Bool
    private var legacySnapshots = false
    private var operation: (id: UUID, task: Task<Data,Error>)?
    init(_ record: Enrollment, persistRevocation: Bool = true) {
        self.record = record; self.persistRevocation = persistRevocation; trust = PinnedTrust(record)
        let config = URLSessionConfiguration.ephemeral
        config.urlCache = nil; config.httpCookieStorage = nil; config.urlCredentialStorage = nil
        config.httpShouldSetCookies = false; config.requestCachePolicy = .reloadIgnoringLocalCacheData
        config.timeoutIntervalForRequest = 7; config.timeoutIntervalForResource = 8
        config.waitsForConnectivity = false; config.httpMaximumConnectionsPerHost = 1
        config.tlsMinimumSupportedProtocolVersion = .TLSv12
        session = URLSession(configuration: config, delegate: trust, delegateQueue: nil)
    }
    func cancel() { operation?.task.cancel(); operation = nil }
    func post(_ path: String, body: Data, authenticated: Bool) async throws -> Data {
        guard !RuntimeMode.demoOnly else { throw BridgeFailure.notConfigured }
        guard operation == nil else { throw BridgeFailure.busy }
        guard body.count <= 8192, ["v1/request", "v1/pair"].contains(path) else { throw BridgeFailure.oversized }
        if authenticated {
            guard record.state == "paired", let token = record.credential,
                  token.range(of: "^[A-Za-z0-9_-]{32,128}$", options: .regularExpression) != nil else { throw BridgeFailure.notConfigured }
        }
        var req = URLRequest(url: record.origin.appendingPathComponent(path))
        req.httpMethod = "POST"; req.httpBody = body
        req.setValue("application/json", forHTTPHeaderField: "Content-Type")
        if authenticated { req.setValue("Bearer " + (record.credential ?? ""), forHTTPHeaderField: "Authorization") }
        let id = UUID()
        let task = Task { try await self.receive(req,authenticated:authenticated) }
        operation = (id,task)
        defer { if operation?.id == id { operation = nil } }
        return try await withTaskCancellationHandler(operation:{ try await task.value },onCancel:{ task.cancel() })
    }
    private func receive(_ req: URLRequest, authenticated: Bool) async throws -> Data {
        try Task.checkCancellation()
        trust.resetDiagnostic()
        let bytes: URLSession.AsyncBytes
        let response: URLResponse
        // AsyncBytes owns a task-level delegate path. Bind the same verifier
        // explicitly so this request cannot fall back to system-only trust.
        do { (bytes, response) = try await session.bytes(for: req, delegate: trust) }
        catch let error as URLError {
            try Task.checkCancellation()
            switch error.code {
            case .serverCertificateUntrusted, .serverCertificateHasBadDate, .serverCertificateHasUnknownRoot,
                 .serverCertificateNotYetValid, .secureConnectionFailed, .cancelled:
                throw trust.failure(error)
            default: throw error
            }
        }
        try Task.checkCancellation()
        guard let http = response as? HTTPURLResponse else { throw BridgeFailure.invalidResponse }
        if http.statusCode == 401 {
            if authenticated && persistRevocation { record.state = "revoked"; record.credential = nil; try SecureEnrollment.save(record) }
            throw BridgeFailure.unauthenticated
        }
        guard http.statusCode == 200, http.expectedContentLength <= 32768,
              http.mimeType == "application/json" else { throw BridgeFailure.invalidResponse }
        // Consume the bounded body on the generic executor, away from UI updates.
        // The task-level trust delegate above and cancellation remain unchanged.
        do { return try await Self.collect(bytes) }
        catch { cancel(); throw error }
    }
    nonisolated private static func collect(_ bytes: URLSession.AsyncBytes) async throws -> Data {
        var raw = Data(); raw.reserveCapacity(32768)
        for try await byte in bytes {
            try Task.checkCancellation()
            guard raw.count < 32768 else { throw BridgeFailure.oversized }
            raw.append(byte)
        }
        return raw
    }
    func send(_ request: BridgeRequest) async throws -> BridgeReply {
        var wire = request
        if request.action == "snapshot" && !legacySnapshots {
            wire = BridgeRequest("snapshot", ["trust_generation":.int(record.trustGeneration ?? 0)], id:request.request_id)
        }
        var raw = try await post("v1/request", body: wire.encoded(), authenticated: true)
        var reply = try BridgeReply.decode(raw, for:wire)
        // Old Windows fallback stays usable. Retry only this rejected read.
        if request.action == "snapshot" && !legacySnapshots && reply.outcome == "rejected" &&
            reply.error["code"].text == "INVALID_ACTION" {
            legacySnapshots = true
            raw = try await post("v1/request", body:request.encoded(), authenticated:true)
            reply = try BridgeReply.decode(raw, for:request)
        }
        if request.action == "snapshot", reply.outcome == "observed", !reply.fixture,
           reply.data["trust_update"] != .null, persistRevocation {
            try Task.checkCancellation()
            // Update arrived through current pinned TLS and authenticated envelope.
            // Bad optional metadata must not interrupt otherwise valid playback reads.
            if let candidate = try? record.renewing(reply.data["trust_update"]) {
                try SecureEnrollment.renew(expected:record,candidate:candidate)
                record = candidate; trust.update(candidate)
            }
        }
        return reply
    }
    static func pair(origin: String, certificate: Data, code: String) async throws -> Enrollment {
        guard !RuntimeMode.demoOnly else { throw BridgeFailure.notConfigured }
        var stage = PairingFailure.Stage.savedEnrollment
        do {
            let saved = try SecureEnrollment.load()
            stage = .existingEnrollment
            guard saved == nil else { throw BridgeFailure.notConfigured }
            stage = .input
            guard !code.isEmpty, code.utf8.count <= 256 else { throw BridgeFailure.notConfigured }
            var pending = Enrollment(origin: try Enrollment.origin(origin), anchors: try Enrollment.certificates(certificate), state: "pending")
            stage = .savePending
            try SecureEnrollment.save(pending) // durable before the one-use code is sent; never automatically re-pair
            let client = BridgeClient(pending)
            stage = .connect
            let raw = try await client.post("v1/pair", body: JSONEncoder().encode(["code": code]), authenticated: false)
            stage = .response
            struct Paired: Decodable { let device: String; let credential: String }
            let reply = try JSONDecoder().decode(Paired.self, from: raw)
            guard reply.device.range(of: "^[0-9a-f]{24}$", options: .regularExpression) != nil,
                  reply.credential.range(of: "^[A-Za-z0-9_-]{32,128}$", options: .regularExpression) != nil else { throw BridgeFailure.invalidResponse }
            pending.state = "paired"; pending.device = reply.device; pending.credential = reply.credential
            stage = .savePaired
            try SecureEnrollment.save(pending)
            return pending
        } catch { throw PairingFailure(stage:stage,cause:error) }
    }
    static func replaceTrust(_ certificate: Data) async throws -> Enrollment {
        var stage = "Read saved pairing"
        do {
            guard !RuntimeMode.demoOnly else { throw BridgeFailure.notConfigured }
            guard var candidate = try SecureEnrollment.load(), candidate.state == "paired" else { throw BridgeFailure.notConfigured }
            stage = "Read imported trust"
            candidate.anchors = try Enrollment.certificates(certificate)
            stage = "Verify bridge snapshot"
            let probe = BridgeClient(candidate, persistRevocation: false), started = ProcessInfo.processInfo.systemUptime
            let r = try await probe.send(BridgeRequest("snapshot"))
            guard r.outcome == "observed", let valid = r.data["valid_for_ms"].number, (1...5000).contains(valid),
                  let age = r.data["age_ms"].number, age >= 0, age + valid <= 5000,
                  ProcessInfo.processInfo.systemUptime < started + Double(valid) / 1000 else { throw BridgeFailure.expired }
            stage = "Save verified trust"
            try SecureEnrollment.save(candidate)
            return candidate
        } catch { throw TrustReplacementFailure(stage:stage,cause:error) }
    }
}
