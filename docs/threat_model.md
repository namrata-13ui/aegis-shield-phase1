# Aura Workforce threat model (Phase 1, Day 2)

## Scope
Fictional training architecture: login, web app, API, database, payroll engine, ledger, AI layer and dashboards. Trust boundaries are shown in `threat_model_diagram.mmd`.

## Assumptions
- Internet traffic is untrusted; use HTTPS and strong identity controls.
- The company network is not automatically trusted; authenticate and authorize every service call.
- The database contains Confidential and Restricted fields classified in Day 1.
- AI is an advisory component and must not directly execute payroll or ledger actions.

## Highest-risk flows
1. API to payroll: tampering could change pay; require independent approval and auditability.
2. Database to AI/retrieval: overbroad context could expose Restricted salary/bank information.
3. Identity/admin to authorization: privilege escalation could expose or modify all sensitive records.

## Ranking method
Critical means plausible compromise could expose Restricted data or alter payroll/ledger. High means meaningful sensitive-data exposure or control bypass. Medium means bounded impact with compensating controls. Validate likelihood and impact with system owners before treating this as a formal risk acceptance.

## Threat register
See `threat_register.csv` for 25 distinct scenarios, linked assets and first mitigations. These are design hypotheses to validate, not confirmed vulnerabilities.
