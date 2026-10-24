# Encryption Policy

**Owner:** Security and IT
**Scope:** Aura Workforce employees, contractors, systems and approved service providers
**Effective date:** Draft for review
**Review date:** 12 months after approval

## Purpose
Establish measurable controls to protect the confidentiality, integrity and availability of Aura Workforce information.

## Rules
1. Use TLS 1.2 or later for data in transit; disable obsolete protocol versions.
2. Encrypt Confidential and Restricted data at rest, including backups and exports.
3. Store encryption keys separately from encrypted data and restrict key administration.
4. Rotate or revoke exposed keys immediately and document the incident.
5. Do not hard-code credentials, tokens or keys in source code or logs.

## Roles
- **Policy owner:** maintains the policy and reviews exceptions.
- **System owner:** implements controls and retains evidence.
- **Users:** follow the policy and report suspected violations.
- **Security:** monitors compliance and tracks remediation.

## Exceptions
Exceptions require documented business justification, named risk owner, compensating controls and an expiry date.

## Evidence and review
Evidence may include access-review records, configuration exports, test results, tickets and audit logs. Review annually and after a significant incident or architecture change.
