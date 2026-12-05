"""Bounded, operator-provisioned public trust updates; never issues credentials."""
import hashlib
import json
from datetime import datetime, timezone


def load_trust_update(path):
    if not path.exists():
        return None
    from cryptography import x509
    from cryptography.hazmat.primitives import serialization
    if path.stat().st_size > 12000:
        raise ValueError('Trust update too large')
    value = json.loads(path.read_text())
    if (not isinstance(value, dict) or set(value) != {'generation', 'trust_pem'} or
            type(value['generation']) is not int or not 1 <= value['generation'] <= 2147483647 or
            not isinstance(value['trust_pem'], str) or len(value['trust_pem'].encode()) > 8192):
        raise ValueError('Invalid trust update')
    roots = x509.load_pem_x509_certificates(value['trust_pem'].encode())
    if not 1 <= len(roots) <= 4:
        raise ValueError('Invalid anchor count')
    now = datetime.now(timezone.utc)
    for root in roots:
        root.verify_directly_issued_by(root)
        if (not root.extensions.get_extension_for_class(x509.BasicConstraints).value.ca or
                not root.extensions.get_extension_for_class(x509.KeyUsage).value.key_cert_sign or
                root.not_valid_before_utc > now):
            raise ValueError('Invalid CA')
    # Old overlap anchors may expire; at least one replacement must remain valid.
    if not any(root.not_valid_after_utc > now for root in roots):
        raise ValueError('All anchors expired')
    der = [root.public_bytes(serialization.Encoding.DER) for root in roots]
    if len(set(der)) != len(der):
        raise ValueError('Duplicate anchor')
    return dict(value, sha256=hashlib.sha256(b''.join(der)).hexdigest())
