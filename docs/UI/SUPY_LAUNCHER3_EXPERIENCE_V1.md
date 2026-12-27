# SUPY Launcher3 Experience — v1

**Status:** Product and platform integration specification  
**Target:** AOSP Launcher3, integrated as the platform HOME experience  
**Devices:** Phones and tablets  
**Language direction:** Arabic-first, with full RTL/LTR support

This document describes the intended SUPY home experience. It is not a standalone launcher application and does not claim that Launcher3 has been patched.

## 1. Product principles

1. The home screen should feel calm, fast, legible, and consistent with SUPY's blue-and-silver identity.
2. Installed applications remain first-class Android packages. SUPY must not fabricate an app list or replace every third-party app icon with the SUPY mark.
3. Android remains authoritative for users, work profiles, permissions, widgets, shortcuts, package state, and activity launching.
4. Phone and tablet layouts adapt to available window size; they are not two unrelated launchers.
5. The launcher must not imitate trusted SystemUI, keyguard, privacy, or permission surfaces.

## 2. Phone home surface

- A flexible workspace grid with spacing derived from available width, display density, and window size class.
- A configurable dock that remains visually distinct from workspace pages without hiding platform navigation or gesture insets.
- App folders with accessible names, stable item ordering, and predictable open/close behavior.
- Long-press actions for platform-supported app shortcuts and launcher actions.
- Widget placement and resize affordances backed by Android's AppWidget host lifecycle.
- Empty-space actions for adding widgets, arranging the workspace, and opening launcher settings.
- Page indicators and workspace navigation that remain understandable with RTL layouts.

## 3. Tablet home surface

- A larger workspace grid with additional columns when the window has sufficient width.
- Optional persistent dock, with layout that does not compete with taskbar or system navigation owned by Android.
- Support for landscape, portrait, split-screen, freeform or large-screen window modes where the platform supports them.
- Widget resizing based on available bounds and provider resize constraints.
- No forced phone-sized stretched layout and no hard-coded physical-pixel coordinates.
- Workspace and dock geometry must recompute after rotation, display-size changes, and window resizing.

## 4. App discovery and identity

- Query installed launchable activities through platform package APIs.
- React to install, update, uninstall, suspend, enable/disable, and profile changes.
- Preserve adaptive icon foreground/background/monochrome layers and app-provided labels.
- Preserve work-profile badging and profile-specific app identity.
- Use original platform icons when a SUPY themed asset is unavailable.
- Never use the SUPY shield as a replacement for unrelated application identities.
- Launch through Android's normal activity and user/profile enforcement paths.

## 5. Widgets, shortcuts, and folders

- Widgets are hosted through Android AppWidget APIs; provider configuration, binding approval, resize, update, and removal remain platform-controlled.
- Dynamic and pinned shortcuts are sourced through LauncherApps.
- Folder contents are scoped to the current Android user/profile and must not become a bridge between personal and managed data.
- Drag-and-drop must provide clear placement feedback, cancellation, and keyboard/screen-reader alternatives where applicable.
- Workspace persistence is per user and must survive process recreation without corrupting layout state.

## 6. Search

- Initial search scope: installed applications and platform-provided launcher shortcuts.
- Additional on-device providers require explicit review for privacy, permissions, and profile boundaries.
- Remote search is not enabled by default.
- Search results must not reveal private managed-profile content to a user context that is not authorized to see it.
- Search must support Arabic text entry, locale-aware matching, and accessible result announcements.

## 7. Visual system

- Use the approved SUPY navy, blue, silver, and white identity tokens.
- Keep the SUPY symbol reserved for SUPY-owned surfaces, not third-party app identity.
- Use Cairo for Arabic typography where the platform font integration permits; preserve correct fallback and glyph shaping.
- Use restrained elevation, consistent corner radii, clear selected/focused states, and readable contrast in light and dark themes.
- Respect system bars, cutouts, gesture navigation, display cutouts, font scaling, and display-size settings.
- Do not draw fake status indicators, privacy indicators, permission dialogs, or lock-screen credential prompts.

## 8. Accessibility and interaction

- All interactive items expose meaningful labels, roles, and state to accessibility services.
- Support keyboard and switch navigation, visible focus, and logical focus order.
- Touch targets follow Android accessibility guidance.
- Animation can be reduced or disabled according to system settings.
- Long-press, drag, and swipe interactions must have non-gesture alternatives for key actions.
- RTL changes ordering and directional transitions without mirroring app artwork or text glyphs incorrectly.

## 9. Performance requirements

- Never perform disk, package, or provider work synchronously on the main thread.
- Load off-screen icons lazily and cancel obsolete requests during fast scrolling.
- Include user/profile and package version in icon-cache identity.
- Invalidate cache entries after package and profile changes.
- Restore workspace state after process recreation and recover safely from stale widget providers.
- Measure cold start, workspace first-frame, app-drawer scroll smoothness, and memory on both phone and tablet targets before release claims.

## 10. Release acceptance matrix

| Area | Required evidence |
|---|---|
| App lifecycle | Install, update, disable, suspend, enable, uninstall |
| Icon identity | Adaptive layers, monochrome support, missing themed asset fallback |
| Profiles | Personal/work badge, profile pause, profile challenge, no cross-profile leakage |
| Widgets | Bind, configure, update, resize, remove, provider unavailable |
| Shortcuts/folders | Dynamic shortcut refresh, pinned shortcut, folder persistence |
| Layout | Phone/tablet, portrait/landscape, resize, density and font-scale changes |
| Localization | Arabic RTL and English LTR, labels, search, mixed-direction text |
| Accessibility | Screen reader, keyboard focus, switch access, reduced motion |
| Performance | Cold start, first frame, scrolling, memory, package-change bursts |

## 11. Implementation sequence after AOSP checkout

1. Pin and record the exact AOSP manifest revision.
2. Build and boot unmodified AOSP before changing Launcher3.
3. Inventory Launcher3 source, build targets, resource ownership, and platform APIs on that exact branch.
4. Implement one narrow visual change at a time, retaining Android package/profile/widget ownership.
5. Run the acceptance matrix on the supported virtual target before expanding to physical hardware.
6. Record source commits, build logs, image hashes, boot evidence, test results, and security review.

## 12. Current implementation boundary

At this stage, SUPY contains the Launcher3 engineering contract, validator, automated policy tests, and this experience specification. No AOSP source tree is synced; no Launcher3 source has been patched or compiled; no system image or device boot has been verified.
