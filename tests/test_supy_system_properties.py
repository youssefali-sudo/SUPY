import tempfile
import unittest
from pathlib import Path
from scripts.aosp.validate_supy_properties import validate

VALID = '''PRODUCT_SYSTEM_PROPERTIES += \\
    ro.supy.brand=SUPY \\
    ro.supy.product=SUPY_OS \\
    ro.supy.device_family=phone_tablet \\
    ro.supy.release_track=development \\
    ro.supy.ui.variant=original
'''

class SupySystemPropertiesTests(unittest.TestCase):
    def validate_text(self, content):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "properties.mk"
            path.write_text(content, encoding="utf-8")
            return validate(path)

    def test_valid_fragment(self):
        self.assertEqual(self.validate_text(VALID), [])

    def test_rejects_non_supy_namespace(self):
        content = VALID.replace("ro.supy.brand=SUPY", "ro.debuggable=1")
        self.assertTrue(any("outside the SUPY namespace" in e for e in self.validate_text(content)))

    def test_rejects_duplicate_key(self):
        content = VALID.replace("ro.supy.ui.variant=original", "ro.supy.brand=SUPY ro.supy.ui.variant=original")
        self.assertTrue(any("duplicate property" in e for e in self.validate_text(content)))

    def test_rejects_unreviewed_key(self):
        content = VALID.replace("ro.supy.ui.variant=original", "ro.supy.unreviewed=value ro.supy.ui.variant=original")
        self.assertTrue(any("not in the reviewed allowlist" in e for e in self.validate_text(content)))

if __name__ == "__main__":
    unittest.main()
