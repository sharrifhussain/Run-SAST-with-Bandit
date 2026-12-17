# Run SAST with Bandit

## Project Overview

This project demonstrates Static Application Security Testing (SAST) using **Bandit**, a Python security analysis tool.

The objective was to identify common security vulnerabilities in Python source code, analyze the findings, implement security fixes, and generate initial and final security reports.

## Tools Used

- Ubuntu Linux
- Python 3
- Bandit 1.9.4
- Git and GitHub
- Nano / VS Code

## Project Structure

```text
Bandit-SAST-Project/
├── app/
│   ├── data/
│   │   └── sample.txt
│   ├── __init__.py
│   └── security.py
├── evidence/
│   └── security-vulnerable.py
├── reports/
│   ├── bandit-initial.json
│   ├── bandit-final.json
│   └── findings-notes.md
├── .gitignore
└── README.md
```

## Initial Security Assessment

The initial Bandit scan identified five findings.

| Bandit ID | Finding | Severity |
|---|---|---|
| B404 | Subprocess import | Low |
| B105 | Hardcoded password | Low |
| B307 | Use of eval() | Medium |
| B602 | Shell=True | High |
| B324 | Weak MD5 hashing | High |

## Security Remediation

The following improvements were implemented:

1. Removed the hardcoded password and used an environment variable.
2. Replaced `eval()` with `ast.literal_eval()` for safe literal parsing.
3. Removed unnecessary subprocess execution and `shell=True`.
4. Replaced MD5 with SHA-256 for integrity hashing.
5. Added file path validation to help prevent path traversal.

## Testing and Verification

The following tests were performed:

- Python syntax compilation: Passed.
- Password verification: Passed.
- Safe input parsing: Passed.
- File reading: Passed.
- SHA-256 hashing: Passed.
- Path traversal test: Blocked.

## Bandit Scan Results

| Metric | Initial Scan | Final Scan |
|---|---:|---:|
| Total findings | 5 | 0 |
| High | 2 | 0 |
| Medium | 1 | 0 |
| Low | 2 | 0 |

**Result:** All five initial findings were addressed, and the final Bandit scan reported zero findings in the `app/` directory.

## Reports and Evidence

- `reports/bandit-initial.json` – Initial scan results.
- `reports/bandit-final.json` – Final scan results.
- `reports/findings-notes.md` – Findings and remediation notes.
- `evidence/security-vulnerable.py` – Original vulnerable training code.

## Security Considerations

SHA-256 is used for integrity hashing, not password storage. Production authentication should use a dedicated password hashing algorithm such as Argon2 or bcrypt.

The application is a security training project and is not intended for production deployment without further security review.

## Conclusion

This project provided practical experience with SAST, vulnerability identification, secure Python coding, remediation, testing, report generation, and GitHub version control.

**GitHub Repository:**  
https://github.com/sharrifhussain/Run-SAST-with-Bandit
