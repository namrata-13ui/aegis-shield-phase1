import json
import hashlib
import shutil
import csv

from datetime import datetime, timezone
from pathlib import Path

# ==========================================
# DAY 14 - AEGIS SHIELD AUDIT HASH CHAIN
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "03_Data"
EVIDENCE_DIR = BASE_DIR / "evidence" / "day14"

INPUT_FILE = DATA_DIR / "payroll_audit_events.csv"
OUTPUT_FILE = EVIDENCE_DIR / "audit_log.jsonl"
BACKUP_FILE = EVIDENCE_DIR / "audit_log_backup.jsonl"


# ==========================================
# 1. SHA-256 HASH GENERATION
# ==========================================

def calculate_hash(event):

    event_data = {
        key: value
        for key, value in event.items()
        if key != "current_hash"
    }

    canonical_data = json.dumps(
        event_data,
        sort_keys=True,
        separators=(",", ":")
    )

    return hashlib.sha256(
        canonical_data.encode("utf-8")
    ).hexdigest()


# ==========================================
# 2. CREATE HASH CHAIN
# ==========================================

def create_hash_chain(events):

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


# ==========================================
# 3. VERIFY HASH CHAIN INTEGRITY
# ==========================================

def verify_hash_chain(events):

    previous_hash = "GENESIS"

    for index, event in enumerate(events, start=1):

        if event.get("event_id") != str(index):
            return False, f"Invalid event ID at record {index}"

        if not event.get("timestamp"):
            return False, f"Missing timestamp at record {index}"

        if event.get("previous_hash") != previous_hash:
            return False, f"Previous hash mismatch at record {index}"

        expected_hash = calculate_hash(event)

        if event.get("current_hash") != expected_hash:
            return False, f"Tampering detected at record {index}"

        previous_hash = event["current_hash"]

    return True, "Hash chain integrity verified"


# ==========================================
# 4. LOAD AUDIT EVENTS
# ==========================================

def load_audit_events():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Audit CSV file not found: {INPUT_FILE}"
        )

    with INPUT_FILE.open(
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("CSV headers are missing")

        events = list(reader)

    if not events:
        raise ValueError("No audit events found in CSV")

    return events


# ==========================================
# 5. SAVE AUDIT LOG
# ==========================================

def save_audit_log(events):

    with OUTPUT_FILE.open(
        "w",
        encoding="utf-8"
    ) as file:

        for event in events:
            file.write(
                json.dumps(event, sort_keys=True) + "\n"
            )


# ==========================================
# 6. VERIFY SAVED AUDIT LOG
# ==========================================

def read_audit_log():

    with OUTPUT_FILE.open(
        "r",
        encoding="utf-8"
    ) as file:

        return [
            json.loads(line)
            for line in file
            if line.strip()
        ]


# ==========================================
# 7. CREATE BACKUP
# ==========================================

def create_backup():

    shutil.copy2(
        OUTPUT_FILE,
        BACKUP_FILE
    )


# ==========================================
# 8. MAIN FUNCTION
# ==========================================

def main():

    EVIDENCE_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    print("\n================================")
    print(" AEGIS SHIELD - DAY 14")
    print(" AUDIT LOGGING SECURITY TEST")
    print("================================")

    try:

        events = load_audit_events()

        print("\nTotal source events:", len(events))

        events = create_hash_chain(events)

        save_audit_log(events)

        saved_events = read_audit_log()

        valid, message = verify_hash_chain(saved_events)

        print("\nSHA-256 generation: SUCCESS")

        print(
            "Event ID validation:",
            "SUCCESS" if valid else "FAILED"
        )

        print("Hash-chain verification:", message)

        if valid:

            create_backup()

            print("Audit log backup: CREATED")

        else:

            print("Audit log backup: NOT CREATED")

        print("\nOutput file:", OUTPUT_FILE)

        print("Backup file:", BACKUP_FILE)

        print("\nDay 14 execution completed.")

    except (FileNotFoundError, ValueError, OSError, json.JSONDecodeError) as error:

        print("\nERROR:", error)


# ==========================================
# PROGRAM ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()