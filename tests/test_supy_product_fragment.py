import tempfile
import unittest
from pathlib import Path

from scripts.aosp.validate_supy_product_fragment import validate

VALID = """# Shared SUPY product identity.
PRODUCT_BRAND := SUPY
PRODUCT_MANUFACTURER := SUPY
PRODUCT_MODEL := SUPY OS
$(call inherit-product, device/supy/common/supy_system_properties.mk)
"""


class SupyProductFragmentTests(unittest.TestCase):
    def validate_text(self, content):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "product.mk"
            path.write_text(content, encoding="utf-8")
            return validate(path)

    def test_valid_shared_fragment(self):
        self.assertEqual(self.validate_text(VALID), [])

    def test_rejects_unreviewed_target_name(self):
        errors = self.validate_text(VALID + "PRODUCT_NAME := supy_phone\n")
        self.assertTrue(any("target-specific setting" in item or "unreviewed assignment" in item for item in errors))

    def test_requires_properties_fragment_once(self):
        content = VALID.replace("$(call inherit-product, device/supy/common/supy_system_properties.mk)\n", "")
        self.assertTrue(any("exactly once" in item for item in self.validate_text(content)))

    def test_rejects_changed_brand(self):
        errors = self.validate_text(VALID.replace("PRODUCT_BRAND := SUPY", "PRODUCT_BRAND := Android"))
        self.assertTrue(any("PRODUCT_BRAND must be exactly" in item for item in errors))


if __name__ == "__main__":
    unittest.main()
