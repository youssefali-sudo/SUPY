# SUPY Android Platform Branding Resources

This directory contains source Android resources intended for later AOSP product integration.

## Source files

- `src/main/res/values/colors.xml`: SUPY brand colors.
- `src/main/res/values/strings.xml`: SUPY product identity strings.
- `src/main/res/drawable/`: vector brand artwork.
- `src/main/res/mipmap-anydpi-v26/`: adaptive icon XML.

## Integration status

These files are not an Android app, not a standalone launcher, and not an installed Runtime Resource Overlay. They are not currently included in an AOSP product or compiled into a system image.

The eventual platform integration must use a product-owned overlay or the exact supported product resource mechanism after the pinned AOSP source is available. Resource names, overlayable groups, target packages, partition paths, and activation policy must be read from that exact source tree—not guessed.

See [SUPY Android Platform Resource Overlay Contract v1](../../../docs/UI/SUPY_ANDROID_PLATFORM_RESOURCE_OVERLAY_CONTRACT_V1.md).

## Validation

From the repository root:

```sh
python scripts/aosp/validate_brand_resources.py
python -m unittest discover -s tests -p 'test_brand_resources.py' -v
```

These checks verify source XML consistency with the versioned brand tokens only. They do not compile Android resources or prove AOSP integration.
