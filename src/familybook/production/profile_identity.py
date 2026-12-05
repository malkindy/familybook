"""Versioned identity of the exact installed requirements used for evaluation."""
import hashlib
import json
from dataclasses import asdict


def profile_requirements_reference(profile_id, profile):
    properties = sorted(profile.properties, key=lambda item: item.code)
    if len({item.code for item in properties}) != len(properties):
        raise ValueError("Duplicate production requirement codes")
    payload = {
        "profile_id": profile_id,
        "name": profile.name,
        "description": profile.description,
        "printer_name": profile.printer_name,
        "properties": [asdict(item) for item in properties],
    }
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"),
                         ensure_ascii=False, allow_nan=False).encode("utf-8")
    return "production-profile:v1:sha256:" + hashlib.sha256(encoded).hexdigest()
