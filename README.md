# Aegis Shield — Phase 1 Foundation

**Track:** Aura Workforce by Growmar · Cyber Security Track
**Participant:** Namrata Vishwakarma (edit if needed)
**Phase:** 1 — Foundation (Days 1–5)

## Repository layout
- `03_Data/` — data classification workbook (169 columns)
- `docs/` — summaries, threat model, threat register, policies, lab guide and audit template
- `docs/policies/` — 10 measurable policy drafts
- `05_Lab_and_Samples/` — local-only vulnerable lab configuration and rules
- `scripts/` — account audit starter script
- `06_Templates/` — threat-model and policy templates
- `evidence/` — place genuine screenshots and test outputs here
- `hub/` — project index and progress notes

## Current status
Day 1 workbook and summary are prepared. Days 2–3 are draft deliverables. Day 4 requires local execution and screenshots. Day 5 requires the original access-review extract and validation-vault comparison. This kit does not claim that local lab execution, peer review, GitHub publishing, collaborator invitation or vault validation has already happened.

## Quick start
1. Review `03_Data/Aegis_Data_Classification_Worksheet.xlsx` and confirm classifications with the data owner.
2. Read `docs/threat_model.md`, inspect `docs/threat_register.csv` and refine risk rankings.
3. Review the 10 policy drafts; get peer feedback on at least two.
4. Read `05_Lab_and_Samples/LAB_RULES.md` before running the lab. Start/stop commands are in `docs/lab_setup_guide.md`.
5. Place the programme-provided `Aegis_Access_Review_Extract.xlsx` at `03_Data/` and run `python scripts/audit_accounts.py 03_Data/Aegis_Access_Review_Extract.xlsx`. Check script column aliases against the README sheet first. Record findings before opening the validation vault.

## Git commands
```bash
git init
git add .
git commit -m "Prepare Aegis Shield Phase 1 foundation artifacts"
git tag phase-1
```
After creating the private GitHub repository `aegis-shield`, connect the remote and push your branch and tag. Invite `fobesitech` as collaborator only after verifying the account name in the programme instructions.

## Safety
Fictional training project. Test only your loopback-bound lab or other systems for which you have explicit authorization.
