# SUPY OS — Project Adoption Proposal

> **Status:** Early-stage engineering project seeking technical collaborators, community mentorship, and a device/build partner. This is a proposal, not a claim of a working operating-system release.

## 1. The project

SUPY OS is an independent mobile operating-system product initiative for phones and tablets. Its current technical direction is to build on **Ubuntu Touch and Lomiri**, then develop a distinct SUPY product experience and carefully maintained integration layer.

The goal is a polished, secure, adaptive mobile OS experience with:
- A coherent SUPY identity and system design language.
- Phone and tablet layouts, including Arabic RTL and English LTR.
- A consistent system shell, settings experience, notifications and app identity.
- Clear privacy, update, recovery and security expectations.
- A sustainable relationship with upstream projects rather than an isolated fork.

SUPY is not an Android APK, a website, or a launcher-only project.

## 2. Why adoption is needed

A real mobile OS requires more than interface design and repository documentation. It needs:
- A Linux build environment with substantial storage and compute.
- An exact reference device with a compatible upstream port.
- Device-specific kernel, boot, graphics, modem, camera, audio and power-management work.
- Reproducible image builds, boot testing, update/recovery testing and security review.
- Long-term maintenance and a responsible release process.

The project maintainer currently works from a tablet and does not have a dedicated Linux build host or a physical development device. Therefore, **device bring-up and image-build claims are intentionally deferred** until a partner or contributor can provide the required infrastructure and evidence.

## 3. What is ready to review

The repository contains initial architecture decisions, migration planning, product direction, branding assets, historical AOSP research, and validation/documentation workflows.

These materials are useful starting points, but they are not equivalent to:
- An Ubuntu Touch source checkout.
- A SUPY-specific system image.
- A successful boot.
- A qualified phone or tablet.
- A production-ready security or update implementation.

See [Current status](docs/STATUS.md), [ADR-0006](docs/DECISIONS/ADR-0006-ubuntu-touch-lomiri-platform.md), and [the migration plan](docs/UBUNTU_TOUCH/MIGRATION_PLAN_V1.md).

## 4. What we are looking for

### Community and technical collaborators
- Ubuntu Touch / UBports contributors who can review platform fit and upstream integration.
- Linux mobile developers with experience in Lomiri, Ubuntu Touch, Halium or mainline Linux.
- UI/UX contributors for adaptive phone/tablet system surfaces and Arabic RTL.
- Security and release-engineering reviewers.
- Documentation, accessibility and localization contributors.

### Build and device partners
- Access to a supported reference device and a safe, documented test process.
- A Linux build machine or sponsored CI/build capacity.
- Device-port expertise and access to legally distributable firmware components.
- A partner willing to publish reproducible build and test evidence.

### OEM or institutional adopters
- Hardware makers, research labs, universities or companies interested in evaluating a differentiated Linux-based mobile platform.
- Partners able to define device, support, update, compliance and maintenance responsibilities in writing.

No device partnership, OEM agreement or upstream endorsement is currently implied.

## 5. Suggested first collaboration milestone

The safest first milestone is **not** to promise a SUPY-branded release. It is to select one exact device and prove the upstream path.

1. Review current Ubuntu Touch device support and maintenance status.
2. Select one candidate device with a documented, maintained port.
3. Confirm bootloader, kernel, vendor component and licensing constraints.
4. Reproduce the upstream image using a documented build environment.
5. Boot and test the upstream baseline without SUPY modifications.
6. Publish the exact source revisions, build instructions, logs and test results.
7. Only then begin a minimal SUPY integration layer.

The device choice must be evidence-based and agreed with maintainers; no model is declared supported in advance.

## 6. Collaboration principles

- Keep upstream components and their licenses/notices intact.
- Prefer upstreamable changes over long-lived private patches.
- Never publish proprietary vendor blobs unless redistribution is permitted.
- Never commit signing keys, credentials or private user data.
- Require review for boot, update, permission, cryptography and security-sensitive changes.
- Label mockups, specifications, CI checks, builds and device tests accurately.
- Do not ask contributors to flash experimental images without a documented risk and recovery procedure.
- Agree on governance, trademark use, support scope and commercial terms before any OEM deployment.

## 7. Product and brand direction

The intended product model is **SUPY Original**, with a possible controlled **SUPY White Label** offering for hardware partners. Any white-label arrangement requires separate written terms for branding, source obligations, security updates, support and third-party licenses.

The official SUPY mark is the blue-and-silver shield with a flowing S. The identity must not replace the genuine iconography or identity of installed third-party applications.

## 8. How to get involved

1. Read the [README](README.md), [project status](docs/STATUS.md) and [contribution guide](CONTRIBUTING.md).
2. Open a focused GitHub issue describing the technical area, evidence and proposed next step.
3. For security-sensitive findings, follow [SECURITY.md](SECURITY.md) instead of publishing exploit details.
4. For a device or build partnership, open a discussion describing the exact device or infrastructure available and the constraints.

## 9. Contact and current limitations

The repository is currently private. Public community adoption requires the repository owner to make it public or establish a public mirror after choosing a license and reviewing all included material. This document does not change repository visibility or grant rights to redistribute upstream components.

**Current release status: no SUPY image, supported device, successful boot, or production release is being claimed.**
