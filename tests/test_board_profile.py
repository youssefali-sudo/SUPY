import copy
import json
import unittest
from pathlib import Path

from scripts.platform.validate_board_profile import validate

ROOT = Path(__file__).resolve().parents[1]


class BoardProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.template = json.loads(
            (ROOT / "config/platform/board-profile.template.json").read_text(encoding="utf-8")
        )

    def test_template_is_valid_only_when_explicitly_allowed(self):
        self.assertEqual(validate(self.template), ["template profiles require --allow-template"])
        self.assertEqual(validate(self.template, allow_template=True), [])

    def test_rejects_unknown_capability_name(self):
        profile = copy.deepcopy(self.template)
        profile["capabilities"]["magic_hardware"] = "available"
        self.assertTrue(any("unknown capabilities" in e for e in validate(profile, True)))

    def test_rejects_invalid_capability_state(self):
        profile = copy.deepcopy(self.template)
        profile["capabilities"]["wifi"] = "probably"
        self.assertTrue(any("invalid state" in e for e in validate(profile, True)))

    def test_halium_requires_version_and_vendor_declaration(self):
        profile = copy.deepcopy(self.template)
        profile["hardware_path"] = {
            "type": "halium",
            "halium_version": None,
            "vendor_components_required": None,
        }
        errors = validate(profile, True)
        self.assertTrue(any("halium_version" in e for e in errors))
        self.assertTrue(any("vendor_components_required" in e for e in errors))

    def test_qualified_profile_rejects_unknowns_and_placeholders(self):
        profile = copy.deepcopy(self.template)
        profile["profile_status"] = "qualified"
        errors = validate(profile)
        self.assertTrue(any("placeholder" in e for e in errors))
        self.assertTrue(any("unknown capability states" in e for e in errors))
        self.assertTrue(any("unresolved hardware path" in e for e in errors))
        self.assertTrue(any("require evidence" in e for e in errors))

    def test_rejects_unknown_hardware_path(self):
        profile = copy.deepcopy(self.template)
        profile["hardware_path"]["type"] = "universal"
        self.assertTrue(any("hardware_path.type" in e for e in validate(profile, True)))


if __name__ == "__main__":
    unittest.main()
