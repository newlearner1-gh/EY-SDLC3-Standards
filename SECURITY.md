# Security policy

## Reporting

Report suspected vulnerabilities privately through the repository owner's approved security channel. Do not open a public issue containing credentials, exploit details, personal data, or production records.

Until an organization-specific channel is configured, contact the repository maintainer and do not perform testing against third-party or production systems.

## Supported scope

The Reliance Digital standards repository contains framework guidance and no production deployment or runtime service. Security findings in the application require scoped, authorized testing of the application repository.

## Guardrails

- Do not commit or log secrets or credentials.
- Validate input at system boundaries.
- Keep CORS explicit and treat it separately from authentication.
- Do not introduce authentication or write operations without access-control design.
- Do not claim security scans, secret scanning, code scanning, branch protection, or approvals are enabled unless verified in repository settings or CI evidence.
