
"""Audit the Aura Workforce access-review workbook (fictional training data).
Validate potential findings against the workbook README and context.
"""

import sys
from pathlib import Path
import pandas as pd

if len(sys.argv) != 2:
    raise SystemExit(
        "Usage: python scripts/audit_accounts.py "
        "<Aegis_Access_Review_Extract.xlsx>"
    )

path = Path(sys.argv[1])

if not path.exists():
    raise SystemExit(f"File not found: {path}")

# Load workbook
users = pd.read_excel(path, sheet_name="users_review")

print("Columns found:", list(users.columns))

# Normalize column headers
users.columns = [
    str(column).strip().lower().replace(" ", "_")
    for column in users.columns
]

review_date = pd.Timestamp("2026-09-30")

print(f"\nLoaded {len(users)} account rows.")
print(f"Review date: {review_date.date()}")
print("\nValidate field meanings against the README before finalizing findings.")

# Map script aliases to actual workbook columns
aliases = {
    "user_id": "user_id",
    "status": "employment_status",
    "is_active": "is_active",
    "exit_date": "exit_date",
    "last_login": "last_login_at",
    "role": "role",
    "mfa_enabled": "mfa_enabled",
    "account_name": "username",
}

missing = [
    column for column in aliases.values()
    if column not in users.columns
]

if missing:
    print("\nRequired columns not found:", missing)
    raise SystemExit(2)

findings = []


def add(mask, rule, risk, action):
    """Record candidate findings for manual review."""
    mask = mask.fillna(False)

    for _, row in users[mask].iterrows():
        findings.append({
            "user_id": row[aliases["user_id"]],
            "rule_broken": rule,
            "evidence": str(row.to_dict()),
            "risk_rating": risk,
            "recommended_action": action,
        })


# Normalize employment status
status = (
    users[aliases["status"]]
    .astype("string")
    .str.strip()
    .str.lower()
)

active_value = (
    users[aliases["is_active"]]
    .astype("string")
    .str.strip()
    .str.lower()
)

is_active = active_value.isin(
    ["true", "1", "yes", "y", "active", "enabled"]
)

exit_dates = pd.to_datetime(
    users[aliases["exit_date"]],
    errors="coerce"
)

# Rule 1: Account remains active on/after recorded exit date
add(
    is_active
    & exit_dates.notna()
    & (exit_dates <= review_date),
    "Account active on/after recorded exit date",
    "High",
    "Verify employment and exit records. Confirm account state; "
    "disable access if unauthorized and document the decision."
)

# Rule 2: No login for 90 or more days
last_login = pd.to_datetime(
    users[aliases["last_login"]],
    errors="coerce"
)

add(
    last_login.notna()
    & ((review_date - last_login).dt.days >= 90),
    "No login for 90+ days",
    "Medium",
    "Confirm owner and business need. Recertify or disable as "
    "appropriate; check approved service-account exceptions."
)

# Rule 3: Admin account without MFA
role = (
    users[aliases["role"]]
    .astype("string")
    .str.strip()
    .str.lower()
)

mfa = (
    users[aliases["mfa_enabled"]]
    .astype("string")
    .str.strip()
    .str.lower()
)

add(
    role.str.contains("admin", na=False)
    & mfa.isin(["no", "false", "0", "disabled", "n"]),
    "Admin without MFA",
    "Critical",
    "Verify MFA status and privileged access. Remediate promptly "
    "if MFA is genuinely disabled."
)

# Rule 4: Possible shared or generic account
name = (
    users[aliases["account_name"]]
    .astype("string")
    .str.strip()
    .str.lower()
)

add(
    name.str.contains(
        r"shared|common|team|generic",
        regex=True,
        na=False
    ),
    "Possible shared/generic account",
    "High",
    "Confirm account ownership and approved purpose. Replace "
    "shared access with individual identities where appropriate."
)

# No job-title rule: workbook has no job_title column.
# Do not substitute department_name because it means something different.

# Create findings report
out = pd.DataFrame(
    findings,
    columns=[
        "user_id",
        "rule_broken",
        "evidence",
        "risk_rating",
        "recommended_action",
    ],
)

output_path = Path("docs/account_audit_findings_draft.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

out.to_csv(output_path, index=False)

# Display results
print(
    "\nEmployment status values:",
    sorted(status.dropna().astype(str).unique())
)

print("\nPotential findings:", len(out))

if len(out):
    print(out.to_string(index=False))
else:
    print("No potential findings under the current rules.")

print(f"\nDraft findings saved to: {output_path}")
print("Review each finding against the README and source records.")
print("These are candidates for review, not confirmed security incidents.")
