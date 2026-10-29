# Task 7: Authentication Test Report

**Project:** Aegis Shield
**Prepared by:** Namrata Vishwakarma
**Date:** 28 October 2026
**Environment:** Local OWASP Juice Shop Lab

## 1. Objective
To test basic authentication functionality in the authorised local lab environment.

## 2. Test Results

| Test ID | Test Case | Observation | Status |
|---|---|---|---|
| AUTH-01 | Weak Password | Application accepted weak password `12345` during registration. | Potential weakness observed |
| AUTH-02 | Invalid Login | Incorrect password displayed Invalid email or password. | Tested |
| AUTH-03 | Logout and Access Control | After logout, Account menu displayed Login; Administration returned HTTP 403. | PASS - protected-route denial; session invalidation pending |
| AUTH-04 | Password Reset | Password changed successfully and login with new password worked. | Tested |
| AUTH-05 | Session Expiry | The currently issued JWT payload was inspected in the browser. The exp claim was absent. Server-side expiry enforcement and the reported six-hour lifetime could not be independently verified. | Inconclusive - further verification required |

## 3. Evidence
- `evidence/task7_auth02_failed_login.png`
- `evidence/task7_auth03_logout_access_denied.png`
- `evidence/task7_auth05_password_reset.png`

## 4. AUTH-03 Details
After logout, the Account menu displayed Login. Accessing `http://localhost:3000/#/administration` returned HTTP 403. This supports expected access-control behavior but does not independently prove session-token invalidation.

## 5. Conclusion
Weak-password acceptance was observed. Invalid-login handling and password reset were tested. Administration access was blocked after logout. Session-token invalidation and session expiry require further verification.

**Result:** PASS â€” local Juice Shop session-token removal verified.

**Test steps:**
1. Logged in to the local Juice Shop application.
2. Checked `localStorage.getItem('token') !== null`; result was `true`.
3. Logged out using the applicationâ€™s Logout option.
4. Repeated the same check; result was `false`.

**Evidence:** Record the login and logout results in the test evidence. The token value was not exposed or stored in the report.

**Note:** This confirms that the client-side token was removed on logout. Protected-route denial should be recorded separately as access-control evidence.



Protected-route denial: PASS.
After logout, accessing /#/administration returned
403 Forbidden: "You are not allowed to access this page!"
