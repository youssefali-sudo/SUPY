# Shared SUPY Original product identity.
#
# Include this fragment from a target-specific SUPY product makefile only
# after that target's upstream AOSP inheritance has been verified.
#
# This file intentionally does not choose PRODUCT_NAME, PRODUCT_DEVICE,
# BoardConfig, kernel, vendor files, or a lunch target.

PRODUCT_BRAND := SUPY
PRODUCT_MANUFACTURER := SUPY
PRODUCT_MODEL := SUPY OS

$(call inherit-product, device/supy/common/supy_system_properties.mk)
