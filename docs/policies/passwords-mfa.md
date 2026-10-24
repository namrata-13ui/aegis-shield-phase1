# Passwords and MFA Policy

**Owner:** Security and IT
**Scope:** Aura Workforce employees, contractors, systems and approved service providers
**Effective date:** Draft for review
**Review date:** 12 months after approval

## Purpose

Establish measurable controls to protect the confidentiality, integrity and availability of Aura Workforce information.

## Rules

1. MFA is mandatory for all administrators and remote access; phishing-resistant MFA is preferred for privileged users.
2. Passwords must be unique and checked against known-compromised password lists.
3. Authentication endpoints must apply rate limits and suspicious-login monitoring.
4. Recovery tokens must be single-use, time-limited and delivered through a verified channel.
5. Sessions must be revocable; sign-out and account disablement invalidate active sessions.

## Roles

* **Policy owner:** maintains the policy and reviews exceptions.
* **System owner:** implements controls and retains evidence.
* **Users:** follow the policy and report suspected violations.
* **Security:** monitors compliance and tracks remediation.

## Exceptions

Exceptions require documented business justification, named risk owner, compensating controls and an expiry date.

## Evidence and review

Evidence may include access-review records, configuration exports, test results, tickets and audit logs. Review annually and after a significant incident or architecture change.

