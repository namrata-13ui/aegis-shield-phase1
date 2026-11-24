# Aegis Shield – Task 16: Top Five Risk Summary

**Review date:** 23 November 2026  
**Project:** Aegis Shield – Phase 1  
**Purpose:** Prioritised business risk view based on available project threat-model scenarios and test evidence.

## Top five risks

| Priority | Risk ID | Risk | Likelihood | Impact | Score | Rating | Treatment |
|---:|---|---|---:|---:|---:|---|---|
| 1 | R01 | Weak passwords may allow account compromise | 4 | 5 | 20 | Critical | Mitigate |
| 2 | R02 | Unauthorized access / role enforcement failure | 3 | 5 | 15 | High | Mitigate |
| 3 | R03 | Privilege escalation / excessive privileges | 3 | 5 | 15 | High | Mitigate |
| 4 | R04 | Sensitive data exposure | 3 | 5 | 15 | High | Mitigate |
| 5 | R05 | Audit log tampering | 3 | 5 | 15 | High | Mitigate |

## Priority actions

1. **Authentication:** Enforce a strong password policy, rate limiting, breached-password screening and MFA where appropriate. Retest weak-password acceptance.
2. **Authorization:** Test positive and negative access for every role, resource and action. Review privileged roles and enforce least privilege.
3. **Sensitive data:** Review data flows and access paths, minimise personal data, protect exports and verify encryption where applicable.
4. **Audit integrity:** Protect audit logs from unauthorised changes, separate write/read privileges, verify hash chains and alert on integrity failures.

## What would change the ratings?

- **R01:** Likelihood may decrease after password controls are enforced and repeat tests show weak passwords are rejected. Impact depends on account privileges and accessible data.
- **R02:** Likelihood may decrease after role-by-role authorization tests pass. Impact depends on the sensitivity and volume of records reachable.
- **R03:** Likelihood may decrease after privileged-access review and privilege-boundary testing. Impact depends on the systems and permissions exposed.
- **R04:** Likelihood may decrease after data-flow, access-control and encryption checks pass. Impact depends on data sensitivity, scale and affected individuals.
- **R05:** Likelihood may decrease after protected storage, access separation and alert tests are verified. Impact depends on how critical logs are for payroll, investigations and accountability.

## Tie-break rule for equal scores

When two risks have the same numerical score, do not rely on the score alone. Treat first the risk with greater potential harm to individuals or critical business operations, more sensitive data, easier exploitability, wider exposure, more affected systems or people, weaker existing controls, or a more urgent remediation dependency. Record the reason for the chosen order.

## Evidence and limitations

The risk register distinguishes observed lab results from scenarios requiring further validation. The weak-password acceptance and audit hash-chain tamper detection are recorded as project observations. The JWT `exp` finding was inconclusive and must not be represented as a confirmed vulnerability. A 403 response for an administrative path is not proof that all authorization controls are secure. Other injection, XSS, privacy and governance entries are threat scenarios until supported by test evidence.

**Disclaimer:** This is a learning exercise, not legal advice, a legal opinion, a formal DPDP Act or GDPR compliance assessment, or ISO/IEC 27001 certification. Validate applicability and obligations with qualified professionals.
