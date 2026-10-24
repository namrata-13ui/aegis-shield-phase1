# Secure Development Policy

**Owner:** Security and IT
**Scope:** Aura Workforce employees, contractors, systems and approved service providers
**Effective date:** Draft for review
**Review date:** 12 months after approval

## Purpose
Establish measurable controls to protect the confidentiality, integrity and availability of Aura Workforce information.

## Rules
1. Changes require peer review and automated tests before production release.
2. Validate input and enforce authorization on the server, not only in the UI.
3. Pin and scan dependencies; remediate critical exploitable issues before release.
4. Secrets must be stored in an approved secret manager, never in the repository.
5. Production releases must be traceable to reviewed source and a named approver.

## Roles
- **Policy owner:** maintains the policy and reviews exceptions.
- **System owner:** implements controls and retains evidence.
- **Users:** follow the policy and report suspected violations.
- **Security:** monitors compliance and tracks remediation.

## Exceptions
Exceptions require documented business justification, named risk owner, compensating controls and an expiry date.

## Evidence and review
Evidence may include access-review records, configuration exports, test results, tickets and audit logs. Review annually and after a significant incident or architecture change.
