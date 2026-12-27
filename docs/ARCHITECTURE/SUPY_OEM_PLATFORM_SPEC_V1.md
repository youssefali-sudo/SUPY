# SUPY OEM Platform Specification v1

- Status: Proposed product and engineering specification
- Date: 2026-12-27
- Owner: SUPY Technologies
- Scope: OEM/ODM delivery model for Android-based SUPY OS on phones and tablets
- Implementation status: Documentation only; no OEM portal, build pipeline, firmware, or partner integration is claimed to be implemented.

## 1. Purpose

SUPY OEM Platform defines how SUPY Technologies can deliver one maintained Android-based operating-system platform to multiple device manufacturers without creating an unrelated operating-system fork for every customer.

The platform must support two commercial identities:

1. **SUPY-branded edition** — the device is marketed with SUPY OS and SUPY's approved product identity.
2. **White Label edition** — an approved OEM/ODM may use its own product name, logo, visual theme, and permitted applications while the underlying SUPY platform and its security requirements remain maintained through a controlled release process.

White Label is a product configuration, not permission to remove security controls, misrepresent certifications, or redistribute components without rights.

## 2. Product principles

- One shared SUPY platform; device-specific integration is isolated in product/device configurations.
- Phone and tablet are first-class form factors from the beginning.
- SUPY core functions must remain usable without SUPY CLOUD connectivity.
- Cloud features are modular, explicitly disclosed, and governed by customer/data-region configuration.
- Security invariants are not OEM branding options.
- Every supported device has an exact model, hardware revision, SoC, BSP, firmware, and validation record.
- A build artifact is not a qualified product until it passes the required device and release gates.
- No GMS availability, carrier approval, security certification, or compatibility claim is made without the relevant authorization and evidence.

## 3. Platform delivery model

### 3.1 Shared platform

The shared platform owns:
- SUPY system experience and adaptive design foundations.
- SUPY settings, system applications, setup experience, and system-level integrations.
- SUPY security policy, permission UX, update client, diagnostics controls, and release metadata.
- SUPY CLOUD and SUPY BRAIN client interfaces with offline-safe behavior.
- Supported language, accessibility, and localization foundations.
- Compatibility and quality gates shared across device families.

### 3.2 Device integration layer

Each device integration owns, subject to vendor rights and source availability:
- Product make/model identifiers and hardware revision mapping.
- Kernel configuration, kernel modules, device tree, and vendor-specific build configuration.
- HALs, firmware, proprietary vendor components, and hardware service configuration.
- Display, touch, audio, camera, GPU, sensors, Wi-Fi, Bluetooth, USB, charging, battery, and thermal integration.
- Cellular modem, radio interface, IMS, emergency calling, and carrier configuration for phones where applicable.
- Tablet-specific input, dock, stylus, external display, and peripheral integration where supported.

Device integration must not silently fork shared SUPY security or update policy.

### 3.3 OEM product configuration

A signed and schema-validated OEM configuration may specify:
- Product display name and approved brand assets.
- Boot animation and approved wallpapers.
- Accent palette, typography options, icon treatment, and permitted layout presets.
- Preinstalled application allowlist and default-app selections.
- Region, language, keyboard, and regulatory notice settings.
- Optional SUPY CLOUD tenant and service availability.
- Support URLs, warranty/support contact details, and OEM-specific legal notices.

Configuration is versioned, reviewed, signed, and associated with exact product targets. Arbitrary executable code, hidden privilege grants, or unreviewed system overlays are not accepted as branding configuration.

## 4. Customization boundaries

| Area | OEM may configure | Protected SUPY invariant |
|---|---|---|
| Identity | Product name, logo, approved boot artwork | Accurate Android/AOSP and third-party notices; no false certification claims |
| Appearance | Approved colors, wallpapers, typography presets | Accessibility minimums, readable contrast, permission clarity |
| Apps | Approved preload list and default handlers | Malware screening, permission policy, uninstall/disable rules as contracted |
| Cloud | Enable eligible services, choose approved tenant/region | Data minimization, consent, isolation, deletion and export requirements |
| AI | Enable supported local/remote features | Explicit permissions, user control, no silent high-impact device actions |
| Updates | Release window coordination and customer rollout rings | Signed packages, rollback protections where supported, security fixes and recovery path |
| Security | OEM-specific enterprise policy within supported controls | Verified Boot chain, SELinux enforcement, least privilege, secure update verification |
| Diagnostics | Approved support bundle and retention settings | User disclosure, data minimization, access control, retention limits |

A customization request that weakens a protected invariant must be rejected or handled through a formally reviewed architecture decision and security assessment. A commercial contract cannot substitute for technical validation.

## 5. OEM lifecycle

1. **Partner intake** — identify legal entity, product category, target countries, expected volumes, support expectations, and intended branding model.
2. **Technical discovery** — collect exact SoC, board, display, memory, storage, radio, peripheral, BSP, kernel, firmware, bootloader, and vendor-support information.
3. **Rights and compliance review** — establish source access, binary redistribution rights, open-source notice obligations, trademark rules, GMS requirements if requested, radio/country approvals, privacy obligations, and update responsibilities.
4. **Platform feasibility gate** — verify that the supplied BSP and vendor material can support the required AOSP baseline and SUPY security/update design.
5. **Product definition** — create an immutable product target with device identifiers, supported configurations, feature matrix, and ownership responsibilities.
6. **Integration** — connect device-specific components to the shared SUPY platform; keep changes reviewable and traceable.
7. **Validation** — run build, boot, functional, compatibility, performance, security, privacy, recovery, and update tests.
8. **Release approval** — approve signed artifacts, notices, version metadata, test evidence, and support ownership.
9. **Manufacturing handoff** — provide authorized release artifacts and documented provisioning instructions through an access-controlled channel.
10. **Operations** — manage rollout rings, vulnerability response, OTA health, customer support, end-of-life notices, and archival of release evidence.

No partner advances to integration solely on the basis of a marketing specification or chipset family name.

## 6. Required partner technical package

Before integration, request and review:

- Exact commercial model and hardware revision identifiers.
- SoC/chipset and board documentation.
- Supported Android/AOSP baseline and BSP release.
- Kernel source, configuration, device tree, modules, and build instructions.
- Vendor images, firmware, HALs, proprietary libraries, and redistribution terms.
- Bootloader state, unlock/lock procedure, Verified Boot design, signing interfaces, and recovery method.
- Partition layout, dynamic partition/AVB details where applicable, and OTA mechanism.
- Radio/modem/IMS documentation and carrier test responsibilities for phones.
- Hardware feature list and known limitations.
- Security patch delivery process and vendor support lifecycle.
- Manufacturing flashing/provisioning process and factory reset behavior.
- Legal notices, open-source attribution materials, and third-party license inventory.

Missing or restricted items are recorded as blockers, not silently replaced with assumptions.

## 7. Build and release pipeline

The intended pipeline is:

```text
Approved SUPY source baseline
        +
Approved device integration package
        +
Reviewed OEM product configuration
        |
        v
Reproducible / traceable build workflow
        |
        v
Automated static, unit, integration and policy checks
        |
        v
Device test and security validation
        |
        v
Release candidate + evidence bundle
        |
        v
Authorized signing process
        |
        v
OEM-approved staged OTA / factory delivery
```

Pipeline requirements:
- Pin source revisions, toolchains, manifests, and vendor package versions.
- Produce a bill of materials and license/notice inventory.
- Keep signing keys outside ordinary CI logs, source control, and developer workstations.
- Separate development, test, release-candidate, and production signing authority.
- Record build provenance, artifact hashes, test results, approvals, and release notes.
- Prevent an unreviewed OEM configuration from entering a production build.
- Support per-product release channels without losing shared-platform security fixes.
- Define artifact retention, access revocation, and incident response.

The actual build-host design and cost must be validated separately against AOSP build requirements. GitHub source control is not itself a full Android build environment.

## 8. OTA and support ownership

A written responsibility matrix is required for every OEM program.

| Responsibility | SUPY | OEM/ODM | Shared / contract-defined |
|---|---|---|---|
| Shared SUPY framework fixes | Owns | Informed / validates | No |
| Device BSP and vendor driver fixes | Coordinates integration | Supplies and maintains vendor package | Often |
| Production signing keys | Only if contractually assigned | Only if contractually assigned | Explicit custody agreement |
| OTA infrastructure | Provides platform design/service if contracted | Provides device fleet and rollout requirements | Yes |
| Carrier/regulatory approvals | Technical support as agreed | Product-market responsibility | Contract-defined |
| Customer warranty | No default assumption | OEM responsibility | Contract-defined |
| Vulnerability triage | Shared platform triage | Vendor component escalation | Yes |
| End-of-life planning | Shared platform policy | Device sales/support timeline | Yes |

OTA requirements include signed metadata and payloads, staged rollout, pause/stop controls, failure telemetry with privacy safeguards, recovery behavior, rollback policy, and a documented security update commitment. Rollback behavior must respect Android Verified Boot and device-specific anti-rollback mechanisms.

## 9. SUPY CLOUD tenant model

If cloud services are included:
- Each OEM/customer receives a logically isolated tenant or an explicitly documented equivalent isolation model.
- Tenant identity is not inferred from a client-controlled string alone; server-side authorization is required.
- Data region, retention, backup, deletion, export, and support access are contractually defined.
- SUPY ID, Drive, Sync, Backup, Workspace, and device management can be licensed independently where product design permits.
- A device must clearly show which services are active and which organization administers them.
- Cloud outage must not disable core local device functions.
- Enterprise administration must not expose personal content beyond documented and authorized policy.

Cloud tenancy, encryption-key ownership, and data residency remain open architecture decisions until threat modeling and customer requirements are approved.

## 10. GMS, applications, and intellectual property

- SUPY OS is based on AOSP; this does not automatically grant Google Mobile Services, Google Play, or Google certification.
- GMS must be treated as a separate OEM licensing, compatibility, and certification workstream.
- AOSP and third-party components retain their respective licenses and attribution obligations.
- Vendor binaries may be used or redistributed only where the relevant agreements permit it.
- SUPY branding and OEM branding must not imply ownership of third-party trademarks.
- App compatibility must be tested against the selected Android API level and applicable compatibility requirements; it must not be assumed from a successful boot.

## 11. Commercial packaging hypotheses

These are packaging options for customer discovery, not approved prices or contractual offers:

- **SUPY Core License:** shared operating-system platform and maintenance.
- **SUPY White Label:** approved OEM identity and product configuration.
- **SUPY Cloud Services:** optional per-device or tenant service package.
- **SUPY Managed Updates:** release coordination, OTA operations, and security maintenance.
- **SUPY Enterprise Add-ons:** fleet policy, enrollment, diagnostics, and support integrations.

Pricing, minimum order quantities, support SLAs, maintenance duration, and regional obligations require real partner discovery and cost modeling.

## 12. Qualification gates

A device/product target is not marked SUPY-supported until all applicable gates pass:

- **G0 — Rights:** required source, binary, trademark, and redistribution rights are documented.
- **G1 — Buildability:** pinned source and vendor package produce a traceable build.
- **G2 — Boot and recovery:** boot chain, verified boot, factory restore, and recovery are validated.
- **G3 — Core hardware:** display, touch, audio, connectivity, sensors, charging, battery, thermal, and relevant radio functions pass.
- **G4 — Android compatibility:** applicable platform compatibility tests and app behavior are assessed.
- **G5 — Security:** SELinux, permissions, attack-surface review, signing, update, and vulnerability checks pass the defined baseline.
- **G6 — Performance:** startup, memory, thermal, battery, animation, and sustained-load budgets are measured on physical hardware.
- **G7 — OTA:** staged update, interruption, recovery, and rollback protections are tested.
- **G8 — Product readiness:** localization, accessibility, legal notices, support contacts, and release documentation are complete.

A failed gate blocks the support claim for that product target. Emulator success does not replace physical-device qualification.

## 13. Initial implementation sequence

1. Finalize the SUPY shared-platform versus device-integration boundary.
2. Define a versioned OEM configuration schema and validation rules.
3. Define the device support manifest and hardware qualification record.
4. Define build provenance, artifact naming, and release evidence format.
5. Define signing-key custody and OTA responsibility model.
6. Prototype one internal product configuration without claiming hardware support.
7. Validate the workflow on an authorized reference device when build infrastructure and device access are available.
8. Conduct OEM discovery before promising commercial compatibility or delivery dates.

## 14. Open decisions

- ODR-008: White Label customization limits and protected invariants.
- ODR-009: Commercial OEM chipset/BSP family and long-term support commitment.
- ODR-011: OEM configuration schema, signing authority, and approval workflow.
- ODR-012: Production OTA service ownership, hosting, and SLA.
- ODR-013: GMS requirement by target market and customer segment.
- ODR-014: SUPY/OEM signing-key custody and manufacturing handoff model.
- ODR-015: Support lifecycle and minimum security maintenance commitment.

## 15. Acceptance criteria for this specification

This specification is accepted as a planning baseline when the project owner confirms:
- SUPY-branded and White Label delivery are both supported product directions.
- Shared platform and device integration remain separate.
- Security invariants cannot be disabled through ordinary branding configuration.
- Every OEM target requires documented rights and qualification evidence.
- Cloud services remain optional for core offline operation.
- No device, certification, or commercial support claim is made before its gates pass.
