---
name: architecture
description: Review or design a change for the existing Reliance Digital portal architecture.
argument-hint: Describe the change and affected components
---

Follow `.github/agents/architecture-reviewer.agent.md` and `docs/architecture-baseline.md`.

Request: ${input:request}

1. Confirm the requirement and acceptance criteria.
2. Trace the change across routes, Pydantic models, services, tests, API helpers, and React state.
3. Identify contracts, compatibility, security, operations, rollback, and evidence gaps.
4. Recommend the smallest coherent architecture that preserves existing behavior.
5. Distinguish current facts from proposed additions.
6. Link unresolved decisions to a named owner and follow-up action.
