# SUPY Android Branding Resources

This directory contains Android resource source files prepared for later integration.

## Included
- Adaptive launcher icon XML for API 26+.
- Scalable vector foreground drawable.
- Brand color resources.
- Product display strings.

## Integration boundary
This resource package is not yet wired into an AOSP product, Settings, Launcher, or SystemUI target. Resource names and overlay priority must be reconciled with the exact AOSP branch and selected device/product before integration.

For an Android application prototype, copy the `src/main/res` contents into that application's resources and set the application icon to `@mipmap/ic_launcher`. This does not turn an app into an operating system.

## Validation still required
- Compile resources against the selected Android SDK/AOSP branch.
- Verify adaptive icon safe-zone rendering on round and squircle masks.
- Test light/dark surfaces, RTL, and accessibility labels.
- Compare the vector with the approved master artwork.
- Add density exports only if a target component requires raster assets.
