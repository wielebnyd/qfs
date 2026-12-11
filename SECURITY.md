# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 0.1.x   | ✅ Current release |

## Reporting a Vulnerability

If you discover a security vulnerability, please report it responsibly:

1. **Do not** open a public issue
2. Email the maintainer at: **wielebnyd@gmail.com**
3. Include:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if any)

We will acknowledge receipt within 48 hours and provide a timeline for a fix.

## Scope

This security policy covers:
- The QFS core library (`qfs/`)
- Experiment notebooks (`qfs_experiment/`)
- Documentation and examples

## Out of Scope

- Dependencies (NumPy, Qiskit, etc.) — report to their maintainers
- Jupyter/IPython kernel security — upstream responsibility
- Python interpreter security — upstream responsibility

## Disclosure Timeline

1. **Day 0**: Vulnerability reported
2. **Day 1-2**: Acknowledgment and triage
3. **Day 3-7**: Fix development and testing
4. **Day 7-14**: Release of patched version
5. **Day 14+**: Public disclosure (after users have time to update)

## Safe Usage Guidelines

- Always run untrusted code in isolated environments
- Keep dependencies updated (`pip install --upgrade qfs numpy qiskit`)
- Use virtual environments
- Review notebooks before execution

## Contact

Security contact: **wielebnyd@gmail.com**

PGP key available on request.