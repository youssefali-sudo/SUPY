# SUPY OS Threat Model v1

**Status:** Initial design model; requires review after AOSP baseline and reference device selection.

## Assets to protect
- Device owner identity, credentials, authentication tokens, and personal files.
- Encryption keys and device trust anchors.
- Boot integrity, system partitions, recovery, and update mechanism.
- Microphone, camera, location, contacts, and other sensitive sensors/data.
- First-party services, privileged APIs, and app permission state.
- Build infrastructure, source provenance, signing keys, release artifacts, and update metadata.
- OEM configuration and any cloud account data.

## Trust boundaries
1. Hardware root of trust to bootloader and verified boot chain.
2. Kernel boundary between processes and the Android application sandbox.
3. App-to-framework and app-to-app IPC/Binder boundaries.
4. Unprivileged app to privileged system service boundary.
5. Device to network/cloud boundary.
6. Source/dependency/build environment to signed release artifact boundary.
7. OEM/device-specific vendor components to the AOSP/SUPY platform boundary.

## Adversary and failure assumptions
- A malicious or compromised third-party application.
- A user-installed app abusing excessive permissions or exposed components.
- A network attacker attempting interception, replay, or service impersonation.
- A malicious or compromised dependency, build runner, or update distribution account.
- A lost device or unauthorized physical access.
- A compromised OEM/vendor component or delayed security patch.
- Accidental misconfiguration, insecure defaults, or operator error.

This model does not assume that every physical attack or a fully compromised kernel can be prevented by software alone.

## High-level threat/control mapping

| Threat | Required controls | Evidence expected |
|---|---|---|
| Modified boot/system image | Verified boot, locked production bootloader, rollback protection | Boot-state tests, tamper test, device logs |
| Malicious app crossing app boundary | UID sandbox, SELinux enforcing, permission checks, IPC authorization | CTS/VTS and focused negative tests |
| Privilege abuse by SUPY service | Least privilege, explicit permissions, caller validation | SELinux review, API authorization tests |
| Data exposure at rest | File-based encryption, Keystore-backed key use, lock-screen privacy | Encryption-state and access tests |
| Network interception | TLS validation, cleartext denied, authenticated APIs | TLS configuration and negative network tests |
| Malicious/invalid OTA | Signed metadata, package verification, rollback protection | Invalid signature/rollback/failure tests |
| Compromised build supply chain | Pinned inputs, provenance, access controls, SBOM, protected signing | Reproducibility/provenance and key-custody audit |
| Sensitive data leakage in logs | Redaction, data minimization, access controls | Automated secret scan and log review |

## Design rules
- Assume all external input is hostile, including intents, files, network responses, USB input, and OEM configuration.
- Authenticate identity and separately authorize each sensitive action.
- Fail closed when verification, signature, permission, or integrity checks fail.
- Keep privileged code small and minimize attack surface.
- Do not expose secrets in error messages or diagnostic output.
- Treat a device with an unlocked bootloader or failed verified-boot state as degraded trust.

## Residual risks and open decisions
- Exact AVB, rollback-index, key storage, and secure-element capabilities depend on the selected device.
- Kernel/BSP/vendor security posture cannot be assessed until an exact model/revision and vendor source/binary set are selected.
- Patch cadence depends on upstream AOSP and vendor support commitments.
- Cloud threat model, data residency, retention, and account recovery remain open until SUPY CLOUD is designed.
- No penetration test, independent audit, or security certification has been completed.

## Review triggers
Revisit this model when selecting the AOSP release, device, bootloader/AVB design, privileged services, cloud architecture, OTA infrastructure, or any new sensor/data capability.
