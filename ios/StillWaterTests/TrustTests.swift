import XCTest
@testable import StillWater

@MainActor final class TrustTests: XCTestCase {
    func testTLSFailureReportsOnlyAllowlistedDiagnosticFields() {
        let diagnostic = TLSFailure(networkCode:-1200,trustStep:"certificate evaluation",trustCode:-67818)
        let text = PairingFailure(stage:.connect,cause:diagnostic).message
        XCTAssertTrue(text.contains("URL -1200"))
        XCTAssertTrue(text.contains("certificate evaluation -67818"))
        let record = Enrollment(origin:URL(string:"https://127.0.0.1")!,anchors:[],state:"pending")
        let trust = PinnedTrust(record)
        let error = URLError(.secureConnectionFailed,userInfo:[NSLocalizedDescriptionKey:"secret"])
        XCTAssertTrue(trust.failure(error).message.contains("trust callback not reached"))
        XCTAssertFalse(trust.failure(error).message.contains("secret"))
    }

    #if STILL_WATER_LIVE_BETA
    private func fixture() throws -> [String:Any] {
        let url = try XCTUnwrap(Bundle(for:Self.self).url(forResource:"TLSProbe",withExtension:"json"))
        let values = try XCTUnwrap(JSONSerialization.jsonObject(with:Data(contentsOf:url)) as? [String:Any])
        guard values["available"] as? Bool == true else { throw XCTSkip("Loopback TLS peer is started by CI") }
        return values
    }
    private func client(_ values: [String:Any], peer: String = "valid", anchor: String = "root") throws -> BridgeClient {
        let origin = try Enrollment.origin(XCTUnwrap(values[peer] as? String))
        XCTAssertEqual(origin.host,"127.0.0.1")
        let der = try XCTUnwrap(Data(base64Encoded:XCTUnwrap(values[anchor] as? String)))
        return BridgeClient(Enrollment(origin:origin,anchors:[der],state:"pending"),persistRevocation:false)
    }
    func testURLSessionAcceptsOnlyImportedCAAndValidHost() async throws {
        let connection = try client(fixture())
        let reply = try await connection.post("v1/pair",body:Data("{\"code\":\"synthetic\"}".utf8),authenticated:false)
        XCTAssertEqual(String(decoding:reply,as:UTF8.self),"{\"synthetic_tls_probe\":true}")
    }
    func testURLSessionRejectsUnrelatedAnchor() async throws {
        let connection = try client(fixture(),anchor:"unrelated")
        do {
            _ = try await connection.post("v1/pair",body:Data("{}".utf8),authenticated:false)
            XCTFail("Accepted an unrelated root")
        } catch {
            let failure = try XCTUnwrap(error as? TLSFailure)
            XCTAssertEqual(failure.trustStep,"certificate evaluation")
            XCTAssertNotNil(failure.trustCode)
        }
    }
    func testURLSessionRejectsWrongHostEvenWithImportedCA() async throws {
        let connection = try client(fixture(),peer:"wrong-host")
        do {
            _ = try await connection.post("v1/pair",body:Data("{}".utf8),authenticated:false)
            XCTFail("Accepted a certificate for the wrong host")
        } catch {
            let failure = try XCTUnwrap(error as? TLSFailure)
            XCTAssertEqual(failure.trustStep,"certificate evaluation")
            XCTAssertNotNil(failure.trustCode)
        }
    }
    func testAutomaticTrustRenewalPreservesPairingAndAcknowledgesGeneration() async throws {
        let values = try fixture()
        let root = try XCTUnwrap(Data(base64Encoded:XCTUnwrap(values["root"] as? String)))
        let old = Enrollment(origin:try Enrollment.origin(XCTUnwrap(values["valid"] as? String)),
                             anchors:[root],state:"paired",device:String(repeating:"b",count:24),
                             credential:String(repeating:"s",count:32))
        try SecureEnrollment.save(old)
        defer { try? SecureEnrollment.forget() }
        let connection = BridgeClient(old)
        _ = try await connection.send(BridgeRequest("snapshot"))
        let saved = try XCTUnwrap(SecureEnrollment.load())
        XCTAssertEqual(saved.device,old.device); XCTAssertEqual(saved.credential,old.credential)
        XCTAssertEqual(saved.origin,old.origin); XCTAssertEqual(saved.state,"paired")
        XCTAssertEqual(saved.trustGeneration,1); XCTAssertEqual(saved.anchors.count,2)
        let second = try await connection.send(BridgeRequest("snapshot"))
        XCTAssertEqual(second.data["received_generation"].number,1)
        XCTAssertEqual(second.data["trust_update"],.null)
        // Revocation still rejects requests and persists locally after renewal.
        var revoked = saved; revoked.credential = String(repeating:"r",count:32)
        try SecureEnrollment.save(revoked)
        do { _ = try await BridgeClient(revoked).send(BridgeRequest("snapshot")); XCTFail("Accepted revoked credential") }
        catch { XCTAssertEqual(error as? BridgeFailure,.unauthenticated) }
        XCTAssertEqual(try SecureEnrollment.load()?.state,"revoked")
        XCTAssertThrowsError(try SecureEnrollment.renew(expected:saved,candidate:saved))
    }
    func testTrustRenewalRejectsRollbackRemovalAndDigestMismatch() throws {
        let values = try fixture()
        let root = try XCTUnwrap(Data(base64Encoded:XCTUnwrap(values["root"] as? String)))
        let other = try XCTUnwrap(Data(base64Encoded:XCTUnwrap(values["unrelated"] as? String)))
        let old = Enrollment(origin:URL(string:"https://127.0.0.1")!,anchors:[root],state:"paired",
                             device:String(repeating:"b",count:24),credential:String(repeating:"s",count:32))
        func update(_ certs:[Data], _ generation:Int) -> JSONValue {
            var candidate = old; candidate.anchors = certs
            let pem = certs.map { "-----BEGIN CERTIFICATE-----\n" + $0.base64EncodedString() + "\n-----END CERTIFICATE-----\n" }.joined()
            return .object(["generation":.int(generation),"trust_pem":.string(pem),"sha256":.string(candidate.trustDigest)])
        }
        let next = try old.renewing(update([root,other],1))
        XCTAssertThrowsError(try next.renewing(update([root,other],1)))
        XCTAssertThrowsError(try old.renewing(update([other],1)))
        XCTAssertThrowsError(try old.renewing(update([root,root],1)))
        XCTAssertThrowsError(try old.renewing(.object(["generation":.int(1),"trust_pem":.string("bad"),"sha256":.string("bad")])))
        var revoked = old; revoked.state = "revoked"
        XCTAssertThrowsError(try revoked.renewing(update([root,other],1)))
    }
    #endif
}
