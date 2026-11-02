\# Task 10 – Automated Scanning and Triage Report



\*\*Project:\*\* Aegis Shield  

\*\*Track:\*\* Cyber Security  

\*\*Phase:\*\* Phase 2 – Task 10  

\*\*Target:\*\* OWASP Juice Shop (Local Lab)  

\*\*Date:\*\* 02 November 2026



\## 1. Automated ZAP Scan



\- Target: `http://host.docker.internal:3000`

\- ZAP Version: 2.17.0

\- ZAP processed 93 endpoints during the baseline scan.

\- High: 0

\- Medium: 2

\- Low: 4

\- Informational: 4

\- ZAP-reported false positives: 0
This is the scanner-reported false-positive count and does not mean that all alerts were manually validated.



Evidence: `evidence/day10\_zap\_report.html`



\## 2. Nmap Scan



Command: `nmap -sV -p 3000,8081 -oN evidence/day10\_nmap\_local.txt 127.0.0.1`



| Port | State | Service / Observation |

|---|---|---|

| 3000/tcp | Open | Service fingerprint inconclusive; Juice Shop lab |

| 8081/tcp | Open | Apache httpd 2.4.25 (Debian); DVWA lab |



Evidence: `evidence/day10\_nmap\_local.txt`



\## 3. Alert Triage



| Alert | Verdict | Severity | Evidence / Recommended Action |

|---|---|---|---|

| Content Security Policy (CSP) Header Not Set | Confirmed missing header | Medium | Header absent on scanned responses; configure an appropriate CSP |

| Cross-Domain Misconfiguration | Configuration confirmed; impact needs verification | Medium | `Access-Control-Allow-Origin: \*`; restrict allowed origins where appropriate |

| COEP Header Missing or Invalid | Hardening gap | Low | Review whether COEP is required and configure appropriately |

| COOP Header Missing or Invalid | Hardening gap | Low | Review and configure an appropriate COOP policy |

| Dangerous JS Functions | Needs code review | Low | `bypassSecurityTrustHtml(` detected in two JavaScript files; review whether untrusted input can reach this function |

| Deprecated Feature Policy Header Set | Deprecated header confirmed | Low | `Feature-Policy` detected; migrate to `Permissions-Policy` |

| Modern Web Application | Informational | Informational | Modern application detection; no fix required |

| Non-Storable Content | Informational | Informational | Five requested backup paths returned HTTP 403; access was denied |

| Storable and Cacheable Content | Needs content sensitivity review | Informational | `/ftp` response may be cached; verify that it contains no sensitive data |

| Storable but Non-Cacheable Content | Informational | Informational | `max-age=0` observed; no immediate vulnerability established |



\## 4. Manual vs Automated Comparison



\- Day 9 manual testing also observed the missing CSP header.

\- Day 9 manual testing also observed wildcard CORS (`Access-Control-Allow-Origin: \*`).

\- ZAP independently reported both conditions.

\- Day 9 access-control testing observed HTTP 403 for the logged-out administration route.

\- Day 9 injection, authentication, dependency, logging and SSRF checks had limitations or inconclusive results; the ZAP baseline scan does not prove those areas secure.

\- Automated and manual testing provide complementary evidence.



\## 5. Severity-Based Prioritisation



1\. \*\*Medium – CSP:\*\* Configure a suitable Content Security Policy and test application compatibility.

2\. \*\*Medium – CORS:\*\* Restrict cross-origin access and verify whether sensitive API data is exposed.

3\. \*\*Low – Dangerous JavaScript functions:\*\* Review HTML sanitization and the use of `bypassSecurityTrustHtml`.

4\. \*\*Low – COEP and COOP:\*\* Review cross-origin isolation requirements and apply suitable headers.

5\. \*\*Low – Feature Policy:\*\* Replace the deprecated header with Permissions-Policy.

6\. \*\*Informational:\*\* Review caching behaviour and retain the 403 evidence for backup-file requests.



\## 6. Five-Line Manager Explanation



An automated ZAP baseline scan was performed against our local Juice Shop security lab.  

The scan identified two medium-risk and four low-risk alert categories, along with four informational categories.  

The main observations were missing CSP protection and a wildcard CORS configuration.  

These conditions may increase browser-side security risks and require configuration review and validation.  

Recommended actions include restricting CORS, configuring security headers and reviewing potentially unsafe JavaScript usage.



\## 7. Problems and Solutions



\- The supplied Docker Compose file did not include a ZAP service; ZAP was therefore run using a separate Docker container.

\- Nmap service identification for port 3000 was inconclusive; the result was recorded without assuming a version.

\- Some ZAP alerts require application-level validation before their impact can be confirmed.



\## 8. Learning Outcomes



Learned how to run an automated ZAP baseline scan, perform a local Nmap service scan, interpret alert severity, distinguish configuration observations from confirmed exploitability, and compare automated results with manual OWASP testing.



\## 9. Next Phase Plan



Review the identified security-header and CORS configurations, investigate JavaScript sanitization, validate caching behaviour, and perform further controlled manual testing of unresolved findings.



\*\*Evidence Files\*\*

\- `evidence/day10\_zap\_report.html`

\- `evidence/day10\_nmap\_local.txt`





### CORS Clarification
Wildcard CORS alone does not establish sensitive data exposure; verify the application's actual cross-origin access behaviour.