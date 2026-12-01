# Release evidence and rollback

This standards repository does not operate a deployment. Production teams must create and retain the evidence below for each authorized release.

## Required release record

- Release identifier and source commit/tag
- Requirement, issue, pull request, and approval references
- API, UI, configuration, and migration summary
- Artifact identity and build provenance
- Test/build evidence and disclosed exceptions
- Security review and residual-risk acceptance
- Deployer and authorization
- Deployment start/end time and environment
- Monitoring, support, and rollback owner

## Rollback criteria

Define rollback or stop conditions before deployment. Examples include:

- Health or functional checks fail.
- Error or latency thresholds exceed the approved baseline.
- Critical API contracts return incorrect data or status behavior.
- A security, privacy, or configuration control is not active.
- Required monitoring or support readiness is unavailable.

Rollback is a tested or documented procedure, not simply a revert command. Record the rollback trigger, steps, decision owner, validation, and outcome.

## Evidence retention

Retain release and exception records according to the organization's policy. Do not copy secrets or production records into chat, issues, pull requests, or test fixtures.
