# Contributing to SUPY OS

Thank you for considering a contribution. SUPY OS is an early-stage mobile operating-system project currently transitioning to an Ubuntu Touch + Lomiri foundation.

## Before contributing

1. Read [README.md](README.md).
2. Read [docs/STATUS.md](docs/STATUS.md) for the actual project state.
3. Read [ADR-0006](docs/DECISIONS/ADR-0006-ubuntu-touch-lomiri-platform.md) and the [migration plan](docs/UBUNTU_TOUCH/MIGRATION_PLAN_V1.md).
4. Check existing issues and pull requests before starting duplicate work.

The old AOSP material is preserved as historical research. Do not treat Android SystemUI, Launcher3, Android product fragments or AOSP-specific scripts as the active implementation path unless a maintainer explicitly requests historical maintenance.

## Good first contributions

- Review and improve Ubuntu Touch / Lomiri migration documentation.
- Research exact-device support using current upstream documentation and cite sources.
- Improve Arabic RTL, English LTR, accessibility and phone/tablet design specifications.
- Add documentation tests and safe, deterministic repository validation.
- Review security assumptions and identify missing evidence.
- Improve contributor onboarding and project governance.

## Engineering rules

- Do not claim hardware support without an exact device, upstream port reference and reproducible test evidence.
- Do not invent device trees, kernel configurations, vendor blobs, build targets or successful test results.
- Do not add Android build files to the active Ubuntu Touch workstream without an accepted architecture decision.
- Keep source checkouts and large build artifacts out of this repository unless maintainers explicitly approve a documented reason.
- Never commit passwords, API keys, private signing keys, personal data or proprietary firmware.
- Do not redistribute vendor components unless their license permits it.
- Do not flash experimental software to a personal device as part of an undocumented test.
- Keep changes small, focused and reviewable.

## Pull request expectations

A useful pull request should include:
- A clear problem statement and intended outcome.
- The exact files and components affected.
- Relevant upstream references and source revisions, where applicable.
- Tests or validation commands run, with truthful results.
- Known limitations and follow-up work.
- Screenshots only when they show a real running implementation; label mockups as mockups.

Documentation-only changes should say so. A passing documentation or configuration CI check does not prove a system image builds or boots.

## Commit and review guidance

Use concise commit messages such as:
- `docs: clarify device qualification gates`
- `ui: specify adaptive quick settings behavior`
- `test: validate SUPY configuration schema`

Changes to boot, update, recovery, permissions, cryptography, signing, device access or security boundaries require careful maintainer review.

## Licensing

- Project-authored software and configuration are licensed under [GPL-3.0-or-later](LICENSE).
- Original project documentation is licensed under [CC BY 4.0](LICENSE-DOCS.md).
- SUPY names, logos and brand identifiers are excluded from those grants.
- Third-party and upstream components retain their original licenses and notices.

By submitting a contribution, you confirm that you have the right to submit it under the applicable project license. Preserve upstream notices and clearly identify copied or adapted material. If you are unsure about provenance or license compatibility, open an issue before contributing.

## Respectful collaboration

Be constructive, specific and respectful. Critique code and decisions, not people. Maintainers may ask for revisions, evidence or a narrower scope before accepting a contribution.
