# SUPY OS product properties.
# Include from a SUPY-owned AOSP product makefile only after the exact
# upstream product and branch have been verified.
PRODUCT_SYSTEM_PROPERTIES += \
    ro.supy.brand=SUPY \
    ro.supy.product=SUPY_OS \
    ro.supy.device_family=phone_tablet \
    ro.supy.release_track=development \
    ro.supy.ui.variant=original
