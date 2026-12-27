# SUPY OS Security Baseline v1

**Status:** Proposed engineering baseline; implementation not yet verified.  
**Scope:** SUPY OS product layer, AOSP integration, first-party services/apps, build/release pipeline, and supported devices.

## 1. Boot chain and platform integrity
- Require a verified boot chain appropriate to the selected device, rooted in an OEM/device trust anchor. Verify each boot stage and the integrity of boot-critical partitions.
- Use Android Verified Boot (AVB) where supported by the selected AOSP/device combination; require rollback protection and a documented recovery path.
- Lock the bootloader for production releases. Unlocking must be an explicit owner action with clear data-wipe and integrity-state consequences, following device-supported behavior.
- Never represent an unlocked or verification-failed device as fully trusted. Surface a clear, non-spoofable warning.
- Keep engineering/userdebug builds separate from production/user builds; production builds must not expose debug bridges or development credentials by default.

## 2. Kernel, framework, and app isolation
- Preserve SELinux in enforcing mode on production builds. No broad permissive domains or policy exceptions without a documented security review and narrow tests.
- Preserve Android application UID sandboxing, process isolation, seccomp protections, and platform permission enforcement.
- Privileged/system apps must use explicit allowlists and narrowly scoped permissions. No shared privileged UID as a shortcut.
- Treat exported components, Binder interfaces, intents, content providers, and deep links as untrusted entry points; enforce caller identity and authorization server-side.
- Avoid custom native code unless necessary; memory-unsafe code requires additional review and appropriate hardening.

## 3. Data protection and secrets
- Use Android file-based encryption and platform credential-encryption behavior supported by the chosen baseline/device.
- Store app secrets using Android Keystore APIs; prefer hardware-backed keys when available and verify capability rather than assuming it.
- Never hard-code secrets, private keys, tokens, passwords, or recovery codes in source, resources, logs, screenshots, or test fixtures.
- Minimize collection and retention of personal data. Define purpose, access, retention, and deletion for every data category.
- Protect backups and exported data according to the sensitivity of the source data. Do not silently upload personal data.

## 4. Network and service security
- Use TLS with platform trust validation. Do not add trust-all certificate managers or disable hostname verification.
- Cleartext traffic is denied by default; narrowly documented exceptions require review and a test.
- Authenticate and authorize every privileged service request. A logged-in user is not automatically authorized for every action.
- Rate-limit sensitive remote operations and avoid leaking account existence, secrets, or internal stack traces.
- Cloud features must degrade safely offline and must not weaken local device security when unavailable.

## 5. Updates and software supply chain
- Accept system updates only after cryptographic verification against an approved release trust chain.
- Define signed OTA metadata, package integrity checks, rollback protection, failure recovery, and staged rollout before any production release.
- Separate development, test, and production signing keys. Production private keys must be generated and held in controlled offline or hardware-backed custody with documented access and recovery.
- Require two-person review for production signing, key rotation, trust-root changes, and release promotion.
- Pin and review build dependencies where practical; record source manifest, toolchain, build environment, artifact hashes, and provenance.
- Generate and review an SBOM for release artifacts; track upstream AOSP security bulletins and device-vendor patches.

## 6. Privacy, user controls, and interface integrity
- Request permissions only at the point of need and explain the purpose in plain language.
- Provide understandable controls for app permissions, notifications, sensors, location, camera, microphone, and background activity, subject to Android platform behavior.
- Keep lock-screen notifications privacy-preserving by default; allow the owner to choose what is shown.
- Sensitive authentication and permission decisions must use trusted Android system surfaces, not imitated app dialogs.
- Do not add hidden tracking, undisclosed telemetry, or deceptive consent flows.

## 7. Build variants and diagnostics
- Production builds must use production-appropriate build tags, verified configuration, and disabled development interfaces.
- Diagnostics must redact credentials, personal content, authentication tokens, and cryptographic material.
- Any crash-reporting or telemetry feature must be documented, minimized, consent-aware, and controllable.
- Test devices and test accounts must contain no real user data or production credentials.

## 8. Security defect handling
- Maintain a private reporting channel before public distribution.
- Triage reports by impact, exploitability, affected versions, and exposure.
- Define supported security-update windows per device only after vendor/BSP support is confirmed.
- Publish advisories with affected versions, mitigations, and fixed build identifiers without exposing exploit-enabling detail before fixes are available.

## 9. Prohibited shortcuts
- Disabling SELinux enforcement to make a feature work.
- Trust-all TLS, certificate-validation bypasses, or embedded production secrets.
- Shipping test keys, debug builds, or unlocked bootloader configurations as production.
- Silent privilege escalation or bypassing user consent.
- Claiming “unhackable”, “military-grade”, certified, or production-secure without independent evidence.

## Acceptance rule
A requirement is not complete because it appears in this document. Completion requires a mapped implementation, exact source/device context, automated and manual test evidence, reviewer, and recorded result.
