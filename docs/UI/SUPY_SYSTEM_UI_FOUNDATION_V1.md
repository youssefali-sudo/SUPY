# SUPY System UI Foundation v1

- Status: Proposed engineering specification
- Scope: Phones and tablets
- Depends on: AOSP baseline, reference-device decision, SUPY Design System v1, component specification v1
- Implementation status: Not implemented

## 1. Goal

Define a coherent SUPY-owned system experience while preserving Android platform security, accessibility, application compatibility, and device-specific behavior.

This document is not a claim that a custom SystemUI or ROM exists.

## 2. Platform ownership boundaries

| Surface | Intended ownership | Integration constraint |
|---|---|---|
| Launcher / Home | SUPY app | Must use public platform APIs where possible; default-home role is explicit |
| Settings experience | SUPY app and approved platform settings extensions | Security-sensitive settings remain enforced by trusted framework/services |
| Quick Settings | AOSP SystemUI integration | Must not be replaced by an ordinary overlay app |
| Status bar / privacy indicators | AOSP SystemUI integration | Preserve protected indicators and platform privacy behavior |
| Lock screen | AOSP keyguard integration | Authentication and credential verification remain platform-owned |
| Notifications | AOSP notification shade/SystemUI | Respect notification access, redaction, channels, and user controls |
| Recents / multitasking | AOSP task and window-management integration | Do not bypass task isolation or app lifecycle rules |

The first UI prototype must be clearly labeled as a launcher/surface prototype. It must never pretend to be a trusted lock screen, permission controller, or system security surface.

## 3. Shared architecture

- One responsive information architecture for phones and tablets.
- Compact, Medium, and Expanded window classes; avoid model-name branching.
- Design tokens are semantic and versioned in `config/ui/design-tokens.v1.json`.
- UI state is separate from privileged system state.
- Platform operations are requested through documented Android APIs or narrowly scoped platform interfaces.
- No UI component may grant itself permissions, alter verified boot, weaken SELinux, or bypass user authentication.
- Cloud and AI integrations are optional; core navigation and settings discovery must remain useful offline.

## 4. Initial module boundaries

1. `supy-launcher`: home, app drawer, folders, shortcuts, search entry.
2. `supy-settings-experience`: navigation and presentation for non-sensitive preferences; delegates protected settings to platform-owned flows.
3. `supy-systemui-integration`: reviewed AOSP patches/extensions for status bar, quick settings, notifications, and keyguard. Not an ordinary app.
4. `supy-ui-foundation`: tokens, typography, shapes, spacing, localization helpers, adaptive layout primitives.
5. `supy-ui-testkit`: screenshot, accessibility, state, and adaptive-layout test fixtures.

These are logical boundaries, not existing build modules.

## 5. UI state contract

Every asynchronous surface must represent:
- initial / loading
- content / ready
- empty (when meaningful)
- recoverable error with retry
- unavailable / unsupported capability
- offline behavior
- permission denied, where relevant

Do not infer system truth from a UI toggle. Display the authoritative state returned by the platform service. Disable or explain unavailable controls rather than silently simulating success.

## 6. Adaptive behavior

- Compact: one primary pane; navigation remains reachable with one hand.
- Medium: navigation rail or compact side navigation; detail pane when useful.
- Expanded: persistent navigation and multi-pane layouts where content benefits.
- Respect cutouts, system bars, gesture and IME insets, display scaling, rotation, split-screen, and resizable windows.
- Support touch, keyboard, mouse/trackpad, stylus, and accessibility services exposed by the platform.

## 7. Security and privacy invariants

- Lock-screen authentication remains in Android's trusted keyguard/credential path.
- Permission decisions remain in trusted platform permission controllers.
- Privacy indicators for camera, microphone, and location must not be hidden or spoofed.
- Notification redaction follows platform lock-screen settings.
- UI must not log credentials, tokens, private notification content, or biometric material.
- AI output is untrusted and cannot invoke privileged actions without a separate authorized broker and required user confirmation.
- White Label configuration may change approved visual tokens and identity only; it cannot disable security or privacy controls.

## 8. Performance principles

- Avoid continuous blur, expensive compositing, and always-running animations.
- Lazy-load nonessential content and defer cloud requests until explicitly needed.
- Keep home and core settings useful offline.
- Establish measured budgets only after reference hardware and baseline are selected; do not invent universal frame-time or memory guarantees.
- Measure cold start, warm start, frame jank, memory, battery impact, and background work on each qualified device tier.

## 9. Verification plan

Required before a surface is marked implemented:
- Unit tests for state reducers and formatting.
- UI tests for loading, empty, error, offline, and permission states.
- RTL/LTR and large-font tests.
- Compact / Medium / Expanded layout tests.
- Accessibility semantics and focus-order checks.
- Security review for any platform privilege or overlay.
- Performance and battery measurements on reference hardware.
- Integration tests on a real device for platform-owned surfaces.

## 10. Non-goals for this foundation

- No custom kernel or bootloader.
- No replacement authentication implementation.
- No fake system dialogs or overlay-based lock screen.
- No assumption that a generic Android app can replace SystemUI.
- No claim of AOSP build, boot, hardware compatibility, or production readiness.

## 11. Exit criteria

This specification workstream is ready for implementation planning when:
- Surface ownership and trust boundaries are reviewed.
- Design tokens validate against the design system.
- Required states and adaptive behavior are mapped.
- The AOSP baseline and reference device are selected before platform integration.
- A build host and integration strategy are available.