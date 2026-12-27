# Task 3 — Secure Coding Review

**Application reviewed:** illustrative Python login endpoint pattern  
**Language:** Python  
**Review method:** manual source review using common secure-coding principles  
**Scope:** authentication input handling, password storage, SQL access, error handling, and session handling.

## Executive summary

The example below demonstrates common insecure patterns and their safer alternatives. The accompanying `secure_demo.py` is a local educational demonstration; it does not connect to a database or authenticate real users.

## Findings and remediation

| ID | Insecure pattern | Risk | Recommended remediation |
|---|---|---|---|
| SC-01 | SQL query built using string concatenation | SQL injection may allow authentication bypass or data exposure | Use parameterized queries and least-privilege database accounts |
| SC-02 | Password stored or compared as plaintext | A database leak exposes users' passwords | Store password hashes using Argon2id, scrypt, or bcrypt with unique salts; use a maintained library |
| SC-03 | Detailed login errors reveal whether a username exists | User/account enumeration | Return a generic authentication failure message |
| SC-04 | No login throttling | Automated password guessing and credential stuffing | Add rate limits, progressive delays, monitoring, and MFA |
| SC-05 | Session identifier not rotated after login | Session fixation risk | Rotate session IDs after authentication; use secure, HttpOnly, SameSite cookies and TLS |
| SC-06 | Secrets hard-coded in source code | Credentials may leak through repositories or logs | Use a secrets manager or protected environment configuration; rotate exposed secrets |

## Example: vulnerable vs safer SQL

**Vulnerable (do not use):**
```python
query = "SELECT * FROM users WHERE username = '" + username + "'"
```

**Safer (parameterized):**
```python
cursor.execute(
    "SELECT id, password_hash FROM users WHERE username = %s",
    (username,)
)
```
The placeholder syntax depends on the database driver. Never build SQL by inserting untrusted input into the query string.

## Example: password handling

Do not use plaintext storage or a fast general-purpose hash such as plain SHA-256 for passwords. Use a maintained password-hashing library configured with Argon2id (or scrypt/bcrypt where appropriate), unique salts, and current recommended parameters. Verify passwords using the library's verification function.

## Example: safe error response

Return a consistent message such as: `Invalid username or password.` Do not reveal whether the username exists, whether the password was wrong, or whether the account is disabled. Log security-relevant events carefully without logging passwords, tokens, or other secrets.

## Validation checklist

- [ ] SQL queries use bound parameters.
- [ ] Passwords are stored using a dedicated password-hashing algorithm.
- [ ] Login failures use generic user-facing messages.
- [ ] Authentication endpoints are rate-limited and monitored.
- [ ] Session identifiers rotate after successful authentication.
- [ ] Cookies use Secure, HttpOnly, and appropriate SameSite settings.
- [ ] Secrets are not committed to source control.
- [ ] Logs do not contain passwords, session tokens, or OTPs.

## Limitations

This is a focused educational review of representative patterns, not a penetration test or audit of a production application. A real review requires the actual source code, dependency versions, deployment configuration, and threat model.
