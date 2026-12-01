# Coding standards

These standards apply to changes in the Reliance Digital Store Operations application and adaptations in the standards repository.

## General engineering rules

- Trace every behavior change to a requirement or defect and testable acceptance criteria.
- Make the smallest complete change in the owning layer.
- Preserve public API names, JSON field names, HTTP status behavior, and existing UI behavior unless the accepted change explicitly alters them.
- Keep route, model, service, API-client, component, and test responsibilities separate.
- Remove or replace temporary diagnostics before delivery.
- Do not commit secrets, credentials, personal data, production snapshots, or unrelated environment configuration.
- Record non-obvious tradeoffs and exceptions; do not rely on chat or undocumented knowledge.

## Python and FastAPI

- Python 3.11+ syntax and Pydantic constraints must be compatible with `backend/requirements.txt`.
- Use `snake_case` for functions and variables, `PascalCase` for classes, and `UPPER_SNAKE_CASE` for constants.
- Keep HTTP composition and HTTPException translation in `backend/app/main.py`.
- Define externally returned fields through Pydantic models and `response_model`.
- Keep reusable catalogue and inventory rules in `backend/app/services/product_service.py`.
- Preserve `price > 0`, `stock_quantity >= 0`, active-item filtering, trimmed/case-folded search, and the established product-not-found response unless requirements change them.
- Register static routes before parameterized product routes.
- Use `FastAPI TestClient` and pytest assertions on status, JSON shape/content, and business behavior.
- Avoid mutable test state and shared-state leakage.

## React and JavaScript

- Use JavaScript ES modules and React 18 patterns already used by the application.
- Use `camelCase` for variables/functions and `PascalCase` for React components.
- Keep API URL construction and response/error handling in `frontend/src/api.js`.
- Encode query parameters with `encodeURIComponent`.
- Keep page state and UI rendering in `frontend/src/App.jsx` unless a justified shared abstraction is introduced.
- Render API values as text; never use `dangerouslySetInnerHTML` for product data.
- Preserve loading, error, empty, and stale-request behavior in React effects.
- Do not claim browser or UI test coverage unless a test runner and maintained tests exist.

## API contracts

- Use stable route names and snake_case JSON field names:
  `id`, `name`, `category`, `price`, `stock_quantity`, `active`.
- Preserve the existing endpoints unless the requirement explicitly adds or changes a contract.
- Validate request input at the API boundary and enforce independent service or domain invariants.
- Return documented status codes and client-safe error details. Do not expose stack traces or internal paths.
- Check frontend `response.ok` and throw or display a user-safe error consistently.

## Testing standards

- Derive tests from acceptance criteria and observable behavior.
- Add a focused regression test for defect fixes where practical.
- Cover success and meaningful validation, not-found, boundary, and failure behavior.
- Avoid tests that repeat implementation constants or assert framework behavior without application logic.
- Run focused tests before broad suites.
- Report exact commands and actual results; disclose unavailable lint, browser, performance, or accessibility checks.

## Documentation and review

- Update directly related README, API, architecture, and operational documentation.
- Distinguish current behavior from recommended future controls.
- Use the pull request template to link requirements, tests, decisions, and skipped checks.
- Require review for each changed boundary and risk owner approval for exceptions.
