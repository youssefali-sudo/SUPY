# SUPY AOSP Product Properties — v1

**Status:** Initial source fragment and static validation are committed. This is not yet included in an AOSP product build.

## Purpose

Keep the first SUPY-owned Android product identity properties in a small, reviewable make fragment at `device/supy/common/supy_system_properties.mk`.

The fragment uses only the `ro.supy.*` namespace. It is intended to be included by a SUPY-owned product makefile after the exact upstream AOSP branch and product inheritance path have been verified.

## Current properties

| Property | Initial value | Purpose |
|---|---|---|
| `ro.supy.brand` | `SUPY` | Product brand identity |
| `ro.supy.product` | `SUPY_OS` | Product family identifier |
| `ro.supy.device_family` | `phone_tablet` | Declared target family |
| `ro.supy.release_track` | `development` | Non-release development track |
| `ro.supy.ui.variant` | `original` | SUPY Original identity variant |

These values are development metadata only. They do not enable hardware support, Google Mobile Services, OTA, signing, or security controls.

## Validation

Run from the repository root:

    python3 scripts/aosp/validate_supy_properties.py
    python3 -m unittest tests.test_supy_system_properties -v

The validator rejects duplicate keys, keys outside the SUPY namespace, unreviewed keys, missing required keys, malformed assignments, and secret-like values.

## Integration gate

1. Pin the AOSP manifest branch and resolved revision.
2. Confirm the exact product makefile and inheritance mechanism in that checkout.
3. Include the fragment from a SUPY-owned product configuration.
4. Build the selected target and inspect the final property output.
5. Add a boot-time verification test for the expected properties.

No upstream AOSP checkout, SUPY product makefile, system image, or boot test is claimed by this change.


## Shared product identity fragment

A second source fragment is now available at
`device/supy/products/supy_product_common.mk`. It sets the SUPY brand,
manufacturer, and user-visible model, then inherits the property fragment.

It deliberately does not define a product name, device codename, board
configuration, kernel, vendor files, or lunch target. Those must come from a
verified target-specific AOSP integration after the upstream branch is pinned.
