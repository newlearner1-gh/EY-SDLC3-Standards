---
name: test
description: Design and run the smallest reliable verification for a Reliance Digital change.
argument-hint: Describe the behavior or defect
---

Follow `.github/instructions/testing.instructions.md` and `docs/testing-strategy.md`.

Request: ${input:request}

1. Derive observable acceptance criteria.
2. Identify existing test coverage and mutable shared state.
3. Add focused pytest/TestClient cases for backend behavior or document why browser tests are not yet available.
4. Run the smallest relevant test, then broader checks based on impact.
5. Run `npm run build` for frontend or cross-stack production-surface changes.
6. Report exact commands, exit results, coverage gaps, and unavailable checks.
