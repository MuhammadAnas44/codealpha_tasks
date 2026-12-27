# Task 3 — Secure Coding Review

Read `SECURITY_REVIEW.md` for the audit scope, six findings, risk explanations, safer alternatives, and remediation checklist.

Run the offline demonstration:

```bash
python secure_demo.py
```

The demo only prints examples. The vulnerable query is displayed as text and is never executed. The safer example separates SQL text from user-supplied parameters.
