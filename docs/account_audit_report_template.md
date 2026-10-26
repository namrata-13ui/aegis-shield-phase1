# Day 5 — IAM Account Review Report

**Review date:** 30 September 2026
**Workbook:** `03_Data/Aegis_Access_Review_Extract.xlsx`
**Source worksheet:** `users_review`
**Review status:** Candidate findings identified; final validation pending.

## 1. Scope and rules

- Leavers are disabled on their exit date.
- Admins must use MFA.
- Shared accounts are prohibited.
- Accounts unused for 90 days are reviewed.
- Admin role is limited to IT/security owners.

## 2. Audit checks and results

The source workbook contains 747 records with unique user IDs. The draft findings CSV contains 302 candidate findings. All finding IDs matched source records, with no duplicate finding IDs.

| Finding category | Count | Risk in draft | Validation status |
|---|---:|---|---|
| No login for 90+ days | 290 | Medium | All dates are more than 90 days before the review date; all 290 accounts are marked inactive. Confirm review and retention requirements. |
| Account active on/after recorded exit date | 6 | High | Source records show resigned status, active account status, and a last-login date after the recorded exit date. Confirm with HR and identity-system records. |
| Admin without MFA | 5 | Critical | Source records show ADMIN role, active status, and MFA disabled. Confirm the applicable policy and actual MFA enforcement. |
| Possible shared/generic account | 1 | High | The username and display name indicate a possible shared account. Confirm ownership and business justification. |
| **Total candidate findings** | **302** | — | **Final validation pending** |

## 3. Exit-date candidates

The following six records are marked Resigned and active in the source extract. Their last-login date is recorded as 12 September 2026, after the listed exit date.

| User ID | Recorded exit date | Account active | MFA enabled |
|---|---|---|---|
| U-0116 | 3 June 2026 | Y | N |
| U-0152 | 29 July 2026 | Y | N |
| U-0565 | 8 April 2026 | Y | N |
| U-0583 | 31 July 2026 | Y | N |
| U-0598 | 6 April 2026 | Y | N |
| U-0630 | 19 June 2026 | Y | N |

**Recommended action:** Confirm exit dates with authoritative HR records, verify account status, and follow the approved deactivation and incident-handling process if unauthorized access is confirmed.

## 4. Admin accounts without MFA

| User ID | Username | Department | Employment status |
|---|---|---|---|
| U-0099 | sanjay.kumar@znova-demo.example | Finance & Accounts | Active |
| U-0267 | rajesh.patel@znova-demo.example | Customer Support | Active |
| U-0554 | girish.kamath@znova-demo.example | Customer Support | Active |
| U-0597 | ekta.murthy@znova-demo.example | Customer Support | Active |
| U-9002 | admin.backup@znova-demo.example | Executive | Missing |

**Recommended action:** Confirm authorized administrator ownership and the applicable MFA policy. Investigate and remediate any verified exception using the approved process. Confirm the missing employment-status value for U-9002.

## 5. Possible shared/generic account

| User ID | Username | Display name | Employment status |
|---|---|---|---|
| U-9001 | payroll.shared@znova-demo.example | (shared account) | Missing |

**Recommended action:** Identify the accountable owner, verify business justification, and determine whether the account violates the prohibition on shared accounts. Document the decision and approved remediation.

## 6. Rules not fully verified by the workbook

The source extract alone does not establish whether:

- HR exit records and identity-system records have been independently confirmed.
- MFA is actually enforced at authentication time.
- An approval ticket exists for an account or exception.
- Any exception approval is valid and current.
- Administrator access is restricted to authorized IT/security owners.
- Dormant-account review, retention, or deletion requirements have been completed.
- The possible shared account has an approved exception or accountable owner.

These items require independent evidence and reviewer decisions.

## 7. Validation vault comparison

The validation vault at `unlock_AS-05` has not yet been compared with the initial findings. No claims are made about planted issues missed, false positives, or vault coverage. Complete this comparison only after recording the initial findings and following the programme's authorized procedure.

## 8. Outstanding actions

1. Obtain HR and identity-system confirmation for the six exit-date candidates.
2. Confirm MFA policy requirements and administrator ownership.
3. Investigate the possible shared account and missing employment-status values.
4. Confirm the required handling of the 290 dormant-account candidates.
5. Record evidence, reviewer decisions, remediation owners, and completion dates.
6. Complete peer review and inspect evidence files for secrets or personal data.
7. Perform the validation vault comparison if the programme provides authorized access.
8. Verify the programme's submission requirements before marking this report final.

**Conclusion:** The initial audit identified 302 candidate findings. Source ID matching and the dormant-account date checks were completed. Independent validation, policy review, and remediation confirmation remain outstanding. These candidates are not classified as confirmed security incidents solely on the basis of the workbook.
