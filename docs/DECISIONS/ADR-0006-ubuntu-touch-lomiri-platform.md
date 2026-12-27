# ADR-0006: Ubuntu Touch + Lomiri as the new SUPY OS platform foundation

- Status: Accepted direction; feasibility and device qualification pending
- Date: 2026-12-27
- Decision owners: SUPY project
- Supersedes: ADR-0004 as the active product-platform direction; ADR-0005 is retained as historical AOSP baseline research
- Related: `docs/UBUNTU_TOUCH/MIGRATION_PLAN_V1.md`

## Context

The original SUPY platform direction selected AOSP as the operating-system base. The project now prioritizes a Linux mobile platform with a convergent touch-first shell that can adapt to phones and tablets, while keeping the engineering scope and cost realistic.

Ubuntu Touch is an actively maintained, open-source mobile operating system developed by UBports. Lomiri is its convergent shell and user experience. UBports publishes a layered architecture covering the shell, apps, system services, security controls, hardware adaptation and kernel backends.

A critical feasibility constraint must be understood: Ubuntu Touch is not independent of Android device support on most existing Android phones and tablets. Most such ports use Halium and device-specific Android vendor binaries, with a compatible kernel and Android-version-matched hardware components. Some devices use mainline Linux kernels instead. Porting is device-specific and requires a Linux build environment and a device suitable for testing.

## Decision

Adopt **Ubuntu Touch + Lomiri** as the new active upstream platform direction for SUPY OS.

SUPY remains its own product identity and engineering project. It will be developed as a SUPY-branded, policy-controlled and documented platform derived from the Ubuntu Touch / Lomiri stack, subject to upstream licenses and contribution rules.

The intended stack is:

1. Ubuntu Touch root filesystem and system services.
2. Lomiri shell, compositor and mobile/convergent user experience.
3. UBports application and system components, selectively configured or extended for SUPY.
4. Device hardware adaptation using the supported upstream path for the selected device: Halium with matching vendor components, or a verified mainline Linux kernel/device port.
5. SUPY-owned branding, configuration, first-party applications, release policy and security review, kept separate from upstream components where practical.

## Preservation and migration

- Preserve all existing AOSP documentation, scripts, validators, tests, architecture records and history.
- Do not delete or rewrite historical AOSP work to make it appear that it never existed.
- Mark ADR-0004 and ADR-0005 as superseded/historical in a follow-up documentation pass; retain their original content.
- Do not reuse Android-specific build scripts or product fragments as if they applied to Ubuntu Touch.
- Reclassify reusable assets (brand artwork, general design tokens, threat-model concepts and project governance) separately from Android-only artifacts.
- Do not create a SUPY image, flash a device, unlock a bootloader or modify a user's tablet as part of this planning decision.

## Consequences

### Positive

- Starts from an existing Linux mobile operating system and convergent shell rather than designing an entire mobile shell and service stack from scratch.
- Provides a clearer path to a phone/tablet interface through Lomiri.
- Keeps SUPY's identity and product-level work independent from the upstream project's branding.

### Constraints and risks

- Ubuntu Touch has a smaller app ecosystem than Android; Android app compatibility through Waydroid is device- and configuration-dependent and is not guaranteed.
- Hardware support is not universal. A device must have a supported port or a feasible, maintainable porting path.
- Halium-based ports still depend on Android-derived kernel/vendor interfaces and often proprietary vendor binaries. Choosing Ubuntu Touch does not remove all Android-derived hardware dependencies.
- Porting and building require a suitable Linux environment; tablet-only browser access is not a substitute for a validated build host.
- The project must comply with Ubuntu, UBports, Lomiri and all third-party licenses and preserve required notices.
- Upstream security/update cadence and device-port maintenance must be evaluated before declaring a SUPY release supportable.

## Gates before implementation

1. Identify the exact make, model, hardware revision and codename of a candidate phone/tablet.
2. Confirm the exact device's Ubuntu Touch support status and feature completeness from the official device list.
3. If unsupported, assess whether an upstream port exists or a realistic Halium/mainline port can be maintained; do not assume generic compatibility.
4. Confirm bootloader policy, recovery path, data-loss implications, vendor binary provenance and a safe restoration route. No device modification is authorized by this ADR.
5. Identify a free/available Linux build environment that actually meets upstream build requirements.
6. Establish a clean upstream Ubuntu Touch/Lomiri baseline build and boot before adding SUPY-specific changes.
7. Define SUPY's security/update ownership, app distribution approach, device support policy and release acceptance tests.

## Reconsideration triggers

Reconsider this direction if no maintainable supported device path is available, if upstream maintenance becomes insufficient for SUPY's release needs, if the build environment cannot be made practical, or if application compatibility requirements make Ubuntu Touch unsuitable.

## Official references

- UBports Ubuntu Touch architecture: https://ubports.com/architecture
- UBports porting introduction: https://docs.ubports.com/en/latest/porting/introduction/Intro.html
- UBports device list: https://devices.ubuntu-touch.io/
- UBports FAQ: https://ubports.com/faq
- UBports core development: https://ubports.com/core-development
