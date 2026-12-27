# SUPY device tree and product configuration

This directory contains SUPY-owned Android product configuration fragments.

## Current contents

- `common/supy_system_properties.mk`: reviewed `ro.supy.*` system properties.
- `products/supy_product_common.mk`: shared SUPY Original brand/manufacturer/model identity.

## Deliberate limits

The shared fragment is not a complete AOSP product definition. It must only be
inherited by a target-specific product makefile after the exact upstream
product, lunch target, device tree, and source branch are verified.

This directory does not currently define:

- `PRODUCT_NAME`, `PRODUCT_DEVICE`, or a lunch target;
- `BoardConfig.mk`, kernel configuration, boot image, or device tree;
- vendor makefiles, proprietary blobs, HALs, or firmware;
- resource overlays or replacements of Android platform components.

Do not add guessed device values or copy proprietary vendor files into this
repository. A generic Cuttlefish baseline build and a physical device product
are separate engineering targets.

## Validation

From the repository root:

```sh
python scripts/aosp/validate_supy_properties.py
python scripts/aosp/validate_supy_product_fragment.py
python -m unittest discover -s tests -p 'test_supy_product_fragment.py' -v
```

Passing these checks validates the source fragments only. It does not mean
they have been consumed by AOSP or built into a system image.
