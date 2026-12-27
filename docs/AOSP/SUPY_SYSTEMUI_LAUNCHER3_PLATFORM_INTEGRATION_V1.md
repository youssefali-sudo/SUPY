# SUPY SystemUI + Launcher3 Platform Integration v1

- Status: Engineering specification
- Product: SUPY OS (AOSP-derived operating system)
- Scope: Phones and tablets
- Depends on: Approved AOSP release/manifest, a successful unmodified AOSP baseline, target-specific product configuration, and reference-device decision
- Implementation status: Not implemented in an AOSP source tree; no system image or device test is claimed

## 1. Purpose

Define how SUPY's home experience and core system surfaces become native parts of the SUPY Android system image.

SUPY OS is not a standalone launcher APK. The home screen is one platform component inside the operating system. The system image also contains and integrates Android framework services, SystemUI, Settings, keyguard, package management, and other trusted platform components.

This document is an integration contract, not a claim that these components have already been modified or built.

## 2. Platform ownership map

| Experience | Platform owner | SUPY integration boundary |
|---|---|---|
| Home screen, app drawer, folders, widgets, workspace | AOSP Launcher3 / approved platform home implementation | SUPY-owned platform source changes and product resources; preserve Android HOME and package APIs |
| App labels and app icons | PackageManager / LauncherApps and app-provided resources | Resolve each installed app's real label and icon; preserve adaptive icon layers, masks, density and user/profile behavior |
| Status bar, notification shade, Quick Settings, system dialogs owned by SystemUI | AOSP SystemUI | Reviewed SystemUI source changes and approved resource configuration; never imitate these surfaces from an ordinary app |
| Lock screen and credential challenge | Android Keyguard and credential framework | Visual integration only through supported platform resources and code; authentication remains platform-owned |
| Privacy indicators and privacy chip | Android framework + SystemUI | Preserve authoritative camera, microphone and location indicators and their system-controlled behavior |
| Recent tasks and app switching | ActivityTaskManager / WindowManager with Launcher3 and SystemUI integration | Keep task lifecycle, app transitions, multi-window and user isolation intact |
| Settings and privileged device controls | AOSP Settings and framework services | Integrate SUPY information architecture with real platform APIs; never simulate a successful setting change |
| App install/update and per-user visibility | PackageManager and user/profile services | Do not bypass package verification, install policy, profile boundaries or user restrictions |

## 3. App icon and identity contract

1. Every third-party or user-installed app keeps its own application identity and icon resources.
2. The home surface resolves labels and icons through Android platform package APIs for the active user/profile.
3. Adaptive icons must retain their foreground/background layers and platform masking behavior. Do not flatten every app into one SUPY shield.
4. SUPY's approved shield/S identity is reserved for SUPY OS surfaces: system branding, SUPY-owned settings/about identity, boot presentation, and SUPY-owned system components where appropriate.
5. Theming may provide supported themed-icon behavior only where the selected Android branch and app resources support it. Missing themed assets must fall back cleanly to the app's normal icon.
6. App shortcuts, widgets, work-profile badges, disabled/suspended states, clone/profile distinctions, and accessibility labels must remain meaningful.
7. No app icon or label is to be hardcoded into a static home-screen catalogue as a substitute for PackageManager discovery.

## 4. SystemUI integration contract

SystemUI remains the trusted owner of:
- Status bar and navigation/gesture surfaces.
- Notification shade, notification interactions and lock-screen redaction.
- Quick Settings tiles and their authoritative platform state.
- System privacy indicators and related affordances.
- System-owned transient dialogs and keyguard integration points.

SUPY customization sequence:
1. Inventory the exact SystemUI packages, resource names, overlayable declarations, service interfaces and tests in the pinned AOSP branch.
2. Start with non-security-critical visual resources and approved product configuration.
3. Make code changes only where a reviewed product requirement cannot be met by supported configuration or resource overlays.
4. Keep permission prompts, credential confirmation, privacy indicators, notification access and trusted system dialogs under their existing platform owners.
5. Add regression coverage for shade expansion, notification actions, QS state synchronization, rotation, insets, accessibility and user switching.

Never hide, spoof, delay, or visually misrepresent a privacy indicator or security decision.

## 5. Launcher3 integration contract

Launcher3 is integrated as the system's home implementation through the selected product's AOSP build configuration. It is not the SUPY OS itself and must not be treated as a separate APK deliverable.

Required integration work after the AOSP branch is pinned:
1. Inspect the branch's Launcher3 source, build definitions, manifest, resource overlays and tests.
2. Define SUPY workspace and app-drawer design against existing Launcher3 extension points before changing core behavior.
3. Use PackageManager/LauncherApps data for installed apps, profiles, labels, icons, shortcuts and package changes.
4. Preserve adaptive icons, widgets, deep shortcuts, accessibility semantics, drag/drop, rotation, multi-window and user/profile separation.
5. Keep the default HOME role and system package configuration explicit in the target-specific product makefiles.
6. Avoid hardcoded package lists and avoid replacing all app icons with SUPY artwork.
7. Test app install/uninstall/update, package icon changes, profile lock/unlock, safe mode behavior where applicable, and launcher process restart/recovery.

Do not create or add a new standalone launcher APK workflow as the OS delivery path.

## 6. Resource overlays and product customization

Runtime Resource Overlays (RROs) may be used only for resources that exist in the target package and are exposed under the target branch's overlay policy.

Rules:
- An RRO changes resources; it does not replace application code or add platform behavior.
- Inspect the target package's `overlayable.xml`, package name, resource names and policies before authoring any overlay.
- On Android 11 and later, use the branch-supported OverlayConfig mechanism where appropriate; verify the exact branch behavior before adding configuration.
- Keep overlays product-scoped and narrowly targeted. Do not apply broad global overrides without a reviewed compatibility reason.
- Do not overlay credential, permission, privacy, or other security-sensitive resources without a dedicated security review.
- Use source-level SystemUI/Launcher3 changes only when overlays and supported configuration are insufficient.

No RRO manifest, Android.bp, OverlayConfig, PRODUCT_PACKAGES entry, or target makefile inclusion should be invented before the exact AOSP branch and product target are known.

## 7. Phone and tablet behavior

Use adaptive window classes and platform window metrics rather than device-model name checks.

### Compact
- One primary content pane.
- Reachable navigation and controls.
- Respect cutouts, gesture insets, keyboard, rotation and display scaling.

### Medium
- Optional navigation rail or compact side navigation.
- Two-pane layouts only where content benefits from them.
- Keep touch targets and focus order consistent.

### Expanded
- Persistent navigation and multi-pane workspace where appropriate.
- Support resizable windows, keyboard/mouse/trackpad and stylus.
- Do not assume a tablet is simply a stretched phone layout.

For multiple displays, validate launcher and system-decoration behavior against the selected Android branch and actual display capabilities. Do not claim multi-display support from a static mockup.

## 8. Security and compatibility invariants

- Verified Boot, SELinux enforcement, platform signing and privileged permission allowlists remain enabled and correctly configured.
- No SUPY UI component may grant itself permissions or bypass framework authorization.
- Keyguard and credential verification remain platform-owned.
- Privacy indicators remain visible and authoritative.
- Notifications obey channel settings, lock-screen redaction and user controls.
- Work profiles and secondary users retain package and data isolation.
- SystemUI and Launcher3 changes must not weaken task isolation or app lifecycle enforcement.
- White Label customization is limited to reviewed identity and presentation values; it cannot disable platform security controls.

## 9. Implementation sequence and evidence gates

| Gate | Work | Evidence required |
|---|---|---|
| P0 | Pin AOSP release and manifest; review source licenses and branch | Exact manifest revision and source provenance record |
| P1 | Build and boot unmodified AOSP baseline | Build logs, image hashes, emulator boot evidence and baseline test results |
| P2 | Inspect Launcher3/SystemUI build graph and overlayable resources | Branch-specific source inventory and reviewed integration map |
| P3 | Integrate SUPY identity resources only | Successful product build; overlay/resource validation; before/after screenshots |
| P4 | Integrate Launcher3 home experience | Build and boot evidence; app/package/profile/widget/accessibility regression results |
| P5 | Integrate SystemUI changes incrementally | Build and boot evidence; notification/QS/privacy/keyguard regression results |
| P6 | Validate phone/tablet layouts and performance | Measured results on declared emulator/device configurations |
| P7 | Run compatibility and security gates | Relevant CTS/VTS and project-specific results, security review and issue disposition |

A gate is not complete because its source files or design specification exist. It requires the evidence listed in the table.

## 10. Minimum regression matrix

- Install, update, disable, enable and uninstall apps; verify app labels and icons refresh.
- Adaptive icon rendering with and without themed-icon assets.
- Personal and work-profile app visibility and badges.
- Widgets, shortcuts, folders, search and accessibility labels.
- Notification delivery, grouping, actions, redaction and user controls.
- Quick Settings state synchronization with the actual framework service.
- Camera/microphone/location privacy indicators.
- Lock-screen authentication and trusted permission flows.
- RTL Arabic and LTR English, large font, display scaling and contrast.
- Compact, medium and expanded layouts; portrait, landscape and split-screen.
- Process restart, low-memory recovery, offline operation and user switching.
- Battery, memory, cold-start and frame-jank measurements on declared hardware.

## 11. Explicitly blocked until prerequisites exist

The following must wait until a real AOSP checkout and exact product target are selected:
- Concrete Launcher3 or SystemUI source patches.
- Android.bp / Android.mk integration modules.
- PRODUCT_PACKAGES and product inheritance changes.
- RRO packages, overlay manifests and OverlayConfig.
- Product-specific HOME resolution and package placement decisions.
- Claims of bootability, performance, compatibility or device support.

Do not select a physical device, kernel, vendor tree, firmware or lunch target by guesswork.

## 12. Current truth

This specification has been prepared for repository review. At this point:
- No AOSP source tree has been synced.
- Launcher3 and SystemUI have not been modified in AOSP source.
- No platform overlays have been compiled or installed.
- No SUPY system image has been built or booted.
- No phone or tablet has been flashed or qualified.

The next engineering blocker remains the AOSP baseline, build host and reference platform decisions recorded in `docs/STATUS.md`.
