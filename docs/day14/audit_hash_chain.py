import json
import hashlib
import shutil
from datetime import datetime, timezone
from pathlib import Path

# Day 14 - Aegis Shield Audit Hash Chain

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "03_Data"
EVIDENCE_DIR = BASE_DIR / "evidence" / "day14"

INPUT_FILE = DATA_DIR / "payroll_audit_events.csv"
OUTPUT_FILE = EVIDENCE_DIR / "audit_log.jsonl"
BACKUP_FILE = EVIDENCE_DIR / "audit_log_backup.jsonl"


def calculate_hash(event):
    """Generate SHA-256 hash for an audit event."""
    event_data = {
        key: value
        for key, value in event.items()
        if key != "current_hash"
    }
    canonical_data = json.dumps(
        event_data, sort_keys=True, separators=(",", ":")
    )
    return hashlib.sha256(canonical_data.encode("utf-8")).hexdigest()


def create_hash_chain(events):
    """Add event IDs, timestamps and linked hashes."""
    previous_hash = "GENESIS"

    for index, event in enumerate(events, start=1):
        event["event_id"] = str(index)

        if not event.get("timestamp"):
            event["timestamp"] = datetime.now(
                timezone.utc
            ).isoformat()

        event["previous_hash"] = previous_hash
        event["current_hash"] = calculate_hash(event)

        previous_hash = event["current_hash"]

    return events


def verify_hash_chain(events):
    """Verify event hashes and chain continuity."""
    previous_hash = "GENESIS"

    for index, event in enumerate(events, start=1):
        if event.get("event_id") != str(index):
            return False, f"Invalid event ID at record {index}"

        if event.get("previous_hash") != previous_hash:
            return False, f"Previous hash mismatch at record {index}"

        expected_hash = calculate_hash(event)

        if event.get("current_hash") != expected_hash:
            return False, f"Tampering detected at record {index}"

        previous_hash = event["current_hash"]

    return True, "Hash chain integrity verified"


def main():
    EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

    if not INPUT_FILE.exists():
        print

("ERROR: Audit CSV file not found:", INPUT_FILE)
        return

    import csv

    with INPUT_FILE.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        events = list(reader)

    if not events:
        print("ERROR: No audit events found.")
        return

    events = create_hash_chain(events)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        for event in events:
            file.write(json.dumps(event) + "\n")

    with OUTPUT_FILE.open("r", encoding="utf-8") as file:
        saved_events = [json.loads(line) for line in file if line.strip()]

    valid, message = verify_hash_chain(saved_events)

    if valid:
        shutil.copy2(OUTPUT_FILE, BACKUP_FILE)

    print("\n=== DAY 14 AUDIT HASH CHAIN ===")
    print("Total events:", len(saved_events))
    print("SHA-256 generation: SUCCESS")
    print("Event ID validation:", "SUCCESS" if valid else "FAILED")
    print("Hash-chain verification:", message)
    print("Backup:", "CREATED" if BACKUP_FILE.exists() else "NOT CREATED")
    print("Output file:", OUTPUT_FILE)
    print("Backup file:", BACKUP_FILE)


if __name__ == "__main__":
    main()