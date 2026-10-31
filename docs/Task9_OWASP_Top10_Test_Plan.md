\# Task 9: OWASP Top 10 Assessment



\*\*Application:\*\* OWASP Juice Shop  

\*\*Target:\*\* http://127.0.0.1:3000  

\*\*Environment:\*\* Local training lab only  

**Status:** Manual testing in progress; A01 and A02 completed; A03-A10 pending.



\## 1. Objective



Plan and perform authorized security checks against the local Juice Shop application. Record evidence and classify each category as Found, Not Found, or Not Tested. Scanner alerts are leads that require validation, not automatically confirmed vulnerabilities.



\## 2. OWASP Top 10 Test Plan



| Category | Planned local test | Expected safe result |

|---|---|---|

| A01: Broken Access Control | Check whether protected pages or another user's data can be accessed without authorization. | Unauthorized access is denied. |

| A02: Cryptographic Failures | Inspect local HTTP responses and browser storage for sensitive data exposure. | Sensitive data is appropriately protected and not unnecessarily exposed. |

| A03: Injection | Use normal application inputs to check for unexpected query or error behavior. | Input is safely handled; no unintended data access or execution. |

| A04: Insecure Design | Review a user-facing workflow for missing authorization or business-rule checks. | Security controls enforce the intended workflow. |

| A05: Security Misconfiguration | Inspect response headers, including Content-Security-Policy, and review the existing ZAP alerts. | Security settings are appropriately configured for the application. |

| A06: Vulnerable and Outdated Components | Review available application dependency/version information and existing scanner evidence. | No known vulnerable component is identified in the reviewed evidence. |

| A07: Identification and Authentication Failures | Check login failure handling, session behavior, and logout access using a test account. | Authentication and session controls behave securely. |

| A08: Software and Data Integrity Failures | Review available dependency and application integrity information; do not alter deployed components. | Integrity controls and trusted update practices are documented. |

| A09: Security Logging and Monitoring Failures | Observe whether safe test events produce relevant application or lab logs, where accessible. | Security-relevant events are logged appropriately without exposing secrets. |

| A10: Server-Side Request Forgery (SSRF) | Review relevant URL-fetching features, if present, without targeting external or internal third-party systems. | Server-side requests are restricted to approved destinations. |



\## 3. Existing Scanner Evidence



The existing file `evidence/zap-findings-summary.md` reports:



1\. Content Security Policy (CSP) Header Not Set â€” Medium risk; requires validation.

2\. Cross-Domain Misconfiguration â€” Medium risk; validate whether wildcard CORS exposes sensitive data.

3\. Modern Web Application â€” Informational; not a confirmed vulnerability.



These are existing scanner alerts, not results of the manual tests planned above.



\## 4. Result Recording Rules



\- \*\*Found:\*\* A reproducible issue is observed and supported by evidence.

\- \*\*Not Found:\*\* The specified test was performed and did not demonstrate the issue.

\- \*\*Not Tested:\*\* The test was not performed, could not be performed, or lacked sufficient evidence.



\## 5. Evidence



Save screenshots, sanitized request/response excerpts, and test notes under `evidence/`. Do not include passwords, session tokens, or other secrets.



\## 6. Threat Model Mapping



Map each validated finding to the most relevant scenario in `docs/threat\_register.csv`. A mapping is a relationship to the design threat, not proof that the threat has been exploited.



### A01: Broken Access Control - Test Result

**Result:** Not Found

**Observation:** While logged out, accessing the administration page returned HTTP 403 Forbidden. The application displayed an access-denied message.

**Evidence:** `evidence/day9_A01_access_control.png`

\
### A02: Cryptographic Failures - Test Result

**Result:** Found

**Observation:** The authentication token was stored in browser Local Storage. During an earlier JWT inspection, the decoded payload was observed to contain a password hash. JWT payloads are encoded, not encrypted, so sensitive information in the payload can be read by anyone who obtains the token.

**Evidence:** `evidence/day9_A02_local_storage_token.png`

**Security Impact:** Exposure of authentication tokens and password hashes may increase the risk of account compromise.

**Limitation:** The screenshot confirms token storage in Local Storage. The password-hash observation is based on the earlier JWT inspection. No token value or password hash is included in this report.

### A03: Injection - Test Result

**Result:** Not Found (for tested search input only)

**Observation:** Normal search input apple returned results. A single-quote input also returned search results. No SQL error message or page crash was observed.

**Evidence:** `evidence/day9_A03_injection_search.png`

**Limitation:** These basic search checks do not establish that the application is free from injection vulnerabilities. Further testing is required.

### A04: Insecure Design - Test Result

**Result:** Potential Observation - Further Validation Required

**Observation:** The basket contained Apple Juice priced at 11.99. The displayed total price was 1.99. Checkout opened the Add New Address form, which displayed required-field validation messages for Country and Address when left empty. No order or payment was submitted.

**Evidence:** `evidence/day9_A04_checkout_validation.png`

**Limitation:** The price difference requires further verification. The checkout validation observed does not by itself establish an insecure design vulnerability.

### A05: Security Misconfiguration - Test Result

**Result:** Potential Misconfiguration - Further Validation Required

**Observation:** The Juice Shop homepage returned HTTP 200. The response included `Access-Control-Allow-Origin: *`, `X-Content-Type-Options: nosniff`, and `X-Frame-Options: SAMEORIGIN`. Content-Security-Policy and Strict-Transport-Security headers were not present in this homepage response.

**Evidence:** `evidence/day9_A05_security_headers.png`

**Limitation:** This check covers only the homepage response. The wildcard CORS header and missing security headers require endpoint/context review; these observations alone do not confirm an exploitable vulnerability.

### A06: Vulnerable and Outdated Components - Test Result

**Result:** Inconclusive - Further Validation Required

**Observation:** The OWASP Juice Shop image metadata identified application version 20.3.0. The Node.js runtime reported version v24.21.0. The package manifest listed 64 production dependencies and 50 development dependencies. The original package-lock.json was collected for evidence.

**Audit Limitation:** Online npm audit could not retrieve security advisories because of intermittent DNS errors. Offline audit reported zero vulnerabilities, but this does not establish that dependencies are free from known vulnerabilities. A separate temporary audit copy reported 47 vulnerabilities after a forced fix operation; that result is not treated as a verified finding for the original dependency set.

**Evidence:** `evidence/day9_A06_original_package-lock.json`

**Conclusion:** Dependency vulnerability status remains unverified. A successful online audit of the original lockfile is required.

### A07: Identification and Authentication Failures - Test Result

**Result:** Basic Checks Recorded - Further Validation Required

**Observation:** A login attempt using invalid credentials returned HTTP 401 Unauthorized with the generic message `Invalid email or password.` Five additional controlled failed login attempts also returned HTTP 401. No HTTP 429 rate-limit response was observed during these five attempts.

**Evidence:** `evidence/day9_A07_failed_login_rate.png`

**Limitation:** This limited test does not establish whether rate limiting, account lockout, or other anti-automation controls are absent. Further testing with an authorized test account and a controlled request schedule is required.

### A08: Software and Data Integrity Failures - Test Result

**Result:** Basic Integrity Metadata Check Passed - Further Validation Required

**Observation:** The original package-lock file (lockfile version 3) was reviewed. A total of 1,350 dependencies were checked. No missing integrity fields and no non-HTTPS resolved package sources were found.

**Evidence:** `evidence/day9_A06_original_package-lock.json`

**Limitation:** This metadata check does not prove that packages are safe, untampered, or free from malicious code. Package provenance, signatures, and build pipeline security require further validation.

### A09: Security Logging and Monitoring Failures - Test Result

**Result:** Inconclusive - Further Validation Required

**Observation:** A controlled invalid-login request returned HTTP 401. A Docker log review immediately afterward returned no output for the selected time window.

**Evidence:** `evidence/day9_A09_logging_check.txt`

**Limitation:** Empty Docker log output does not prove that logging is disabled. Container logging configuration, application log destination, and monitoring/alerting require further validation.

### A10: Server-Side Request Forgery (SSRF) - Test Result

**Result:** Not Tested - Further Review Required

**Observation:** The reviewed project folder contains Docker configuration and lab rules, but no Juice Shop application source code or confirmed URL-fetching feature was identified. No SSRF request was performed.

**Evidence:** `05_Lab_and_Samples/docker-compose.lab.yml` and `05_Lab_and_Samples/LAB_RULES.md`

**Limitation:** The running Docker image was not inspected for all possible URL-fetching features. SSRF protections could not be validated. The separate invalid-product-ID 404 observation is not an SSRF test.

## 7. Payroll Application Reflection



Broken Access Control can be especially dangerous in a payroll application because it may allow unauthorized users to view or modify employee salary and bank records. Actual impact depends on the system's controls and the issue demonstrated by testing.


