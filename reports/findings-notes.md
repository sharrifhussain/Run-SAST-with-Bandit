# Bandit SAST Findings

## Scan Information
Tool: Bandit
Scan Type: Static Application Security Testing
Target: app/
Total Findings: 5

## Findings

| ID | Issue | Severity |
|---|---|---|
| B404 | Subprocess import | Low |
| B105 | Hardcoded password | Low |
| B307 | Unsafe eval() | Medium |
| B602 | Shell=True | High |
| B324 | Weak MD5 hashing | High |

## Security Risks

1. B404: Subprocess requires careful security review.
2. B105: Hardcoded credentials can expose secrets.
3. B307: eval() can execute untrusted Python code.
4. B602: Shell execution can introduce command injection.
5. B324: MD5 is unsuitable for security-sensitive hashing.

## Remediation Plan

- Remove hardcoded credentials.
- Replace eval() with safe parsing.
- Avoid shell=True.
- Replace MD5 with a secure hashing approach.
- Review subprocess usage.
