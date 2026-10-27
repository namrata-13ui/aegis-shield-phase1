# IAM Validation Vault Comparison — Pending

## Audit source

Original workbook: `03_Data/Aegis_Access_Review_Extract.xlsx`

Candidate findings file: `docs/account_audit_findings_draft.csv`

The audit generated **302 candidate findings**.

## Candidate finding counts

| Rule | Count | Risk rating |
|---|---:|---|
| No login for 90+ days | 290 | Medium |
| Account active on/after recorded exit date | 6 | High |
| Admin without MFA | 5 | Critical |
| Possible shared/generic account | 1 | High |
| **Total** | **302** | |

Risk-rating totals: Medium 290, High 7, Critical 5.

## Validation status

The official validation vault or answer key was not found in the project-folder search. The file `docs/validation_vault_missed_items_note.md` is a status note, not the official vault.

## Items not yet verified

1. Candidate findings have not been compared with the official validation vault.
2. Missed findings and false positives cannot yet be determined.
3. The 302 candidate findings must not be treated as confirmed security incidents.
4. The counts describe generated candidates, not independently validated outcomes.

## Next actions

1. Obtain the official validation vault or answer key from the programme coordinator or designated project materials.
2. Compare the audit output against the official reference.
3. Record missed findings, false positives, and corrections.
4. Update the IAM review report after validation.

**Conclusion:** Validation remains pending because the official reference file is unavailable. No comparison results have been fabricated.
