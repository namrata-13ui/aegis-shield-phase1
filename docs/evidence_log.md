
|Task|Evidence needed|Current state|
|-|-|-|
|Day 1|Worksheet screenshot; summary table/chart|Worksheet prepared; capture screenshot locally|
|Day 2|Diagram; first 10 threat rows|Diagram and 25-row register prepared|
|Day 3|Policy list; peer feedback note|10 policy drafts prepared; peer review still required|
|Day 4|Both targets running; loopback-only proof|Config and guide prepared; run locally and capture actual screenshots|
|Day 5|Findings table; audit findings CSV; IAM review report; validation-vault missed-items note|Audit run against original workbook; 302 candidate findings generated; report updated; validation vault comparison and missed-items note pending|

Do not mark evidence as captured until you have actually generated it. Remove fisctional/example data from screenshots if required by programme rules.

## Day 4 - Local Lab Evidence

* `evidence/day4-docker-containers.txt` - Both containers running; ports bound to 127.0.0.1.

* `evidence/day4-juice-shop-localhost.html` - Juice Shop response saved; HTTP 200 verified.
* `evidence/day4-dvwa-final-page.html` - DVWA final page saved; HTTP 200 verified.
* `evidence/day4-juice-shop-localhost.html.txt` - Juice Shop HTTP status verification note.
* `evidence/day4-dvwa-localhost-status.txt` - DVWA HTTP status verification note.

## Day 5 - IAM Audit Evidence

* `evidence/day5-iam-audit-summary.txt` - Automated IAM audit summary; 302 candidate findings recorded; validation vault comparison pending.
* `docs/validation_vault_missed_items_note.md` - Validation vault unavailable during project-folder search; comparison pending.
* `docs/Day5_IAM_Account_Review_Report.md` - IAM review report prepared; findings remain candidates pending validation.

* `evidence/day4-juice-shop-status.txt` - Juice Shop HTTP 200 response documented.
* `evidence/day4-dvwa-status.txt` - DVWA HTTP 302 redirect to login.php documented.





## Screenshot Evidence - 2026-10-24

- `evidence/day4-juice-shop-localhost.png` - Juice Shop screenshot captured using Chrome headless mode.
- `evidence/day4-dvwa-localhost.png` - DVWA screenshot captured using Chrome headless mode.

## Data Classification Review

- `docs/data_classification_review.md` - Preliminary review of 20 difficult decisions; data-owner confirmation pending.
- Policy review action tracker created; 11 recommendations awaiting owner review.
