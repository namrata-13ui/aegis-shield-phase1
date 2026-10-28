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
| AUTH-03 | Logout and Access Control | After logout, Account menu displayed Login; Administration returned HTTP 403. | Partially tested |
| AUTH-04 | Password Reset | Password changed successfully and login with new password worked. | Tested |
| AUTH-05 | Session Expiry | Session expiry was not tested. | Not tested |

## 3. Evidence
- `evidence/task7_auth02_failed_login.png`
- `evidence/task7_auth03_logout_access_denied.png`
- `evidence/task7_auth05_password_reset.png`

## 4. AUTH-03 Details
After logout, the Account menu displayed Login. Accessing `http://localhost:3000/#/administration` returned HTTP 403. This supports expected access-control behavior but does not independently prove session-token invalidation.

## 5. Conclusion
Weak-password acceptance was observed. Invalid-login handling and password reset were tested. Administration access was blocked after logout. Session-token invalidation and session expiry require further verification.
