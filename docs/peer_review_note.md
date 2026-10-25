# Peer Review Note – Phase 1

**Project:** Aegis Shield – Aura Workforce  
**Review date:** 24 October 2026  
**Reviewer:** Namrata Vishwakarma  
**Status:** Draft review; recommendations pending owner approval

## 1\. Access Control Policy

**Positive observations**

* Least-privilege access and documented business need are required.
* Admin access reviews are required monthly.
* Role changes and exceptions require documentation.

**Recommended improvements**

1. Explicitly require MFA for all privileged accounts.
2. Define a clear deadline for disabling or changing access after employee termination or role transfer.
3. Record the reviewer, review date, decisions, and unresolved findings for each access review.
4. Specify that denied access attempts should be logged and authorization controls tested.
5. Document exception expiry, renewal approval, and removal of expired exceptions.

## 2\. Passwords and MFA Policy

**Positive observations**

* MFA is mandatory for administrators and remote access.
* Phishing-resistant MFA is preferred for privileged users.
* Passwords must be unique and checked against known-compromised lists.
* Recovery tokens are single-use and time-limited.
* Sessions must be revocable.

**Recommended improvements**

1. Consider requiring phishing-resistant MFA for all privileged accounts, rather than only stating that it is preferred.
2. Define minimum password requirements and prohibit unnecessary periodic password changes unless compromise or risk requires them.
3. Document account lockout or throttling safeguards that balance brute-force protection with denial-of-service risks.
4. Define how suspicious-login alerts are reviewed, escalated, and recorded.
5. Specify recovery-channel verification and logging for password resets and MFA-factor changes.
6. Define exception approval, expiry, and periodic review requirements.

## Review outcome

Both policies provide a useful foundation. The recommendations above should be reviewed by the policy owner and system owners before approval. This note records proposed improvements; it does not indicate that the controls have been implemented or independently tested.

**Next action:** Share the recommendations with the policy owner, record accepted changes, and retain evidence of the review.

