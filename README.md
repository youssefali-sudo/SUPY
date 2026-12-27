# SUPY Technologies

**Beyond Hardware. Powered by Software.**

SUPY is a software platform initiative focused on operating systems and connected services for device manufacturers. The commercial model supports both the original **SUPY** brand and **White Label** deployments customized for OEM partners.

> Project status: **Foundation / specification phase**. This repository is not yet a bootable operating system or a production cloud service.

## Product principles

1. **Balanced excellence:** design quality, performance, and security are first-release priorities.
2. **Offline-capable core:** essential device functions must not depend on SUPY CLOUD availability.
3. **OEM-ready by design:** branding, device configuration, update channels, and partner-specific settings must be configurable without forking the entire platform.
4. **Security is an engineering requirement:** threat modeling, least privilege, secure updates, and independent testing are part of delivery—not post-release additions.
5. **Evidence over claims:** a feature is not complete until its acceptance criteria and test evidence are recorded.
6. **Respect upstream licensing:** AOSP, Linux, firmware, drivers, and third-party components retain their respective licenses and obligations.

## Product portfolio

| Product | Responsibility |
|---|---|
| SUPY OS | Device operating-system platform and user experience |
| SUPY CLOUD | Identity, synchronization, storage, device services, and management |
| SUPY BRAIN | On-device AI and controlled system-assistant capabilities |
| SUPY APPS | First-party applications and productivity tools |
| SUPY OEM | Manufacturer configuration, integration, release, and lifecycle tooling |

## Repository layout

This is a **monorepo**. Product boundaries remain explicit inside one repository.

```text
SUPY/
├── OS/                 # AOSP integration, device configurations, system components
├── UI/                 # Design system and system experience
├── CLOUD/              # Cloud services and control plane
├── BRAIN/              # On-device AI runtime and assistant integrations
├── APPS/               # First-party applications
├── OEM/                # OEM configuration and delivery tooling
├── SECURITY/           # Cross-product security engineering
├── WEBSITE/            # Public-facing website source (when approved)
├── TESTS/              # Cross-component test plans and suites
├── TOOLS/              # Build, validation, and developer tools
├── docs/               # Product, architecture, security, and decision records
└── .github/            # Contribution templates and automation
```

Large upstream source trees and vendor binaries should not be copied into this repository by default. AOSP integration should use pinned upstream manifests, documented patches, and license-aware source management.

## Current priorities

1. Establish product scope, terminology, and decision records.
2. Define the first supported device class and hardware qualification requirements.
3. Select the AOSP baseline and establish a reproducible build strategy.
4. Specify the system architecture and security boundaries.
5. Build a demonstrable vertical slice only after the above gates are reviewed.

See:
- [Project charter](docs/PROJECT_CHARTER.md)
- [System architecture](docs/ARCHITECTURE/SYSTEM_OVERVIEW.md)
- [Roadmap and acceptance gates](docs/ROADMAP.md)
- [Security threat model](docs/SECURITY/THREAT_MODEL.md)
- [Definition of Done](docs/ENGINEERING/DEFINITION_OF_DONE.md)
- [Architecture decisions](docs/DECISIONS/)

## Working rules

- `main` contains reviewed, coherent project state.
- Work should be isolated in short-lived branches and merged through reviewed pull requests.
- Never commit credentials, signing keys, private certificates, customer data, or production secrets.
- Every meaningful feature must include tests, documentation, and acceptance criteria.
- Security-sensitive changes require explicit review.
- Do not claim hardware compatibility, security certification, or production readiness without evidence.

## Commercial and licensing note

The intended model is **SUPY Original + SUPY White Label**. Partner-specific builds must be governed by written agreements that define branding, intellectual property, support, update obligations, and third-party license compliance. This README is not a commercial license or legal agreement.

## Language

Arabic is the primary planning language for the founding project documents; technical identifiers and API contracts use consistent English terminology where practical.
