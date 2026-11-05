\# Day 13 – Audit Logging and Hash Chain Integrity Verification



\*\*Project:\*\* Aegis Shield – Phase 3  

\*\*Module:\*\* Audit Logging and Tamper Detection  

\*\*Status:\*\* Completed – Lab Verification Passed  

\*\*Date:\*\* 05 November 2026



\## 1. Objective

To implement a Python-based audit logging mechanism using SHA-256 hashing and hash chaining to detect unauthorized modifications to audit records.



\## 2. Implementation

\- Created `scripts/day13/audit\_hash\_chain.py`.

\- Implemented SHA-256 hash generation.

\- Recorded user actions with timestamps.

\- Linked audit events using previous record hashes.

\- Implemented audit log integrity verification.



\## 3. Test Results



| Test Case | Expected Result | Actual Result |

|---|---|---|

| Audit event creation | Events recorded | Passed |

| Hash generation | SHA-256 generated | Passed |

| Log integrity verification | Verification successful | Passed |

| Record modification | Tampering detected | Passed |

| Backup restoration | Original log restored | Passed |



\## 4. Tampering Detection Evidence



Modified the recorded login event from `Successful login` to `Modified login`.



The verification script returned:



`FAILED: Tampering detected at line 1`



This confirmed that the modified record did not match its stored SHA-256 hash.



\## 5. Recovery Verification



Restored the original audit log from the backup file.



Verification output:



`SUCCESS: Audit log integrity verified.`



\## 6. Deliverables

\- `scripts/day13/audit\_hash\_chain.py`

\- `scripts/day13/audit\_log.jsonl`

\- `scripts/day13/audit\_log\_backup.jsonl`

\- `docs/day13/Day13\_Audit\_Hash\_Chain\_Report.md`



\## 7. Security Limitation

This is a laboratory demonstration. Hash chaining provides tampering detection but does not independently prevent an attacker from rewriting the entire log chain. Production deployment requires protected external storage, access controls, secure key management and independent integrity monitoring.



\## 8. Conclusion

The Day 13 audit logging and hash chain verification demonstration was completed successfully. All performed laboratory tests passed.
## 9. Payroll Audit CSV Analysis

Source file: `03_Data/payroll_audit_events.csv`

Total records analysed: 8

Fields identified:
- `event_id` – Unique event identifier
- `timestamp` – Date and time of the event
- `actor` – User who performed the action
- `action` – Action performed
- `target` – Affected record or resource
- `before` – Previous value or state
- `after` – Updated value or state
- `source_ip` – Source IP address

Action types identified:
- `EMPLOYEE_DETAILS_UPDATED`
- `PAYROLL_APPROVED`
- `PAYROLL_REJECTED`
- `PAYROLL_REPORT_EXPORTED`
- `SALARY_UPDATED`
- `SALARY_VIEWED`

## 10. Logging Specification and Security Policy

### Never-log list

The audit system must never record:
- Passwords or password hashes
- Access tokens, session tokens or API secrets
- Full bank account numbers
- Full payment card numbers or CVV
- Private cryptographic keys
- Unnecessary sensitive personal information

Sensitive values must be excluded or masked before logging.

### Retention policy

Proposed retention:
- Keep audit logs readily accessible for 1 year.
- Archive older records in protected storage.
- Retain or delete archived records according to approved company policy and applicable legal requirements.
- Securely dispose of records after the approved retention period.

This is a proposed lab policy, not a confirmed company retention rule.

### Reducing administrator deletion risk

- Restrict log deletion permissions using role-based access control.
- Send a copy of audit logs to a separate, access-controlled storage system.
- Maintain independent, protected backups.
- Monitor log access, deletion attempts and integrity verification failures.
- Use append-only or immutable storage where available.
- Separate audit administration from normal system administration.

### Audit event requirements

Each event should record who performed the action, what happened, when it happened, the affected resource, source location, and relevant before-and-after states.

Secrets must not be included in before-and-after values.

### Conclusion

The payroll audit design covers employee and payroll changes, salary views, hash-chain integrity verification, sensitive-data exclusions, retention planning and administrator deletion risk.
## 12. Security and Audit Logging Best Practices

- Passwords, authentication tokens, and other sensitive credentials must never be stored in audit logs.
- Sensitive personal and financial information must be excluded or masked.
- Audit logs must be accessible only to authorized administrators.
- Log deletion and modification must be restricted and monitored.
- Audit records must follow an approved retention policy.
- Audit log backups must be stored securely.
- SHA-256 hash chaining must be used to detect unauthorized record modifications.

