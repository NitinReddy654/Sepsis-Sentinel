# Security Policy

## Supported Use

Sepsis Sentinel is a research and engineering demonstration. It is not clinically validated, FDA cleared, or intended for medical decision-making.

## Reporting Security Issues

If you find a vulnerability, please report it privately through GitHub security advisories when available, or open an issue that avoids exploit details and sensitive data. Do not include PHI, credentials, tokens, or patient-level records in reports.

## Data Handling Rules

- Do not commit PHI or MIMIC-IV data.
- Do not commit model checkpoints trained on PHI.
- Do not commit `.env`, API keys, OAuth credentials, certificates, or private deployment configs.
- Use synthetic fixtures for tests and demos.
- Keep audit logs and prediction logs outside the repository.

## Deployment Notes

Production clinical deployment would require security review, access control, encrypted transport, audit logging, model monitoring, clinical validation, and regulatory review. The included Docker and API files are scaffolding, not a production security boundary.
