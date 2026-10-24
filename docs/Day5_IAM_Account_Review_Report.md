Day 5 - IAM Account Review Report
Review date: 30 September 2026
Workbook: 03\_Data/Aegis\_Access\_Review\_Extract.xlsx

Scope and rules

* Leavers are disabled on their exit date.
* Admins must use MFA.
* Shared accounts are prohibited.
* Accounts unused for 90 days are reviewed.
* Admin role is limited to IT/security owners.

Findings

U-9002 - Admin without MFA
Evidence: Role ADMIN, mfa\_enabled N, is\_active Y.
Risk: Critical - pending validation.
Action: Verify MFA enforcement and privileged access.

U-9001 - Possible shared/generic account
Evidence: Full name is shared account; username payroll.shared@znova-demo.example.
Risk: High - pending validation.
Action: Confirm ownership and approved purpose; replace with individual identities where appropriate.

Rules not yet checked
Approval tickets, actual MFA enforcement, exception approvals, and exact offboarding timing need additional evidence. The workbook has no job-title column to verify administrator job responsibilities.

Validation vault comparison
Not performed yet. Initial findings recorded here; vault inspection remains pending.



\### Automated audit summary



The audit script generated 302 candidate findings from the access-review workbook.



| Finding type | Count |

|---|---:|

| No login for 90+ days | 290 |

| Account active on/after recorded exit date | 6 |

| Admin without MFA | 5 |

| Possible shared/generic account | 1 |



Severity distribution: 290 Medium, 7 High, 5 Critical.



Detailed candidate findings: `docs/account\_audit\_findings\_draft.csv`.



These are candidates for review, not confirmed security incidents. Validate against the source records and applicable policy before remediation.

### Recommended actions

1. **290 inactive-account candidates (Medium):** Confirm last-login records and account owners. Disable accounts only after owner and business-need verification.
2. **6 accounts active on or after recorded exit date:** Confirm employment status and exit records with HR and the account owner. Escalate confirmed discrepancies.
3. **5 admin accounts without MFA:** Verify privileged access and enable MFA in accordance with the applicable security policy.
4. **1 possible shared/generic account:** Confirm ownership and business justification; replace shared access with individual accounts where feasible.

### Validation and next steps

- Compare the candidate findings with the programme-provided validation vault when it becomes available.
- Record matched findings, missed findings, and false positives.
- Obtain the required owner or reviewer approval before remediation.
- Preserve evidence of the audit run and the validation outcome.

**Current status:** Initial automated audit completed. Validation vault comparison remains pending. The findings are candidates for review, not confirmed security incidents.

