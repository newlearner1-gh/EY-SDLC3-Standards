# Requirements and traceability

The team should maintain a traceable chain from requested outcome to implementation evidence.

## Minimum work-item fields

Every feature or defect should record:

- Outcome and affected user or operator
- Scope and exclusions
- Testable acceptance criteria
- Affected backend, frontend, API, data, and operational boundaries
- Security/privacy, compatibility, and rollback considerations
- Named owner and required reviewers
- Links to design decisions and test evidence

## Traceability record

Use the issue or pull request as the system of record. At a minimum, link:

| Evidence | Required owner | Minimum content |
| --- | --- | --- |
| Requirement | Product/feature owner | Outcome and acceptance criteria |
| Design decision | Technical owner | Alternatives, selected approach, risks |
| Implementation | Change author | Files, behavior, API/UI impact |
| Tests | Author/reviewer | Exact commands and results |
| Security review | Security/relevant owner | Confirmed findings or residual risk |
| Release approval | Authorized release owner | Approval, rollback, operational evidence |

## Change classification

Use the highest applicable risk class:

- **Standard:** isolated, backward-compatible change with focused tests.
- **Material:** cross-layer, API/data/UX contract, dependency, or security-sensitive change.
- **Critical:** authentication, authorization, persistence, production configuration, secrets, or release automation.

Material and critical changes require explicit design, review, and release evidence. The team may strengthen this matrix for organizational policy.
