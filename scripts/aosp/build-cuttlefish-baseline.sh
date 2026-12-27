#!/usr/bin/env bash
# Build the documented generic AOSP Cuttlefish baseline.
# This does NOT build SUPY product customizations or physical-device firmware.
set -Eeuo pipefail

TARGET="${SUPY_AOSP_TARGET:-aosp_cf_x86_64_only_phone-aosp_current-userdebug}"
if [[ -z "${AOSP_ROOT:-}" ]]; then
  echo "ERROR: Set AOSP_ROOT to an existing, fully synced AOSP checkout." >&2
  exit 2
fi

AOSP_ROOT="$(cd "$AOSP_ROOT" && pwd)"
if [[ ! -f "$AOSP_ROOT/build/envsetup.sh" ]]; then
  echo "ERROR: $AOSP_ROOT is not an AOSP source root (build/envsetup.sh missing)." >&2
  exit 2
fi

if [[ "$TARGET" != "aosp_cf_x86_64_only_phone-aosp_current-userdebug" ]]; then
  echo "ERROR: This baseline script only permits the reviewed generic Cuttlefish target." >&2
  echo "Requested: $TARGET" >&2
  exit 2
fi

cd "$AOSP_ROOT"
echo "AOSP root: $AOSP_ROOT"
echo "Target: $TARGET"
echo "This builds upstream AOSP only; it does not create a SUPY-branded image."

# shellcheck disable=SC1091
source build/envsetup.sh
lunch "$TARGET"
m

OUT_ROOT="${OUT_DIR:-$AOSP_ROOT/out}"
PRODUCT_OUT="$OUT_ROOT/target/product/aosp_cf_x86_64_only_phone"
if [[ ! -d "$PRODUCT_OUT" ]]; then
  echo "Build command completed, but expected product output directory was not found:"
  echo "$PRODUCT_OUT"
  echo "Inspect the build output and selected branch before treating this as a completed image build."
  exit 3
fi

echo "Image artifacts and SHA-256 checksums:"
find "$PRODUCT_OUT" -maxdepth 1 -type f \( -name '*.img' -o -name '*.zip' \) -print0 \
  | sort -z \
  | while IFS= read -r -d '' artifact; do sha256sum "$artifact"; done

echo "Baseline build step completed. Boot validation in Cuttlefish is still required."
