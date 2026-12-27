# SUPY OS Component Specification v1.0

**Status:** Proposed implementation contract  
**Parent specification:** `docs/DESIGN_SYSTEM_V1.md`  
**Product scope:** Shared SUPY OS platform for phones and tablets  
**Priority:** Balanced Excellence — design quality, performance, security, accessibility  
**Important:** This document specifies expected behavior. It does not claim that any component has been implemented, built, or tested.

---

## 0. How to use this specification

Every component implementation must define:
- Purpose and user-visible behavior.
- Inputs, outputs, events, and state ownership.
- Loading, empty, error, disabled, offline, and recovery behavior where applicable.
- Accessibility labels, focus order, keyboard behavior, and touch targets.
- RTL/LTR behavior and localization.
- Compact, medium, and expanded layout behavior.
- Privacy and security implications.
- Unit, integration, UI, performance, and device tests.

A component is not complete because its default screen looks correct. It is complete only when its states, accessibility, failure paths, and tests are addressed.

### Requirement labels

- **MUST:** release-blocking requirement.
- **SHOULD:** expected unless a documented reason exists.
- **MAY:** optional capability, subject to device and product scope.

## 1. Platform-wide component contract

### 1.1 State and lifecycle
- Components MUST distinguish transient UI state from durable user settings and system state.
- Components MUST handle process recreation and configuration changes without losing important user work.
- Components MUST cancel or pause work when their lifecycle no longer permits it.
- Components MUST expose a clear state for loading, success, failure, and retry when asynchronous work is visible.
- Components MUST avoid duplicate actions caused by repeated taps, lifecycle callbacks, or network retries.
- Components SHOULD preserve scroll position and navigation context when returning from a detail surface.

### 1.2 Input and interaction
- Touch is the baseline input; keyboard, mouse/trackpad, stylus, and switch access MUST be supported where the device/platform exposes them.
- Essential actions MUST NOT depend on an undocumented gesture.
- Long-press actions MUST have an accessible alternative.
- Focus MUST be visible and logically ordered.
- Interactive targets SHOULD meet the 48 x 48 dp target in the Design System.
- Destructive actions MUST be distinguishable from ordinary actions and provide proportionate confirmation or undo.

### 1.3 Layout and windowing
- Components MUST use window size classes and available insets, not hard-coded device model checks.
- Components MUST adapt to Compact, Medium, and Expanded widths.
- Components MUST account for status/navigation bars, display cutouts, IME, gesture insets, and window resizing.
- A component MUST NOT assume it owns the full screen.
- Dialogs, popovers, and sheets MUST remain inside the usable window and support large text.

### 1.4 Internationalization
- All user-facing strings MUST be externalized for localization.
- Arabic MUST use correct RTL layout and shaping; English MUST use LTR.
- Mixed-direction text (URLs, email addresses, serials, code, numbers) MUST be isolated so punctuation and ordering remain correct.
- Icons with directional meaning SHOULD mirror in RTL; brand marks and non-directional symbols MUST NOT be mirrored.
- Dates, times, calendars, units, and number formatting MUST follow user locale and explicit system settings.

### 1.5 Security and privacy
- System surfaces MUST use trusted system identity and MUST NOT be visually spoofable by ordinary apps.
- Sensitive content MUST respect lock-screen privacy settings.
- Permission and security decisions MUST be made by trusted system components, not by app-provided imitation dialogs.
- Components MUST avoid logging passwords, tokens, private notification contents, biometric data, or other secrets.
- System overlays MUST be permission-controlled and visibly attributable to the app or system that owns them.

---

## 2. System shell and navigation

### 2.1 Status bar / system status area
**Purpose:** Communicate essential device state without overwhelming content.

Required indicators, subject to device hardware:
- Time and date context.
- Battery level and charging state.
- Cellular/network connectivity and signal state.
- Wi-Fi state.
- Active privacy indicators for camera, microphone, and location when applicable.
- Active system modes that materially affect behavior (for example, Do Not Disturb).

Behavior:
- Indicator order and density adapt to width and display cutouts.
- Critical privacy indicators MUST remain visible and understandable.
- Apps MUST NOT draw over protected status indicators in a way that conceals them.
- Tapping a status area MAY open the relevant quick setting or system detail where appropriate.
- Provide an accessible description for each indicator; do not rely on icon shape alone.

States: normal, restricted connectivity, no service, low battery, charging, privacy use active, indicator overflow.

### 2.2 Navigation system
Support the device's available navigation mode:
- Gesture navigation.
- Three-button navigation where configured.
- Keyboard navigation for windowed/tablet use.

Requirements:
- Back behavior MUST be predictable and follow the active navigation hierarchy.
- Edge gestures MUST not make essential in-app controls unreachable.
- The system MUST provide a discoverable alternative to gesture-only actions.
- Navigation mode changes MUST not strand users in a screen.
- Back handling MUST respect nested navigation and modal surfaces.

### 2.3 Home screen and launcher
Core areas:
- App grid and app drawer.
- Dock/favorites.
- Search entry.
- Widgets where supported.
- Folders and shortcuts.
- Wallpaper and layout customization.
- Home-screen edit mode.

Requirements:
- Users MUST be able to add, move, remove, and organize shortcuts without accidental deletion of installed apps.
- Grid density and icon sizing SHOULD adapt to screen size and user preferences.
- Empty search results MUST provide a useful recovery path.
- Search MUST distinguish local apps/settings from online results and disclose when a query leaves the device.
- Launcher customization MUST not bypass app installation security.
- Home screen state SHOULD survive restart and launcher process recreation.

### 2.4 App drawer and app search
- Search installed apps and supported system destinations.
- Provide recent/frequent suggestions only under a clear and configurable policy.
- Do not upload local search terms to SUPY CLOUD by default.
- Search results MUST be keyboard- and screen-reader-accessible.
- Include clear no-result, indexing, and restricted-profile states.
- App launch MUST respect user/profile restrictions and package verification.

### 2.5 Quick Settings / Control Center
Core controls, depending on device capability:
- Wi-Fi, Bluetooth, airplane mode, mobile data, hotspot.
- Do Not Disturb and sound mode.
- Brightness and volume entry points.
- Battery saver and power-related modes.
- Screen rotation and screen capture controls.
- Flashlight where hardware exists.
- Privacy controls and active microphone/camera/location indicators.
- Device-specific controls only when hardware supports them.

Requirements:
- A tap MUST have a clear state transition and feedback.
- Long-press SHOULD open the corresponding detailed settings page.
- Unavailable controls MUST explain why they are unavailable.
- Controls MUST reflect actual system state, not optimistic UI state.
- High-impact toggles MUST not silently change unrelated settings.
- Layout MUST support one-handed phone reach and tablet/windowed input.
- Users MUST be able to edit tile order and visibility, subject to essential safety/privacy indicators.

### 2.6 Notification shade
Required capabilities:
- Group related notifications.
- Expand/collapse notification details.
- Expose supported actions and reply controls.
- Clear individual notifications and eligible groups.
- Notification history where enabled by user and supported by platform policy.
- Distinguish silent, ongoing, and alerting notifications.

Requirements:
- Respect per-app notification channels and user choices.
- Lock-screen display MUST follow the user's sensitive-content preference.
- Notification actions MUST be authenticated where the underlying action is sensitive.
- Grouping MUST not hide urgent or time-critical information.
- Provide empty, muted, permission-denied, and notification-access-disabled states.
- Do not expose notification content to cloud services without explicit, informed opt-in.

### 2.7 Recents / task switcher
- Show active tasks with clear app identity.
- Support switching, dismissing, and returning to a task.
- Provide split-screen or windowing actions only when supported.
- Dismissal MUST not be represented as secure data deletion.
- Sensitive previews SHOULD be obscured according to secure-window and profile policy.
- Handle tasks that crash, disappear, or are unavailable.
- Tablet layout SHOULD use available space without excessively scaling phone cards.

### 2.8 Edge panel / contextual shelf
- Optional, user-configurable shortcut surface.
- Must not obstruct system navigation or app controls.
- Must support alternative access for keyboard and assistive technology.
- Must be disableable.
- Must not become a hidden channel for privileged system actions.
- Must adapt its edge and alignment correctly in RTL and landscape.

---

## 3. Multitasking and window management

### 3.1 Split screen
- Offer only when both apps and the device configuration support multi-window.
- Provide clear divider, resize affordance, and exit behavior.
- Preserve app state when resizing.
- Prevent minimum-size violations and unusable panes.
- Provide an accessible way to change focus between panes.
- Respect secure-window restrictions and app opt-outs.

### 3.2 Floating windows
- Support move, resize, minimize, maximize, and close where platform support exists.
- Show a clear ownership indicator and accessible window controls.
- Avoid covering critical system privacy indicators.
- Do not allow arbitrary apps to create deceptive system-like overlays.
- Persist window geometry only where appropriate and safe.
- On compact screens, prefer a simpler task-switching fallback if floating windows would make content unusable.

### 3.3 Tablet desktop mode
- Optional adaptive desktop shell for supported devices.
- Taskbar with app launch, active tasks, and system status.
- Resizable windows with clear focus and z-order.
- Keyboard shortcuts MUST be documented and discoverable.
- Pointer hover states MUST not replace touch states.
- External display behavior MUST be separately qualified.
- Desktop mode MUST not be claimed until tested on a real supported device and display configuration.

### 3.4 Drag and drop
- Define valid drag sources and destinations.
- Provide clear hover/drop affordances.
- Support touch and pointer input.
- Offer a non-drag alternative for accessibility.
- Reject unsupported or unsafe file/content transfers with an understandable explanation.
- Respect app, profile, and URI permission boundaries.

---

## 4. Lock screen, authentication, and setup

### 4.1 Lock screen
- Display time, date, and permitted notifications.
- Provide clear entry to emergency calling or device-supported emergency features where legally and technically supported.
- Respect lock-screen privacy settings.
- Prevent untrusted apps from imitating the trusted lock screen.
- Keep biometric and credential prompts within trusted platform UI.
- Avoid exposing sensitive shortcuts before authentication.

### 4.2 Device unlock
- Integrate supported platform credential and biometric APIs; do not invent a proprietary biometric storage system.
- Biometric matching and templates MUST remain within the secure hardware/platform boundary provided by the device.
- Always provide an approved fallback credential path.
- Rate-limit repeated failures according to platform security policy.
- Never expose biometric templates or raw biometric data to apps, logs, SUPY CLOUD, or SUPY BRAIN.

### 4.3 First-run setup wizard
Stages:
1. Welcome and language.
2. Accessibility setup.
3. Region, date, time, and network.
4. Privacy and diagnostics choices.
5. Screen lock configuration.
6. Account sign-in or skip where offline/local use is supported.
7. Restore or transfer choice, if available.
8. Essential system update check.
9. Final review and home entry.

Requirements:
- Explain optional versus required choices.
- Do not make cloud account creation mandatory for basic offline device operation.
- Provide clear back, skip, and retry paths.
- Do not silently opt users into analytics, cloud backup, or AI processing.
- Protect setup progress across reboot where feasible.
- OEM-specific setup additions MUST be clearly attributed and must not weaken platform security.

### 4.4 User and profile switching
- Support only profiles permitted by the selected Android/AOSP release and device configuration.
- Clearly identify active user/profile.
- Protect data separation between profiles.
- Require authentication for restricted profile transitions where policy requires it.
- Do not imply that profile separation replaces encryption or secure device management.

---

## 5. Core system controls

### 5.1 Volume panel
- Separate media, call, ring, notification, and alarm streams as supported by the platform.
- Show the currently adjusted stream.
- Provide mute/vibrate/silent behavior with explicit state.
- Respect Do Not Disturb rules.
- Provide accessible controls and keyboard alternatives.
- Avoid unexpected volume changes when switching connected audio devices.

### 5.2 Brightness and display
- Manual brightness control and adaptive brightness only where supported.
- Rotation lock and display timeout.
- Font/display size entry points.
- Dark theme and color-related accessibility settings.
- Screen refresh rate controls only when the hardware and platform expose safe choices.
- Avoid claiming calibration accuracy without measurement.

### 5.3 Power menu and battery
- Clearly separate restart, power off, and emergency-related actions where supported.
- Show charging and battery state from trusted system services.
- Battery saver MUST disclose meaningful restrictions.
- Background restrictions MUST not silently break essential user tasks.
- Provide low-battery and thermal warning states.
- Do not fabricate battery health estimates if the hardware does not expose reliable data.

### 5.4 Screenshot and screen recording
- Respect secure-window flags, protected media, and platform restrictions.
- Show clear capture/recording feedback and active status.
- Require appropriate consent and indicators for microphone/camera capture.
- Provide a destination and sharing choice.
- Do not capture protected content by bypassing platform safeguards.

### 5.5 Clipboard
- Show appropriate clipboard access indicators where supported.
- Limit clipboard persistence and background access according to platform policy.
- Provide clear paste behavior and preview for user-initiated actions.
- Avoid cloud synchronization by default for sensitive clipboard contents.
- Do not log clipboard data.

---

## 6. Settings application

### 6.1 Information architecture
Required categories:
- Network and connectivity.
- Connected devices.
- Display and personalization.
- Sound and vibration.
- Notifications.
- Apps and permissions.
- Privacy and security.
- Accounts and SUPY ID.
- Storage.
- Battery and power.
- Accessibility.
- System, language, date, and time.
- Updates and device information.
- Help, diagnostics, and legal information.

### 6.2 Settings search
- Search local settings labels and descriptions.
- Display the full navigation path in results.
- Search must work offline for local settings.
- Never upload queries without explicit disclosure and opt-in.
- Handle synonyms and Arabic/English aliases where practical.

### 6.3 Settings detail pages
Every setting MUST include:
- Current state.
- Plain-language explanation.
- Relevant prerequisites and side effects.
- Reversible path where possible.
- Permission or administrator restriction explanation where applicable.
- Correct behavior when the hardware feature is absent.

### 6.4 About device
Show verified device/build information:
- Device model and manufacturer identity.
- SUPY OS version and build identifier.
- Android/AOSP base version where legally and technically appropriate.
- Security patch level as actually reported by the build.
- Kernel version as actually reported.
- Update status and supported update channel.
- Regulatory and licensing notices where applicable.

Do not display invented certification, patch, or compatibility claims.

---

## 7. Privacy, permissions, and security surfaces

### 7.1 Runtime permission dialog
- Use trusted platform permission APIs and system-owned UI.
- Explain the requested capability in context.
- Offer only choices supported by the platform release and permission type.
- Respect one-time, approximate, foreground-only, or limited access modes where available.
- Provide a route to Settings after denial where appropriate.
- Never pressure users or misrepresent the consequences of denial.

### 7.2 Privacy dashboard
- Show recent access to sensitive capabilities where supported by platform telemetry.
- Identify app, permission, and time window accurately.
- Provide a direct path to permission management.
- Distinguish recorded events from current active access.
- Never invent access history when the platform cannot supply it.

### 7.3 Permission manager
- Group permissions by capability.
- Show granted, denied, restricted, and policy-managed states.
- Explain why a control is unavailable.
- Changes MUST go through platform permission services.
- Do not create a parallel permission database that contradicts system state.

### 7.4 Security center
Potential modules, subject to verifiable implementation:
- Screen lock status.
- Device encryption status as reported by platform.
- Verified Boot state as reported by boot chain.
- Security update status.
- App installation/source controls.
- Permission review.
- Device administrator/work profile state.

The Security Center MUST report evidence-backed states. It MUST NOT display a generic green shield or claim “100% secure”.

### 7.5 App info and app permissions
- App identity, version, storage use, notifications, permissions, battery use, and supported actions.
- Force stop, uninstall, disable, or clear data only where permitted by package/system policy.
- Warn clearly before destructive data actions.
- Distinguish system apps from user-installed apps.
- Do not expose privileged controls to untrusted callers.

### 7.6 Emergency and recovery states
- Provide clear explanations for boot verification failures, update failures, storage exhaustion, and repeated system crashes.
- Recovery actions MUST be authenticated or physically confirmed as appropriate.
- Data-wiping actions MUST be explicit, exceptional, and clearly explained.
- Do not hide the existence or consequences of a factory reset.

---

## 8. Files, sharing, and content selection

### 8.1 System file picker
- Browse permitted local and provider-backed locations.
- Support search, sorting, folders, file type filters, and recent files where appropriate.
- Display file name, type, and size when available.
- Respect scoped storage and content URI permission rules.
- Do not expose arbitrary filesystem paths to ordinary apps.
- Provide empty, loading, inaccessible, unsupported, and storage-full states.

### 8.2 Share sheet
- Show eligible destinations based on the content and installed apps.
- Identify the content being shared.
- Make the selected destination clear.
- Respect user/profile restrictions and URI grants.
- Do not upload content to SUPY CLOUD as a hidden intermediate step.
- Provide copy, nearby transfer, or system-supported targets only when actually available.

### 8.3 Print and external display
- Integrate supported Android print and display APIs where available.
- Clearly indicate when a printer or external display is unavailable.
- Do not claim support for a protocol or accessory without device validation.

---

## 9. Input methods and accessibility surfaces

### 9.1 On-screen keyboard
- Use a supported input method framework and provide a documented default keyboard choice.
- Support Arabic and English layouts, language switching, numbers, punctuation, and RTL editing.
- Respect password fields and secure input flags.
- Provide clear keyboard visibility and dismissal behavior.
- Support hardware keyboard input on tablets.
- Predictive text and cloud-assisted typing MUST be transparent and configurable; local/offline behavior should remain available where feasible.
- Never send password-field content to prediction or cloud services.

### 9.2 Accessibility settings and shortcuts
- Screen reader integration.
- Magnification.
- Font and display scaling.
- Color correction/inversion where platform-supported.
- Captions and audio accessibility.
- Switch access and interaction controls.
- Reduced motion.
- Hearing and touch feedback settings.

SUPY MUST use established platform accessibility services and semantics rather than replacing or blocking them.

### 9.3 Haptics and sound feedback
- Use haptics only where hardware supports them.
- Provide user controls for intensity or disabling where supported.
- Avoid excessive or repetitive feedback.
- Respect silent modes and accessibility preferences.
- Provide non-haptic equivalents for important feedback.

---

## 10. System dialogs and transient surfaces

### 10.1 Dialogs
- Clear title, concise explanation, and explicit actions.
- One primary action and a safe cancellation path.
- Destructive confirmation must name the consequence.
- Avoid nested dialogs.
- Support keyboard focus, screen readers, RTL, and large text.

### 10.2 Bottom sheets
- Use for contextual actions or supplementary information.
- Support drag dismissal only when a visible close/back alternative exists.
- Avoid covering essential system indicators.
- Support expanded/collapsed states where content requires them.

### 10.3 Toasts, banners, and snackbars
- Use for brief, non-critical feedback.
- Critical errors MUST remain available long enough to understand and act on.
- Do not put the only copy of an important message in a disappearing toast.
- Undo actions MUST have a clear time window and accessible announcement.

### 10.4 Progress and loading
- Use determinate progress when measurable.
- Use indeterminate progress only when duration cannot be estimated.
- Explain long-running tasks and allow cancellation where safe.
- Do not simulate progress or display fabricated percentages.

### 10.5 Error and empty states
Every major system surface must define:
- What happened in plain language.
- Whether user data is safe, if that is known.
- A safe next action.
- Retry behavior and support/diagnostic route where applicable.
- Offline and permission-denied variants.

---

## 11. Updates and system maintenance

### 11.1 OTA update screen
- Display current build, available build, package size, release notes, and verification state when known.
- Distinguish download, verification, preparation, installation, and reboot stages.
- Validate package signature and update metadata through the platform update mechanism.
- Enforce rollback protection where supported by the selected platform and hardware.
- Preserve power/storage prerequisites and recovery behavior.
- Do not report “up to date” unless the update service actually checked a configured trusted channel.

### 11.2 Update failure handling
- Identify the failed stage where reliable diagnostics exist.
- Provide safe retry or recovery path.
- Do not instruct users to disable verification or security protections.
- Preserve the last known bootable system using the supported A/B or recovery strategy, if available.
- Record sanitized diagnostic codes without secrets.

### 11.3 Storage and cleanup
- Show category totals only when backed by platform measurements.
- Explain temporary files and user data separately.
- Never delete user documents or app data automatically under a vague “clean” action.
- Require clear confirmation for destructive cleanup.
- Respect storage permissions and scoped storage.

---

## 12. SUPY services integration boundaries

### 12.1 SUPY ID
- Account sign-in is optional for basic offline device use.
- Show account state and sync status accurately.
- Protect credentials with platform-supported secure storage.
- Provide sign-out and account recovery paths.
- Never expose account tokens to apps or logs.

### 12.2 SUPY CLOUD
- Cloud features MUST be visibly identified as cloud-dependent.
- Offline fallback behavior MUST be documented.
- Sync conflicts MUST not silently overwrite user data.
- Users MUST be able to understand what categories of data are synchronized.
- Provide controls for backup, sync, and account data management.
- Do not imply end-to-end encryption unless the actual design and implementation provide it.

### 12.3 SUPY BRAIN
- Assistant entry points MUST clearly identify when processing is local or remote.
- Microphone use MUST have a visible active indicator and permission path.
- No action with meaningful device impact may execute solely from ambiguous voice interpretation.
- Sensitive actions require explicit confirmation and platform authorization.
- Assistant plugins/tools MUST use scoped permissions and auditable action boundaries.
- Offline capability MUST be reported honestly; no fake “local AI” label for remote inference.
- The assistant MUST NOT bypass Android permission, profile, or app sandbox boundaries.

### 12.4 SUPY APPS
- System app identity and update source must be verifiable.
- App store installation must preserve package signature and user consent checks.
- App updates must not silently replace a different signing identity.
- Store listings and compatibility claims must be grounded in tested device/build combinations.

---

## 13. OEM and White Label customization contract

OEM customization MUST be controlled by a versioned configuration layer, not by modifying security-critical platform behavior.

Potentially customizable:
- Product name, approved logo, brand colors, wallpaper, boot animation, and default app set.
- Optional feature flags for hardware-dependent modules.
- Region-specific defaults where legally appropriate.
- OEM support links and warranty information.

Not customizable in a way that weakens platform guarantees:
- Verified Boot and package verification.
- SELinux enforcement policy without documented security review.
- Permission consent and privacy indicators.
- Cryptographic trust roots and update verification.
- User data isolation and encryption guarantees.
- Accessibility requirements and emergency functions.

Requirements:
- Every OEM profile MUST have an identifier, version, and change history.
- Customization MUST be validated against the shared component contract.
- Branding MUST not impersonate another manufacturer or platform.
- Each OEM build MUST have its own documented signing and key-custody process.
- SUPY must not possess or casually share a manufacturer's private signing keys.
- White Label overrides MUST not silently remove SUPY security notices or licensing obligations.

---

## 14. Telemetry, diagnostics, and crash reporting

- Diagnostics MUST be minimized, documented, and configurable where applicable.
- No passwords, authentication tokens, message contents, precise location, microphone recordings, or private files in diagnostic payloads.
- Explain whether a report stays on-device or is transmitted.
- Obtain consent where required by policy or law.
- Provide local diagnostic export with sensitive fields redacted.
- Crash reporting MUST avoid capturing secure-window content or private screen data.
- Metrics MUST distinguish measured values from estimates.

---

## 15. Performance and resource budgets

No universal numerical budget is declared in this document because the reference phone/tablet models and AOSP baseline are not yet qualified.

For each reference device, establish measured budgets for:
- Cold and warm launch latency of the launcher and core system surfaces.
- Frame pacing and missed frames during scrolling, transitions, and multitasking.
- Memory footprint of the system shell and background services.
- Idle and active battery impact.
- Thermal behavior under sustained use.
- Storage footprint and update package size.
- Startup and recovery time.

Every benchmark report MUST include device model, SoC, RAM, storage, build fingerprint, OS build, test procedure, ambient conditions where relevant, and repeated-run results.

---

## 16. Test matrix and acceptance criteria

### 16.1 Functional tests
- [ ] Navigation and back behavior across nested screens and modal surfaces.
- [ ] Quick Settings reflect actual system service state.
- [ ] Notification grouping, privacy, actions, and lock-screen behavior.
- [ ] Launcher search, folders, shortcuts, and layout persistence.
- [ ] Recents and supported multi-window transitions.
- [ ] Settings changes persist and reflect actual platform state.
- [ ] Permission grant, denial, revocation, and restricted states.
- [ ] File picker and share sheet URI permission boundaries.
- [ ] OTA success, interruption, verification failure, and recovery.
- [ ] Offline operation of core system functions.

### 16.2 Device and layout tests
- [ ] Phone Compact layout, portrait and landscape.
- [ ] Tablet Medium and Expanded layouts.
- [ ] Split screen and resizable windows where supported.
- [ ] Keyboard, mouse, trackpad, stylus, and touch where available.
- [ ] Cutouts, insets, gesture navigation, and three-button navigation.
- [ ] External display only for qualified configurations.

### 16.3 Accessibility and localization tests
- [ ] Arabic RTL and English LTR.
- [ ] Mixed-direction text, URLs, numbers, and code.
- [ ] Screen reader labels and focus order.
- [ ] Large text and display scaling.
- [ ] Contrast, touch targets, and reduced motion.
- [ ] Keyboard-only navigation for supported surfaces.

### 16.4 Security tests
- [ ] App sandbox and profile isolation.
- [ ] Permission enforcement and revocation.
- [ ] Overlay and notification privacy.
- [ ] Secure-window and screen capture behavior.
- [ ] Package signature and update verification.
- [ ] Verified Boot and rollback state reporting.
- [ ] No secrets in logs, telemetry, or repository.
- [ ] OEM configuration cannot weaken protected controls.

### 16.5 Performance tests
- [ ] Startup and launch benchmarks recorded.
- [ ] Frame pacing recorded under repeatable conditions.
- [ ] Memory and background process behavior measured.
- [ ] Battery and thermal impact measured.
- [ ] Storage and update footprint measured.

### 16.6 Acceptance gate
A component may be marked **Implemented** only when code exists and builds.
It may be marked **Functionally tested** only when relevant automated/manual tests pass.
It may be marked **Device validated** only after testing on the named physical reference device.
It may be marked **OEM ready** only after customization, signing, update, legal, and support requirements are reviewed for that OEM.

---

## 17. Implementation order

### Foundation slice
1. Design tokens and typography.
2. Window/inset/adaptive layout foundation.
3. Core button, field, list, card, dialog, and sheet components.
4. Launcher shell and navigation.
5. Status bar, Quick Settings, and notification shade.
6. Settings shell and theme/language controls.

### Security and device slice
7. Lock screen and authentication integration.
8. Permission surfaces and privacy dashboard.
9. App info and package management integration.
10. Power, display, audio, and battery surfaces.
11. OTA update integration and recovery testing.

### Tablet and advanced slice
12. Recents and split-screen integration.
13. Floating windows and desktop mode where platform/hardware permit.
14. File picker, share sheet, and input method integration.
15. SUPY ID, CLOUD, BRAIN, and APPS integration under the boundaries above.
16. OEM configuration and validation tooling.

Dependencies and ordering may change after selecting the exact AOSP release, UI toolkit, phone reference model, tablet reference model, and available BSPs.

---

## 18. Explicit non-goals and limitations

This specification does not:
- Create a new Linux kernel.
- Guarantee compatibility with every Android app or device.
- Guarantee Google Mobile Services availability or certification.
- Guarantee hardware features that are absent from a device's BSP/drivers.
- Prove security, performance, battery life, or accessibility without testing.
- Authorize bypassing Android security boundaries or OEM licensing.
- Mean that SUPY CLOUD or SUPY BRAIN are already implemented.
- Replace legal review, security review, or hardware qualification.

## 19. Open decisions to resolve before implementation

1. Exact AOSP release and security patch baseline.
2. UI toolkit and system UI integration approach.
3. Exact phone and tablet reference models, SoCs, BSPs, and driver availability.
4. Arabic/Latin font families and licenses.
5. Default navigation and launcher customization policy.
6. Multi-window and desktop-mode support matrix.
7. OTA infrastructure, signing ownership, and recovery design.
8. OEM customization schema and protected configuration list.
9. Privacy/diagnostics policy and applicable legal requirements.
10. Physical test lab and repeatable performance baseline.

## 20. Change control

- Changes to protected security behavior require a documented security review.
- Changes affecting OEM compatibility require a compatibility note and migration plan.
- Changes to shared component behavior must update this document and the relevant tests.
- Breaking changes require a version increment and migration notes.
- Open questions must remain marked open until evidence or an explicit product decision resolves them.

**End of specification.**
