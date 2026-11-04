# Day 11 – SQL Injection, XSS and Broken Access Control Testing Report

## 1. Project Details
- Project: Aegis Shield
- Testing Environment: OWASP Juice Shop (Local Lab)
- Testing Date: 04 November 2026
- Tester: Namrata Vishwakarma

## 2. SQL Injection Testing

**Test Status:** Successful SQL Injection Login Bypass

- Tested the login functionality using a SQL injection payload.
- Authentication bypass was successful in the local lab.
- Captured login success, request payload and response screenshots.

**Evidence:**
- `evidence/day11/sqli/SQLi_Login_Success.png`
- `evidence/day11/sqli/SQLi_Request_Payload.png`
- `evidence/day11/sqli/SQLi_Response.png`

## 3. Cross-Site Scripting (XSS) Testing

**Test Status:** XSS Not Confirmed

- Tested a harmless search marker.
- The marker appeared inside the `searchValue` span element.
- DOM inspection showed the marker as plain text.
- No HTML injection or JavaScript execution was observed during the test.

**Evidence:**
- `evidence/day11/xss/XSS_Search_Result.png`
- `evidence/day11/xss/XSS_DOM_Element.png`

## 4. Broken Access Control Testing

**Test Status:** Access Properly Denied in Tested Scenario

- Opened the Administration page while logged out.
- The application returned HTTP 403.
- Message: "You are not allowed to access this page!"
- Administrative access was blocked in this test.

**Evidence:**
- `evidence/day11/bac/BAC_Admin_403.png`

## 5. Security Recommendations

1. Use parameterized SQL queries and prepared statements.
2. Implement secure authentication and authorization checks.
3. Apply context-aware output encoding to prevent XSS.
4. Validate and sanitize untrusted input.
5. Restrict administrative pages to authorized users.
6. Perform regular security testing and regression testing.

## 6. Conclusion

SQL injection login bypass was successfully reproduced in the local lab and requires remediation.

XSS was not confirmed with the tested search input. Access to the Administration page was denied for the logged-out user.

Further testing is recommended to assess the remaining attack surfaces and verify remediation.

## 7. Overall Status

- SQL Injection: Successful – Vulnerability Observed
- XSS: Not Confirmed
- Broken Access Control: Access Denied – Expected Security Behaviour
