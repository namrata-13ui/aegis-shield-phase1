\# Day 8 — Key Management Note



\## Objective

Protect sensitive employee salary and bank-style information using encryption and masking.



\## 1. Key Storage

In production, encryption keys should be stored in a secure Key Management Service (KMS) or Hardware Security Module (HSM). Keys must not be hardcoded in Python source code, committed to GitHub, or stored beside encrypted data without protection.



\## 2. Access Control

Only authorized applications and designated security administrators should be allowed to use or manage encryption keys. Developers and ordinary employees who only need masked information should not have direct access to the keys. Access must follow the principle of least privilege.



\## 3. Key Rotation

Keys should be rotated according to organizational security policy and whenever compromise is suspected. New encryption should use the active key. Existing data must remain recoverable through a controlled re-encryption or approved old-key access process.



\## 4. Auditing and Backup

Key usage and administrative actions should be logged. Backups and recovery procedures must be protected and tested. Suspected key compromise should trigger the organization's incident-response process.



\## 5. Encryption at Rest: Five Points

1\. Encryption at rest converts stored readable data into ciphertext.

2\. Proper key protection helps prevent someone who steals only encrypted files from reading their contents.

3\. Encryption does not prevent an authorized but malicious user from accessing plaintext.

4\. Encryption does not automatically protect data after an application decrypts or displays it.

5\. Encryption does not replace access controls, monitoring, secure key management, or encryption in transit.



\## 6. Demo Limitation

The Day 8 Python demo generates a temporary key in memory. The key is not saved to disk. This demonstrates encryption and decryption but does not implement production key storage, key rotation, or database encryption.



\## Conclusion

Sensitive data should be encrypted when stored and transmitted, masked when full values are unnecessary, and protected with strict key access controls.

