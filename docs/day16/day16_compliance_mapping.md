# Aegis Shield – Task 16: Compliance Mapping

**Review date:** 23 November 2026  
**Purpose:** Illustrative mapping of project controls to privacy principles and ISO/IEC 27001:2022 control themes.

| Control ID | Control / practice | Project evidence or status | DPDP Act 2023 – illustrative theme | GDPR-style principle | ISO/IEC 27001:2022 theme |
|---|---|---|---|---|---|
| C01 | Role-based access control | RBAC matrix and permission tests documented | Reasonable security safeguards; authorised access | Integrity and confidentiality; accountability | 5.15 Access control; 5.18 Access rights |
| C02 | Password and authentication safeguards | Weak password accepted in lab test; remediation required | Reasonable security safeguards | Integrity and confidentiality | 5.17 Authentication information; 8.5 Secure authentication |
| C03 | Audit logging | Audit events recorded in project evidence | Security safeguards and accountability | Accountability; integrity and confidentiality | 8.15 Logging; 8.17 Clock synchronisation |
| C04 | Audit log integrity / hash chain | Day 14 hash-chain verification and tamper test | Security safeguards; accountability | Integrity and confidentiality; accountability | 8.15 Logging; 8.16 Monitoring activities |
| C05 | Security monitoring and alerting | Day 15: 8 events processed, 4 alerts, 0 invalid; 7/7 validations passed | Security safeguards and breach readiness | Accountability; integrity and confidentiality | 8.16 Monitoring activities; 5.24 Incident management planning |
| C06 | File-system access restrictions | Day 14 NTFS access test evidence | Security safeguards | Integrity and confidentiality | 5.15 Access control; 8.3 Information access restriction |
| C07 | Backup and recovery | Day 14 backup copy comparison evidence | Security safeguards; availability and resilience | Integrity and availability | 8.13 Information backup; 8.14 Redundancy |
| C08 | Data minimisation | Proposed control; implementation not yet evidenced | Purpose limitation and data minimisation concepts; assess applicable DPDP requirements | Data minimisation; purpose limitation | 5.34 Privacy and protection of PII |
| C09 | Data retention and deletion | Proposed control; retention schedule not yet evidenced | Assess applicable retention and erasure obligations | Storage limitation; right to erasure where applicable | 5.33 Protection of records; 5.34 Privacy and protection of PII |
| C10 | Sensitive-data protection | Proposed encryption and restricted-export control | Reasonable security safeguards; applicable data protection obligations | Integrity and confidentiality | 8.24 Use of cryptography; 8.12 Data leakage prevention |
| C11 | Secure development and code scanning | Bandit package installation verified; scan evidence to be reviewed | Security safeguards | Integrity and confidentiality; accountability | 8.25 Secure development life cycle; 8.28 Secure coding |
| C12 | Input validation and output encoding | Threat-model controls proposed; exploit validation not evidenced | Security safeguards | Integrity and confidentiality | 8.26 Application security requirements; 8.28 Secure coding |
| C13 | Incident response and escalation | Alerts generated; response playbook not evidenced | Breach management and notification obligations require legal assessment | Accountability; integrity and confidentiality | 5.24 Incident management planning; 5.26 Response to incidents |
| C14 | Token and session security | JWT `exp` test inconclusive; validation needed | Security safeguards | Integrity and confidentiality | 8.5 Secure authentication; 8.26 Application security requirements |

## Important interpretation notes

- This is a high-level learning map, not a clause-by-clause legal analysis.
- DPDP Act obligations depend on the facts, applicable rules and commencement/implementation details. Do not claim compliance based only on this table.
- GDPR principles are used as comparative learning concepts; GDPR applicability must be assessed separately.
- ISO/IEC 27001 Annex A references are control themes, not evidence of certification or implementation.
- “Proposed” or “not yet evidenced” means the control must not be reported as fully implemented.
- Maintain evidence, owner, review date and remediation status for each control.

**Disclaimer:** This mapping is a learning exercise only, not legal advice, a legal opinion, a formal DPDP Act or GDPR compliance assessment, or ISO/IEC 27001 certification.
