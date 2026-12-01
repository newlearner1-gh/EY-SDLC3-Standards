# EY-SDLC3-Standards

A reusable, project-grounded SDLC framework for the Reliance Digital Store Operations portal. It provides Copilot instructions, focused agent profiles, reusable skills and prompts, engineering standards, security guardrails, test guidance, and GitHub Actions quality gates.

> **Scope and assurance:** This repository describes a repeatable, evidence-oriented SDLC Level 3-style framework. It is not a certification, audit result, or claim that the application is production-ready. Controls must be adopted, configured, and evidenced by the owning team.

## Project baseline

The source application currently has:

- A Python 3.11+ FastAPI backend using Pydantic and pytest.
- A React 18 / JavaScript / Vite frontend.
- An in-memory catalogue; no database, authentication, deployment workflow, frontend test runner, or lint script is configured in the application repository.
- Backend tests using FastAPI `TestClient`; frontend verification via `npm run build`.

The framework preserves those boundaries. Proposed controls and future capabilities are identified as such; they are not described as existing application features.

## Framework map

| Area | Contents |
| --- | --- |
| Always-on Copilot guidance | `.github/copilot-instructions.md` |
| Path-scoped engineering instructions | `.github/instructions/` |
| Specialized Copilot agents | `.github/agents/` |
| Reusable, task-focused skills | `.github/skills/` |
| Repeatable agent workflows | `.github/prompts/` |
| Lifecycle, architecture, testing, security, and delivery policy | `docs/` |
| Contribution and work-item templates | `CONTRIBUTING.md`, `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md` |
| Pull request quality gates | `.github/workflows/ci.yml` |
| Dependency update proposals | `.github/dependabot.yml` |
| Coding and traceability standards | `docs/coding-standards.md`, `docs/requirements-traceability.md` |
| Release evidence expectations | `docs/release-evidence.md`, `SECURITY.md` |

## Lifecycle coverage

The framework covers:

- Requirements, acceptance criteria, scope, and traceability
- Architecture and responsibility boundaries
- Backend and frontend implementation standards
- Test design and verification evidence
- Defensive security and privacy guardrails
- Pull request review, CI quality gates, and dependency updates
- Release evidence, authorization, rollback, and operational ownership

Formal certification or production readiness is not claimed. The owning team must configure branch protection, approvals, secrets, environments, security features, and operational processes.

## Adoption

1. Copy the `.github/` directory and `docs/` into the application repository, or use these files as the team's governing standards repository and link to them from the application.
2. Read `docs/architecture-baseline.md` and `docs/sdlc-lifecycle.md` before using the standards. Resolve ownership and team-specific approval requirements.
3. Keep `backend/` and `frontend/` paths and commands aligned with the application layout. In this standards-only repository the application test/build steps skip because the application manifests are absent; adapt the workflow when copying it into the application repository. It is not a deployment pipeline.
4. Configure branch protection and required status checks in GitHub repository settings. Workflow YAML cannot enforce those settings by itself.
5. Enable applicable GitHub security features (secret scanning, push protection, Dependabot alerts, and code scanning) where the plan and organization policy support them. This repository does not claim those settings are enabled.
6. Tailor deployment, monitoring, privacy, retention, and incident-response controls with the application owners before production use.

## Pull request gates

The included workflow runs Python tests and/or a frontend production build when the corresponding application files are present. Those checks skip in this standards-only repository. Required checks, review rules, and deployment approvals must be configured separately.

## Contribution

Use the pull request template and `CONTRIBUTING.md`. Update the standard and its relevant agent/skill/prompt together when a policy changes. Do not copy secrets, customer information, or production data into examples or test fixtures.

## Framework maintenance

Review this framework at least quarterly and when the application changes its API contract, data classification, authentication boundary, runtime, or release process. Record the review and unresolved exceptions in a tracked issue or decision record.
