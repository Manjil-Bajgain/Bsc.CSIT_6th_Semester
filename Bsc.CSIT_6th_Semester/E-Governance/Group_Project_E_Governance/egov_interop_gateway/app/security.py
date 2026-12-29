import hashlib
import json
from datetime import datetime

def generate_audit_hash(requesting_agency: str, providing_agency: str, pan: str, purpose: str, action: str, timestamp: datetime) -> str:
    """Generates a tamper-evident SHA-256 hash for the transaction."""
    payload = {
        "requesting_agency": requesting_agency,
        "providing_agency": providing_agency,
        "pan": pan,
        "purpose": purpose,
        "action": action,
        "timestamp": timestamp.isoformat()
    }
    encoded_str = json.dumps(payload, sort_keys=True).encode()
    return hashlib.sha256(encoded_str).hexdigest()