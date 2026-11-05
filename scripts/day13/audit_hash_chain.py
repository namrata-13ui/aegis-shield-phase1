import json
import hashlib
from datetime import datetime, timezone
from pathlib import Path

LOG_FILE = Path(__file__).with_name("audit_log.jsonl")


def calculate_hash(data):
    canonical = json.dumps(data, sort_keys=True)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def add_audit_event(action, user, details):
    previous_hash = "GENESIS"

    if LOG_FILE.exists():
        lines = LOG_FILE.read_text(encoding="utf-8").splitlines()
        if lines:
            previous_hash = json.loads(lines[-1])["hash"]

    event = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "action": action,
        "user": user,
        "details": details,
        "previous_hash": previous_hash
    }

    event["hash"] = calculate_hash(event)

    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(event) + "\n")

    print("Audit event recorded successfully.")


def verify_audit_log():
    previous_hash = "GENESIS"

    if not LOG_FILE.exists():
        print("Audit log not found.")
        return

    with LOG_FILE.open(encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            event = json.loads(line)
            stored_hash = event.pop("hash")

            if event["previous_hash"] != previous_hash:
                print(f"FAILED: Chain mismatch at line {number}")
                return

            if stored_hash != calculate_hash(event):
                print(f"FAILED: Tampering detected at line {number}")
                return

            previous_hash = stored_hash

    print("SUCCESS: Audit log integrity verified.")


if __name__ == "__main__":
    add_audit_event("LOGIN", "namrata", "Successful login")
    add_audit_event("FILE_ACCESS", "namrata", "Accessed project report")
    verify_audit_log()