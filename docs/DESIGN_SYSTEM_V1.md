# SUPY Design System v1.0

**Status:** Proposed foundation  
**Scope:** SUPY OS for phones and tablets  
**Decision basis:** Balanced Excellence — visual quality, performance, accessibility, privacy, and security.

This document defines the shared visual and interaction language for SUPY OS. It is a product specification, not evidence that the UI has been implemented or validated on physical hardware.

## 1. Design principles

1. **Clear before clever:** every screen should communicate its purpose and primary action quickly.
2. **Consistent, not identical:** phone and tablet share components and tokens, while layouts adapt to available space and input method.
3. **Fast by default:** prefer native, lightweight surfaces and restrained motion over expensive blur, continuous animation, or decorative effects.
4. **Accessible by design:** readable contrast, scalable text, touch-friendly controls, keyboard and assistive-technology support.
5. **Private and predictable:** permission prompts explain what is requested and why; no deceptive controls or surprise system behavior.
6. **Distinctive, not imitative:** use familiar platform conventions where useful, but do not reproduce another company's proprietary screens, icons, or trade dress.

## 2. Adaptive layout

Use window size classes rather than device names as the primary layout input.

| Class | Available width | Default behavior |
|---|---:|---|
| Compact | below 600 dp | Single primary pane; bottom navigation where appropriate |
| Medium | 600–839 dp | Navigation rail or compact sidebar; optional secondary pane |
| Expanded | 840 dp and above | Persistent navigation and multi-pane layouts when content benefits |

These are initial design thresholds. Validate them against actual AOSP window metrics, font scaling, and device configurations before release.

- Keep one shared information architecture across phone and tablet.
- Use responsive constraints and adaptive navigation; do not fork the product into separate phone and tablet apps.
- Support portrait, landscape, split-screen, and resizable windows where the device supports them.
- Avoid stretching phone layouts across tablet width. Use meaningful columns and sensible content max-widths.
- Respect display cutouts, system bars, gesture insets, and keyboard/IME insets.

## 3. Color system

Color roles are semantic. Components must reference roles rather than hard-code colors. The initial values below are candidate design tokens and require contrast verification before implementation.

### Light theme

| Token | Candidate value | Purpose |
|---|---|---|
| background | #F7F8FA | Main canvas |
| surface | #FFFFFF | Cards and panels |
| surface-variant | #EEF1F5 | Secondary surfaces |
| text-primary | #151A23 | Main text |
| text-secondary | #586273 | Supporting text |
| outline | #D7DDE6 | Borders and dividers |
| accent | #2457D6 | Primary actions and focus |
| accent-contrast | #FFFFFF | Text/icons on accent |
| success | #18794E | Positive state |
| warning | #9A5B00 | Caution state |
| error | #B42318 | Error/destructive state |

### Dark theme

| Token | Candidate value | Purpose |
|---|---|---|
| background | #10141B | Main canvas |
| surface | #171E28 | Cards and panels |
| surface-variant | #222C39 | Secondary surfaces |
| text-primary | #F3F5F8 | Main text |
| text-secondary | #B2BBC8 | Supporting text |
| outline | #354152 | Borders and dividers |
| accent | #8EABFF | Primary actions and focus |
| accent-contrast | #101B38 | Text/icons on accent |
| success | #62C394 | Positive state |
| warning | #F0B85A | Caution state |
| error | #FF8A80 | Error/destructive state |

Rules:
- Maintain at least WCAG 2.2 AA contrast for normal text wherever applicable; verify actual rendered color pairs, not just token names.
- Never communicate status through color alone. Pair it with text, shape, or iconography.
- Provide a system-controlled theme option: Light, Dark, and Follow system.
- Re-evaluate overlays, disabled states, focus rings, and elevation in both themes.
- Do not use accent color for large areas of body text.

## 4. Typography

- Primary UI typeface: a legible Arabic-capable sans-serif with a matching Latin family. The implementation must verify glyph coverage, shaping, ligatures, and fallback behavior on the selected AOSP build.
- Arabic UI defaults to RTL; Latin identifiers, URLs, code, and numeric strings must use correct bidirectional isolation.
- Do not bake text into images. All UI text must remain selectable, scalable, and localizable.
- Support user font scaling without clipping or overlapping controls.

Initial type scale:

| Style | Size | Weight | Typical use |
|---|---:|---:|---|
| Display | 32 sp | 700 | Rare hero/title surface |
| Headline | 24 sp | 700 | Screen title |
| Title | 20 sp | 600 | Section heading |
| Body | 16 sp | 400 | Main content |
| Body small | 14 sp | 400 | Supporting content |
| Label | 12 sp | 600 | Compact metadata |

Line height should be tuned per script and component. Never force Arabic text into Latin line-height assumptions.

## 5. Spacing, shape, and elevation

Use a 4 dp base spacing grid.

| Token | Value |
|---|---:|
| space-1 | 4 dp |
| space-2 | 8 dp |
| space-3 | 12 dp |
| space-4 | 16 dp |
| space-5 | 20 dp |
| space-6 | 24 dp |
| space-8 | 32 dp |
| space-10 | 40 dp |
| space-12 | 48 dp |

Shape tokens:
- small: 8 dp — compact controls and chips
- medium: 12 dp — fields and standard cards
- large: 16 dp — prominent cards and sheets
- extra-large: 24 dp — dialogs and large containers
- pill: fully rounded only for controls whose semantics benefit from it

Elevation:
- Prefer tonal surface differences and subtle borders.
- Use shadows sparingly and avoid large blurred shadows on scrolling surfaces.
- Elevation must not be the only way to communicate hierarchy.

## 6. Iconography and illustration

- Use a consistent, optically balanced icon family with clear 20, 24, and 28 dp sizes.
- Prefer simple filled/outlined variants with consistent stroke weight.
- Mirror directional icons in RTL when their meaning is directional; do not mirror brand marks, media controls, or universal symbols.
- Every icon-only action requires an accessible label and a sufficiently large hit target.
- Illustrations should be purposeful, lightweight, and visually consistent. Avoid decorative assets that slow first render.

## 7. Motion and feedback

Motion should explain state changes, hierarchy, and spatial relationships.

Initial guidance:
- Small state transitions: 120–180 ms.
- Standard surface transitions: 180–260 ms.
- Larger navigation transitions: 220–320 ms.
- Use platform motion and spring behavior where available; measure on reference hardware.
- Avoid continuous background animation and unnecessary parallax.
- Respect system reduced-motion settings. Provide a reduced-motion path for non-essential transitions.
- Every action needs timely feedback: pressed, focused, loading, success, error, and disabled states as appropriate.

These timings are starting targets, not hard guarantees. Performance and accessibility testing take precedence.

## 8. Core component contracts

Each component must define all relevant states and accessibility semantics before implementation.

### Buttons
- Primary, secondary, tonal, text, and destructive variants.
- States: enabled, pressed, focused, loading, disabled.
- One visually dominant primary action per surface where possible.
- Destructive actions require clear wording and proportionate confirmation.

### Text fields
- Persistent label; hint text must not replace the label.
- States: idle, focused, filled, error, disabled, read-only.
- Provide clear error text and programmatic association between field and error.
- Support password visibility controls with accessible labels.

### Navigation
- Compact: bottom navigation for a small set of top-level destinations; use a navigation drawer for larger hierarchies.
- Medium: navigation rail or compact drawer.
- Expanded: persistent sidebar/navigation rail with optional secondary navigation.
- Preserve destination state when switching layout classes where practical.

### Cards and lists
- Cards group related information; do not wrap every row in a card.
- Lists use clear alignment, predictable row heights, and separators only where helpful.
- Provide loading, empty, error, and populated states.

### Dialogs and sheets
- Use dialogs for decisions that require focused attention.
- Use bottom sheets for contextual actions and supplementary content.
- Ensure content remains usable with the on-screen keyboard and large text.
- Never trap users in a surface without a clear exit path.

### Notifications and quick settings
- Separate notification content from system controls.
- Make priority, source, and available actions understandable.
- Quick settings must remain usable with one-handed reach on compact devices and with pointer/keyboard input on larger devices.

## 9. Phone and tablet behavior

### Phone
- Prioritize one-handed reach for frequent actions.
- Keep primary content in a single column unless a split layout clearly improves the task.
- Respect gesture navigation and system insets.
- Avoid placing essential actions only at the extreme top edge.

### Tablet
- Use two-pane or three-pane layouts when they improve navigation or comparison.
- Add a navigation rail/sidebar at suitable widths.
- Keep reading and form content at a comfortable line length.
- Support keyboard, mouse, trackpad, stylus, and touch where hardware and OS support them.
- Treat desktop/windowed mode as an adaptive extension, not a separate visual system.

## 10. Accessibility and localization

- Target WCAG 2.2 AA contrast for applicable content and controls.
- Touch targets should generally be at least 48 x 48 dp.
- Support screen readers, logical focus order, keyboard navigation, switch access, and semantic roles.
- Do not rely on gesture-only access for essential actions; provide visible alternatives.
- Support Arabic RTL and English LTR, including mixed-direction strings, dates, numbers, and punctuation.
- Prepare all user-facing strings for localization; avoid concatenating translated fragments.
- Test at large font scales, high contrast settings, and reduced motion.

## 11. Performance requirements

- Prefer native AOSP UI primitives and platform APIs when they satisfy the requirement.
- Avoid heavy blur, oversized raster assets, excessive recomposition/layout work, and unbounded background tasks.
- Load non-critical imagery lazily and provide stable placeholders.
- Keep animations interruptible and avoid blocking the main thread.
- Measure startup, frame pacing, memory, battery impact, and thermal behavior on each reference device before setting release budgets.
- Do not claim performance targets are met until measurements and test conditions are recorded.

## 12. Design QA checklist

Before accepting a screen:
- [ ] Light and dark themes are complete.
- [ ] Arabic RTL and English LTR layouts are correct.
- [ ] Compact, medium, and expanded widths are reviewed.
- [ ] Portrait, landscape, split-screen, and keyboard states are checked where supported.
- [ ] Text scaling and accessibility semantics are verified.
- [ ] Loading, empty, error, disabled, and success states exist.
- [ ] Contrast and touch-target checks pass.
- [ ] Motion respects reduced-motion settings.
- [ ] Performance is measured on a documented device/build.
- [ ] No copied proprietary assets or undocumented external dependencies are present.

## 13. Implementation sequence

1. Convert the semantic tokens into a versioned token source (for example, XML/resources or a generated token format appropriate to the selected AOSP UI stack).
2. Implement typography, color, spacing, shape, and icon foundations.
3. Build and test buttons, fields, cards, navigation, dialogs, and sheets.
4. Implement one representative phone screen and its adaptive tablet layout.
5. Validate RTL, accessibility, performance, and theme parity.
6. Only then expand the system surfaces and broader app catalog.

## 14. Open decisions

The following remain intentionally unresolved until evidence is available:
- Exact AOSP release and UI toolkit/version.
- Exact Arabic and Latin font families and licensing.
- Exact phone and tablet reference models and their display metrics.
- Final color values after contrast and device-display validation.
- Motion curves and performance budgets measured on reference hardware.
- OEM branding override boundaries and which tokens may be customized.

## 15. Acceptance status

This specification establishes the initial design language only. It does not mean that components, screens, animations, accessibility, or device compatibility have been implemented or tested. Those claims require source code, builds, test results, and physical-device validation.
