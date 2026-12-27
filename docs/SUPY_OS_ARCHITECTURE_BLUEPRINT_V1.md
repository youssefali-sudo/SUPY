# SUPY OS Architecture & Engineering Blueprint v1.0

**Status:** Architecture proposal — pending hardware and AOSP baseline qualification  
**Product:** SUPY OS for smartphones and tablets  
**Commercial model:** SUPY Original + authorized White Label  
**Engineering priority:** Balanced Excellence  
**Related documents:**
- `docs/ARCHITECTURE/SYSTEM_OVERVIEW.md`
- `docs/PHASE_2_FOUNDATION.md`
- `docs/DESIGN_SYSTEM_V1.md`
- `docs/SUPY_COMPONENTS_SPEC_V1.md`

> This blueprint defines intended boundaries and engineering work. It does not claim that a bootable image, production service, hardware port, or tested feature currently exists.

---

## 0. Executive architecture decision

SUPY OS will be developed as a **device-qualified AOSP-based platform**, not as a new kernel and not as a rewrite of Android.

The architecture will use:
1. A device boot chain and hardware vendor layer supplied or supported by the selected device/OEM.
2. A Linux kernel and Android hardware interfaces compatible with the selected AOSP baseline and device BSP.
3. Android framework services and security boundaries.
4. SUPY-owned system experience and carefully scoped platform services.
5. Optional SUPY CLOUD services accessed through authenticated APIs.
6. SUPY BRAIN as an untrusted reasoning component that can request only explicitly authorized actions through a narrow broker.
7. A shared product configuration system for SUPY Original and approved White Label variants.

A shared source strategy is preferred, but device-specific build targets and qualification records remain necessary.

## 1. Architecture goals and non-goals

### Goals
- Core device operation remains available without an internet connection or SUPY account.
- Phone and tablet share a platform and design language.
- System privileges remain limited, explicit, reviewable, and auditable.
- OEM branding is configurable without weakening platform security.
- Upstream AOSP changes can be tracked and merged deliberately.
- Builds and releases are traceable to source revisions and toolchain inputs.
- Cloud services are modular and independently deployable.
- AI output is treated as untrusted input.
- Device compatibility is demonstrated with physical-device evidence.

### Non-goals
- Creating a new Linux kernel.
- Supporting every Android device or every Android application.
- Assuming all vendors provide redistributable BSPs or drivers.
- Promising Google Mobile Services without the applicable commercial and certification route.
- Making cloud connectivity mandatory for local phone functions.
- Giving an AI model unrestricted shell, root, package manager, or system-service access.
- Treating a successful compile, emulator boot, or mockup as hardware qualification.

## 2. Layered system architecture

The following is a logical view. Exact AOSP module names, partitions, APIs, and integration points depend on the selected baseline and device.

```text
+----------------------------------------------------------------+
|                       SUPY EXPERIENCE                          |
| Launcher | Lock screen integration | System UI | Tablet shell   |
+----------------------------------------------------------------+
|                    SUPY SYSTEM APPLICATIONS                    |
| Settings | Files entry points | Update UI | First-party apps    |
+----------------------------------------------------------------+
|                    SUPY PLATFORM SERVICES                      |
| Policy adapters | Device config | Cloud client | AI broker      |
+----------------------------------------------------------------+
|                   ANDROID APPLICATION FRAMEWORK                |
| Activity/Task | Package | Permission | Notification | Window   |
+----------------------------------------------------------------+
|             ANDROID RUNTIME / NATIVE SYSTEM LIBRARIES           |
| Runtime | Binder IPC | Media | Graphics | Networking | Storage  |
+----------------------------------------------------------------+
|              HAL / VENDOR INTERFACES / DEVICE BSP               |
| Display | Touch | Audio | Camera | Radio | Sensors | Power      |
+----------------------------------------------------------------+
|                      LINUX KERNEL                               |
| Scheduler | Memory | Drivers | Security | Power management      |
+----------------------------------------------------------------+
|            BOOT CHAIN / FIRMWARE / PHYSICAL HARDWARE             |
| Boot ROM | Bootloader | SoC | RAM | Flash | Radios | Peripherals |
+----------------------------------------------------------------+

 Optional connected plane:
 SUPY CLOUD services <--- authenticated, scoped API ---> device client

 On-device intelligence:
 SUPY BRAIN ---> capability broker ---> approved platform APIs
```

### Layer ownership

| Layer | Primary owner | SUPY responsibility |
|---|---|---|
| Boot ROM / SoC firmware | Silicon vendor | Verify availability, compatibility, and legal terms |
| Bootloader / vendor boot chain | OEM/vendor | Integrate only through supported and authorized process |
| Kernel / drivers | Vendor + upstream + qualified integrator | Track patches, configuration, security, and device validation |
| HAL / vendor services | Vendor + AOSP interfaces | Validate required interfaces and compatibility |
| Android framework | AOSP + SUPY changes | Pin baseline, maintain reviewed patches, preserve platform contracts |
| SUPY platform services | SUPY | Implement narrowly scoped services and tests |
| SUPY system experience | SUPY | Implement UI, adaptive behavior, localization, and accessibility |
| Cloud services | SUPY / hosting providers | Tenant isolation, API security, reliability, privacy |
| OEM profile | SUPY + authorized OEM | Validate branding and safe feature configuration |

No layer should be described as SUPY-owned when the underlying code, firmware, or interface is vendor-controlled.

## 3. Boot and startup lifecycle

### 3.1 Intended boot path

1. Hardware reset begins execution in the SoC boot ROM.
2. The device's authorized boot chain verifies and loads the next boot stage according to its verified-boot design.
3. Bootloader loads the selected kernel and boot configuration.
4. The kernel initializes memory, scheduling, device drivers, and security facilities.
5. Android init and required native services start according to the selected AOSP release.
6. Core framework services initialize.
7. System UI, launcher, and required SUPY services become available.
8. Optional network/account/cloud services connect after local system operation is available.

The exact chain, partition layout, boot image format, A/B behavior, and verification metadata must be taken from the selected device's documented boot architecture.

### 3.2 Boot requirements
- Verified Boot must remain enabled in production configurations where supported.
- Boot state must be reported from trusted platform signals, not inferred from UI appearance.
- Debug builds and user builds must have distinct signing and security configurations.
- A failed verification path must fail safely according to the device's supported recovery design.
- SUPY services must not be prerequisites for reaching the local home screen.
- Boot performance must be measured on named reference hardware.

## 4. Device abstraction and hardware integration

### 4.1 Device profile

Each qualified device target must have a versioned device profile containing:
- Manufacturer, commercial model, hardware revision.
- SoC, board/platform identifiers, RAM, storage.
- Display resolution, density, refresh modes, cutouts, touch capabilities.
- Audio paths and codecs.
- Camera modules and supported features.
- Cellular, Wi-Fi, Bluetooth, NFC, GNSS and other radios as applicable.
- Sensors, haptics, charging, battery and thermal interfaces.
- Bootloader/verified-boot constraints.
- Kernel source and configuration references.
- BSP, firmware, HAL and vendor service availability.
- License/redistribution review status.
- Known limitations and test evidence.

### 4.2 Hardware support gate

A device is not SUPY-supported merely because it uses an Android-capable SoC.

Required evidence before support claims:
- Rights to use and distribute required sources and binaries.
- Compatible kernel, vendor interfaces, firmware, and drivers.
- Reproducible build instructions.
- Successful boot on the physical device.
- Critical hardware tests: display, touch, audio, camera, connectivity, sensors, charging, sleep/wake, and power behavior.
- Verified Boot and update/recovery validation.
- Security and performance test records.

### 4.3 Common platform, device-specific integration

Use a common platform with device-specific configuration and integration packages. Avoid duplicating the full product for phone and tablet. Device-specific overlays or configuration must be documented and must not silently change security policy.

## 5. SUPY platform software modules

The following module boundaries are proposed. They are logical ownership boundaries; they do not prescribe a specific Android package name or API before the AOSP baseline is selected.

### 5.1 SUPY System Experience
Responsibilities:
- Launcher and home experience.
- System navigation integration.
- Quick Settings and notification presentation.
- Lock-screen experience integration.
- Adaptive tablet shell and taskbar where supported.
- Design tokens, localization, accessibility, and theme behavior.

Must not:
- Reimplement trusted permission enforcement in UI code.
- Hide security state or protected system indicators.
- claim capabilities not exposed by platform services.

### 5.2 SUPY Settings and Device Configuration
Responsibilities:
- SUPY settings pages and navigation.
- Read platform state through supported APIs.
- Apply allowed user preferences through platform APIs.
- Display device and build information accurately.

Must not:
- Maintain shadow state that contradicts Android system services.
- expose privileged settings to ordinary applications.

### 5.3 SUPY Policy Adapter
Responsibilities:
- Translate SUPY product policy into supported platform configuration.
- Provide clear feature availability by device, build, and user profile.
- Validate OEM configuration against protected rules.

Must not:
- Become a general-purpose privilege escalation mechanism.
- accept unsigned remote policy that can weaken security.

### 5.4 SUPY Cloud Client
Responsibilities:
- Authenticate to SUPY services.
- Queue and retry permitted sync operations.
- Expose sync status and conflict states.
- Enforce local data minimization and user choices.

Must not:
- Block offline system operation.
- silently upload private user data.
- store long-lived credentials in ordinary preferences or logs.

### 5.5 SUPY AI Broker
Responsibilities:
- Receive user-approved assistant requests.
- expose a small catalog of typed, scoped capabilities.
- validate arguments and current user/device authorization.
- require confirmation for consequential actions.
- record privacy-conscious audit events for sensitive actions.

Must not:
- execute arbitrary model-generated shell commands.
- obtain root or bypass app sandboxing.
- grant permissions to itself or other applications.
- treat model output as trusted policy.

### 5.6 SUPY Update Client
Responsibilities:
- Display update metadata and status from a trusted update mechanism.
- Start supported update flows.
- Present verification, install, reboot, and failure states.
- Provide safe diagnostics.

Must not:
- accept unsigned update packages.
- disable verification to recover from an update issue.
- claim an update is installed before platform confirmation.

## 6. Inter-process communication and trust boundaries

### 6.1 Android IPC
- Prefer established Android platform APIs and Binder interfaces.
- Use explicit service interfaces and typed request/response contracts.
- Enforce caller identity and permissions at the service boundary.
- Validate all IPC input, including data from first-party apps.
- Avoid exporting internal services to third-party apps without a documented requirement.
- Apply timeouts, cancellation, and bounded resource use.

### 6.2 Trust zones

| Zone | Trust level | Rules |
|---|---|---|
| Boot chain / hardware root of trust | Hardware/platform dependent | Trust only verified signals and documented guarantees |
| Privileged platform services | High privilege | Least privilege, SELinux, signature/permission checks, review |
| SUPY first-party apps | Application-level | Use platform APIs; no implicit system privilege |
| Third-party apps | Untrusted | Android sandbox and user-granted permissions |
| SUPY BRAIN model output | Untrusted | Typed capability requests only; validate and authorize |
| SUPY CLOUD | External service boundary | Authenticated, scoped, tenant-isolated APIs |
| OEM configuration | Validated input | Signed/versioned profiles; protected policy allowlist |

### 6.3 Data classification

At minimum, classify data as:
- Public product metadata.
- Device operational data.
- Personal data.
- Sensitive personal data.
- Authentication secrets and cryptographic keys.

Every data flow must document source, purpose, destination, transport, storage, retention, access control, deletion/export behavior, and whether it can be processed offline.

## 7. SUPY CLOUD integration architecture

### 7.1 Initial service strategy

Start with a **modular backend** with clear internal boundaries. Do not split into microservices until independent scaling, deployment, or isolation requirements justify the operational cost.

Logical domains:
- SUPY ID: identity, sessions, account recovery, and authorization.
- SUPY Drive: user file metadata and object storage integration.
- SUPY Sync: synchronization state and conflict handling.
- SUPY Backup: backup policy, restore workflow, and retention.
- SUPY Workspace: collaboration and productivity features.
- SUPY OEM Console: authorized partner configuration and device fleet metadata.
- SUPY Developer Cloud: documented developer-facing APIs and project management, if approved.

These are product domains, not a claim that separate production services exist.

### 7.2 API boundary
- Use versioned APIs and documented schemas.
- Authenticate devices and users with supported standards and short-lived access credentials.
- Authorize every request against user, device, tenant, and resource scope.
- Apply rate limits, abuse controls, input validation, and audit events.
- Encrypt network traffic using current, supported transport security.
- Keep secrets in a dedicated secret/key-management system, not source code.
- Define API compatibility and deprecation policy before public developer release.

### 7.3 Offline and synchronization behavior
- Core system operation works without cloud.
- Sync operations use durable queues with bounded retries and backoff.
- Conflicts are surfaced or resolved according to a documented per-data-type policy.
- Never silently overwrite user data when conflict semantics are unclear.
- Users can see sync state and understand what is pending.
- Local data remains usable when the service is unavailable, subject to the feature's own design.

### 7.4 Tenant isolation and privacy
- OEM tenants must be isolated at the authorization and data-access layers.
- A tenant identifier supplied by a client is not proof of authorization.
- Backups and restores must be scoped to the correct account/device/tenant.
- Define retention, export, deletion, legal hold, and incident response processes.
- End-to-end encryption claims require a separate key-management and recovery design.

## 8. SUPY BRAIN architecture

### 8.1 Components
- User interface: text and voice interaction surfaces.
- Orchestrator: manages conversation and task planning.
- Model runtime: local or remote inference provider.
- Context provider: retrieves only user-authorized context.
- Capability broker: validates requested system actions.
- Policy and confirmation layer: verifies permission, scope, and confirmation.
- Audit/diagnostics: records minimal, non-secret operational events.

### 8.2 Local and remote inference
- The interface must clearly identify local versus remote processing when relevant.
- Remote processing requires connectivity and appropriate disclosure.
- Local mode must not claim capabilities the installed model cannot perform.
- Model/runtime selection depends on device memory, compute, thermal limits, licensing, and measured quality.
- No specific model is selected in this blueprint.

### 8.3 Action flow
1. User expresses a request.
2. Orchestrator interprets the request and proposes a typed action.
3. Capability broker validates schema, caller, device state, and allowed scope.
4. Policy layer checks required permission and confirmation.
5. The platform API performs the action under its own authorization.
6. Result is returned to the user with an accurate success/failure state.

A model response alone never authorizes an action.

## 9. Security architecture

### 9.1 Baseline controls
- Verified Boot and update verification where supported.
- SELinux enforcing for production.
- Least privilege for system services.
- Android app sandbox and platform permission model.
- Protected credential and key storage using device-supported facilities.
- Secure transport and server-side authorization.
- Dependency and source provenance tracking.
- Security patch and vulnerability response process.
- Redacted logs and minimized diagnostics.

### 9.2 Secrets and signing
- Never commit private signing keys, tokens, passwords, certificates with private material, or production secrets.
- Separate development, test, and production credentials.
- Define key ownership and custody for SUPY and each OEM.
- Use controlled access, rotation, backup, revocation, and incident procedures.
- An OEM must retain ownership/control of its production signing identity as agreed contractually.
- Build systems should consume secrets from an approved secret manager, not repository files.

### 9.3 Threat-model areas
Threat models must cover:
- Malicious or compromised applications.
- Privilege escalation and confused-deputy behavior.
- Malicious or malformed IPC inputs.
- Update supply-chain compromise.
- Physical device loss and unauthorized access.
- Cloud account takeover and cross-tenant access.
- OEM profile tampering.
- AI prompt injection and malicious tool arguments.
- Sensitive notification, clipboard, microphone, camera, and location data exposure.
- Denial of service and resource exhaustion.

### 9.4 Security release gate
No production release with unresolved critical security findings. High findings require documented remediation or explicit risk acceptance by an authorized security owner. This is a process requirement, not a claim of zero vulnerabilities.

## 10. Updates, partitions, and recovery

### 10.1 Update design principles
- Follow the selected AOSP/device-supported OTA architecture.
- Use signed metadata and verified packages.
- Support safe interruption and recovery behavior.
- Apply rollback protection where the boot chain supports it.
- Separate update channels and signing identities for development, test, SUPY production, and OEM production.
- Keep a record of source revision, build inputs, artifacts, signing identity reference, and test results.

### 10.2 Partition and slot decisions
Do not prescribe a universal partition layout in advance. Document the selected device's actual partition scheme, dynamic partition support, A/B or virtual A/B capability, recovery arrangement, vendor_boot/init_boot usage, and update constraints.

### 10.3 Recovery requirements
- Define behavior for failed download, failed verification, insufficient storage, power interruption, install failure, and failed first boot.
- Preserve a known-good boot path where the device update architecture supports it.
- Recovery must not require disabling security verification.
- Factory reset and data-wipe behavior must be explicit and documented.

## 11. Build and release engineering

### 11.1 Source strategy
- Pin the AOSP manifest and revision.
- Track SUPY-owned patches separately with upstream references.
- Keep vendor/device materials in approved locations with license records.
- Do not indiscriminately mirror proprietary blobs.
- Record toolchain versions, build configuration, and build environment.
- Maintain a reproducible build procedure to the extent supported by the upstream/device toolchain.

### 11.2 Build classes
- **Development:** rapid iteration, debug instrumentation, non-production keys.
- **Integration:** controlled merge candidate with automated tests.
- **Release candidate:** production-like configuration and full validation.
- **Production/OEM:** authorized signing, approved configuration, release evidence, and distribution controls.

### 11.3 CI stages
1. Repository policy and secret scanning.
2. Formatting, lint, static analysis.
3. Unit tests.
4. Module and framework integration tests.
5. Build of affected components.
6. Full device build when infrastructure and source are available.
7. Emulator/simulator tests for applicable behavior.
8. Physical-device test suite.
9. Security and dependency review.
10. Artifact provenance, SBOM, release notes, and approval.

CI success is evidence for the stages actually run, not proof of all hardware behavior.

### 11.4 Release artifacts
Each release candidate should include:
- Build identifier and source revision.
- AOSP manifest reference.
- Device target and hardware revision.
- Build environment/toolchain record.
- Test summary and known issues.
- SBOM and license notices.
- Security review status.
- OTA metadata and signing process record.
- OEM profile version, if applicable.

## 12. Repository architecture proposal

The repository is a planning and source-control home for SUPY-owned code and documentation. It should not be treated as a complete AOSP mirror.

Proposed top-level structure (create directories as work is approved):

```text
SUPY/
├── README.md
├── LICENSES/
│   ├── THIRD_PARTY_NOTICES.md
│   └── SOURCE_PROVENANCE.md
├── docs/
│   ├── ARCHITECTURE/
│   ├── DECISIONS/
│   ├── SECURITY/
│   ├── DEVICES/
│   ├── BUILD/
│   ├── RELEASE/
│   ├── OEM/
│   ├── DESIGN_SYSTEM_V1.md
│   ├── SUPY_COMPONENTS_SPEC_V1.md
│   ├── PHASE_2_FOUNDATION.md
│   └── SUPY_OS_ARCHITECTURE_BLUEPRINT_V1.md
├── platform/
│   ├── system-experience/
│   ├── system-apps/
│   ├── platform-services/
│   ├── policy-adapters/
│   └── device-config/
├── cloud/
│   ├── api-contracts/
│   ├── identity/
│   ├── sync/
│   └── tenant-config/
├── brain/
│   ├── capability-contracts/
│   ├── policy/
│   └── runtime-adapters/
├── build/
│   ├── manifests/
│   ├── configs/
│   └── scripts/
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── ui/
│   ├── security/
│   └── device/
└── tools/
    └── validation/
```

This is a target structure, not a statement that these directories or modules already exist. Create folders when their first reviewed content is ready.

### Repository rules
- Keep `main` stable and protect it with review/checks when practical.
- Use short-lived feature branches and focused commits.
- Every architecture change affecting trust boundaries requires an ADR.
- Never commit secrets or unauthorized vendor blobs.
- Keep generated build artifacts out of Git unless there is a reviewed reason.
- Record licenses and upstream provenance for imported code.

## 13. Test architecture

### 13.1 Test levels
- Static checks and source policy.
- Unit tests for pure logic and configuration validation.
- IPC/service integration tests.
- Framework and app integration tests.
- UI automation and accessibility tests.
- Emulator tests for supported generic behavior.
- Physical-device tests for hardware-dependent behavior.
- Security, update, recovery, performance, thermal, and battery tests.

### 13.2 Evidence record
Every device test record must contain:
- Device model and hardware revision.
- SoC/board identifier.
- Build fingerprint and SUPY revision.
- Test suite version and procedure.
- Preconditions and environment.
- Pass/fail result and logs with secrets removed.
- Reproduction steps and linked issue for failures.

### 13.3 Compatibility claims
Use precise labels:
- **Designed:** described in specification.
- **Implemented:** code exists and builds.
- **Emulator tested:** passed stated emulator tests.
- **Device tested:** passed stated tests on named physical device.
- **Qualified:** passed the full approved device acceptance suite.
- **OEM production:** released under an approved OEM agreement and release process.

Never collapse these labels into a generic “supported”.

## 14. Performance and reliability engineering

Measure per reference device:
- Boot-to-home time.
- System UI cold/warm launch.
- Frame pacing and missed frames.
- Memory at idle and under multitasking.
- CPU/GPU load and thermal throttling.
- Battery drain in defined idle/active workloads.
- Storage and OTA package footprint.
- Network reconnect and sync recovery.
- Crash-free sessions and service restart behavior.

Budgets are not set until the exact phone and tablet are chosen and stock baselines are recorded. Report test methodology, repeated measurements, and variance.

## 15. OEM / White Label architecture

### 15.1 Configuration model
An OEM profile may define:
- Brand display name and approved logos.
- Color token overrides within validated contrast bounds.
- Wallpaper, boot animation, and default app selection.
- Region and support contact metadata.
- Device target and permitted feature flags.
- Cloud tenant identifier and approved service endpoints.
- Update channel and signing ownership references.

### 15.2 Protected configuration
An OEM profile must not be allowed to:
- Disable verified boot or package verification.
- Turn off SELinux enforcement in production.
- Remove privacy indicators or permission consent.
- Bypass user/profile data isolation.
- Weaken cryptographic key custody or OTA verification.
- Falsify security patch, certification, or compatibility status.

### 15.3 Profile validation
- Schema version and signature must be validated.
- Unknown fields must fail safely or be ignored according to a documented version policy.
- Protected fields must be rejected.
- Build provenance must include profile version and hash.
- Each OEM must have a separate qualification and release record.

## 16. Operations and support model

Before production, define:
- Supported AOSP baseline and maintenance window.
- Security advisory intake and patch triage.
- Critical incident escalation.
- OTA rollout, pause, and rollback policy.
- Cloud service availability and backup/restore objectives.
- Privacy incident and breach response.
- OEM support ownership and escalation.
- End-of-life and device support sunset policy.

Do not publish uptime, response-time, or support-window promises until operational capacity and contracts support them.

## 17. Architecture decision records required

Create separate ADRs before locking these choices:
1. AOSP baseline and maintenance strategy.
2. Phone reference device and BSP qualification.
3. Tablet reference device and BSP qualification.
4. UI toolkit and System UI integration approach.
5. Kernel/vendor source and licensing strategy.
6. OTA architecture, signing ownership, and recovery model.
7. Cloud identity and tenant isolation.
8. SUPY BRAIN runtime and capability API.
9. Data classification, telemetry, and retention.
10. OEM profile schema and protected settings.
11. Build infrastructure and artifact provenance.
12. GMS strategy, only if a target customer requires it.

## 18. Implementation roadmap

### Stage A — Qualification and architecture freeze
- Select exact phone and tablet models.
- Gather vendor documentation, BSP/source availability, and license terms.
- Review the AOSP support window and device compatibility.
- Approve ADRs for baseline, UI integration, and build strategy.
- Establish the device qualification matrix.

**Exit:** evidence-backed device candidates and approved technical baseline.

### Stage B — Build foundation
- Establish pinned AOSP manifest and build environment.
- Create SUPY-owned integration layer and source provenance records.
- Build an unmodified baseline for the selected target where legally and technically possible.
- Record boot and hardware test evidence.

**Exit:** reproducible baseline build and documented device behavior.

### Stage C — First SUPY vertical slice
- Implement theme and design tokens.
- Implement one core system surface using the selected UI stack.
- Integrate one SUPY-owned service through a reviewed boundary.
- Add unit, UI, RTL, accessibility, and performance tests.
- Validate on phone and adapt the same feature to tablet.

**Exit:** one end-to-end feature implemented and tested on named reference hardware.

### Stage D — System experience expansion
- Expand launcher, navigation, notifications, Quick Settings, Settings, lock integration, and multitasking in prioritized increments.
- Add privacy, permissions, update UI, and recovery integration.
- Run regression and performance suites continuously.

**Exit:** approved critical user flows pass on both qualified reference devices.

### Stage E — Cloud, AI, and OEM readiness
- Add cloud features behind opt-in and offline-safe boundaries.
- Add AI only through capability broker and policy confirmation.
- Validate OEM profiles and separate signing/release process.
- Complete security, legal, support, and release reviews.

**Exit:** customer-specific release evidence and support commitments approved.

---

## 19. Current status and next required inputs

### Established product decisions
- Product scope: smartphones and tablets.
- Commercial model: SUPY Original plus authorized White Label.
- Priority: balance design, performance, and security.
- Preferred architecture: AOSP-based shared platform with device-specific qualification.
- Offline-first core behavior.
- Cloud and AI are optional layers, not privileged shortcuts.

### Not yet established
- Exact phone model and hardware revision.
- Exact tablet model and hardware revision.
- AOSP release and security maintenance baseline.
- Vendor BSP/source rights and device integration feasibility.
- UI toolkit and System UI integration strategy.
- Build infrastructure and signing custody.
- Production cloud hosting, identity, and AI runtime choices.

### Immediate next action
Create and complete a **Phone + Tablet Reference Device Qualification Matrix** before choosing the AOSP baseline or promising device compatibility.

**Architecture status:** proposed and documented; implementation and hardware qualification remain pending.
