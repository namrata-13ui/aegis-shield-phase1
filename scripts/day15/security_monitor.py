
import json
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone

# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = BASE_DIR / "evidence" / "day14" / "audit_log.jsonl"
OUTPUT_DIR = BASE_DIR / "evidence" / "day15"

ALERT_FILE = OUTPUT_DIR / "security_alerts.json"
SUMMARY_FILE = OUTPUT_DIR / "security_monitor_summary.txt"

# Monitoring rules
MONITORED_ACTIONS = {
    "SALARY_UPDATED": {
        "severity": "MEDIUM",
        "reason": "Sensitive employee salary record was modified."
    },
    "PAYROLL_REPORT_EXPORTED": {
        "severity": "HIGH",
        "reason": "Sensitive payroll report export requires review."
    },
    "PAYROLL_REJECTED": {
        "severity": "MEDIUM",
        "reason": "Payroll rejection event requires review."
    }
}


def load_events():
    events = []
    errors = []

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if not line.strip():
                continue

            try:
                event = json.loads(line)

                if not isinstance(event, dict):
                    raise ValueError("Event must be a JSON object")

                for field in ("event_id", "actor", "action", "timestamp"):
                    if not event.get(field):
                        raise ValueError(f"Missing field: {field}")

                events.append(event)

            except (json.JSONDecodeError, ValueError) as error:
                errors.append({
                    "line": line_number,
                    "error": str(error)
                })

    return events, errors


def monitor_events(events):
    alerts = []

    action_counts = Counter()
    actor_counts = Counter()

    for event in events:
        action = event["action"]
        actor = event["actor"]

        action_counts[action] += 1
        actor_counts[actor] += 1

        if action in MONITORED_ACTIONS:
            rule = MONITORED_ACTIONS[action]

            alerts.append({
                "event_id": event["event_id"],
                "timestamp": event["timestamp"],
                "actor": actor,
                "action": action,
                "severity": rule["severity"],
                "reason": rule["reason"],
                "source_ip": event.get("source_ip", "Unknown"),
                "status": "REQUIRES_REVIEW"
            })

    return alerts, action_counts, actor_counts


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    if not INPUT_FILE.exists():
        print("ERROR: Audit log file not found:", INPUT_FILE)
        return

    events, errors = load_events()

    alerts, action_counts, actor_counts = monitor_events(events)

    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source_file": str(INPUT_FILE),
        "total_events": len(events),
        "total_alerts": len(alerts),
        "invalid_lines": len(errors),
        "alerts": alerts,
        "validation_errors": errors
    }

    with ALERT_FILE.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    summary = [
        "AEGIS SHIELD - DAY 15 SECURITY MONITORING",
        "=" * 48,
        f"Total events processed: {len(events)}",
        f"Total alerts generated: {len(alerts)}",
        f"Invalid log entries: {len(errors)}",
        "",
        "ACTION COUNTS:"
    ]

    for action, count in sorted(action_counts.items()):
        summary.append(f"{action}: {count}")

    summary.extend(["", "ACTOR ACTIVITY:"])

    for actor, count in sorted(actor_counts.items()):
        summary.append(f"{actor}: {count} events")

    summary.extend(["", "SECURITY ALERTS:"])

    for alert in alerts:
        summary.append(
            f"[{alert['severity']}] "
            f"{alert['action']} | "
            f"Actor: {alert['actor']} | "
            f"Event ID: {alert['event_id']}"
        )

    summary.extend([
        "",
        "Note: Alerts indicate events requiring review.",
        "They do not independently prove malicious activity."
    ])

    SUMMARY_FILE.write_text(
        "\n".join(summary) + "\n",
        encoding="utf-8"
    )

    print("\nDAY 15 SECURITY MONITORING COMPLETED")
    print("-" * 40)
    print("Events processed:", len(events))
    print("Alerts generated:", len(alerts))
    print("Invalid entries:", len(errors))
    print("\nGenerated files:")
    print(ALERT_FILE)
    print(SUMMARY_FILE)


if __name__ == "__main__":
    main()
