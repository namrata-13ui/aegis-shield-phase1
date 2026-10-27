# Task 6: RBAC Permission Conflict Report

**Project:** Aura Workforce – Aegis Shield  
**Prepared by:** Namrata Vishwakarma  
**Status:** Draft for review

## 1. Conflict: Excessive Administrative Privileges

**Risk:** Giving admin privileges to HR, managers, or employees without a business need can allow unauthorised account or system changes.

**Fix:** Follow least privilege. Only approved administrators should provision accounts and manage system configuration. Privileged access must have documented approval and periodic review.

## 2. Conflict: Payroll Preparation and Approval

**Risk:** If the same person can create payroll records and independently approve the same payroll run, errors or fraudulent payments may go undetected.

**Fix:** Separate payroll preparation from approval. A designated independent approver should review and approve payroll prepared by another authorised person.

## 3. Conflict: Self-Approval of Access Requests

**Risk:** A user who can approve their own access request could grant themselves permissions without independent authorisation.

**Fix:** Prohibit self-approval. Access requests must be reviewed and approved by an authorised person other than the requester, with approval recorded for audit purposes.

## Alignment with IAM Review

The Day 5 IAM review identified candidate findings involving inactive accounts, accounts potentially active after an employee exit, administrator accounts without MFA, and a possible shared account. These findings must be validated before being treated as confirmed issues.

Recommended controls include disabling access promptly after confirmed exits, requiring MFA for administrator accounts, reviewing accounts inactive for 90 days or more, and prohibiting shared accounts.

## Validation

RBAC automated checks completed successfully:

- 3 tests passed.
- 95 permission subtests passed.
- Permission values validated as Yes, No, or Own.
- Every row containing a Yes permission has a justification.

**Note:** Automated tests validate the matrix format and justifications; they do not prove that production permissions are configured correctly.