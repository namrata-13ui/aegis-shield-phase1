\# Task 7: Authentication Testing Report



\*\*Project:\*\* Aegis Shield  

\*\*Prepared by:\*\* Namrata Vishwakarma  

\*\*Date:\*\* 28 October 2026  

\*\*Environment:\*\* Local OWASP Juice Shop Lab



\## 1. Objective

To test basic authentication functionality in the authorised local lab environment.



\## 2. Test Results



| Test ID | Test Case | Observation | Status |

|---|---|---|---|

| AUTH-01 | Weak Password | The application accepted the weak password `12345` during registration. | Potential weakness observed |

| AUTH-02 | Invalid Login | An incorrect password displayed the message “Invalid email or password.” | Tested |

| AUTH-03 | Logout | Logout was attempted, but session invalidation was not independently verified. | Further testing required |

| AUTH-04 | Password Reset | The password was changed successfully, and login with the new password worked. | Tested |

| AUTH-05 | Session Expiry | Session expiry was not tested. | Not tested |



\## 3. Evidence

\- `evidence/task7_auth02_failed_login.png` — Screenshot of the failed-login test.



\- `evidence/task7_auth05_password_reset.png` — Screenshot of the password-reset test.

## 4. Conclusion

Basic authentication tests were performed in the local OWASP Juice Shop lab. Acceptance of a weak password was observed and should be reviewed. Logout session invalidation and session expiry require further verification.



Only observed results are documented. No unverified vulnerabilities are claimed as confirmed.



\*\*Report Status:\*\* Initial testing documented; further verification required.



