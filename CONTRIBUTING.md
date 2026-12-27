# Contributing to SUPY

SUPY is in its foundation phase. Changes should improve clarity, reproducibility, security, or validated product capability.

## Before changing code

1. Read the project charter and relevant architecture document.
2. Check existing issues and decision records.
3. For a new architectural direction, propose an ADR before implementation.
4. For a feature, write testable acceptance criteria.

## Branches and pull requests

- Keep `main` coherent and reviewable.
- Use focused branches such as `docs/project-charter`, `feat/system-settings`, or `fix/cloud-token-validation`.
- Use pull requests for meaningful changes.
- Explain motivation, scope, risks, tests, and documentation updates.
- Do not merge failing or unreviewed security-sensitive changes.

## Commit messages

Prefer concise conventional prefixes:
- `docs:`
- `feat:`
- `fix:`
- `security:`
- `test:`
- `build:`
- `refactor:`

## Security and data

Never commit secrets, private keys, production tokens, user data, or customer configurations. Do not publish vulnerability details in public issues.

## Third-party code

Before adding a dependency or copying code:
- Identify its source and exact version.
- Review its license and redistribution obligations.
- Record required notices.
- Prefer maintained upstream dependencies.
- Avoid unreviewed binary blobs.

## Completion

Follow [Definition of Done](docs/ENGINEERING/DEFINITION_OF_DONE.md). A successful local build alone is not sufficient evidence of completion.
