import json
import unittest
from pathlib import Path

from scripts.aosp.validate_systemui_contract import validate

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = ROOT / "config/platform/systemui-integration-contract.v1.json"


class SystemUiContractTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(CONTRACT.read_text(encoding="utf-8"))

    def test_repository_contract_is_valid(self):
        self.assertEqual(validate(self.data), [])

    def test_rejects_replacing_all_app_icons_with_supy_brand(self):
        self.data["launcher_icon_policy"]["replace_all_app_icons_with_supy_brand"] = True
        self.assertTrue(any("replace_all_app_icons" in error for error in validate(self.data)))

    def test_rejects_hidden_privacy_indicators(self):
        self.data["security_invariants"]["preserve_privacy_indicators"] = False
        self.assertTrue(any("preserve_privacy_indicators" in error for error in validate(self.data)))

    def test_rejects_untrusted_quick_settings(self):
        next(item for item in self.data["surfaces"] if item["id"] == "quick_settings")["trusted"] = False
        self.assertTrue(any("quick_settings" in error for error in validate(self.data)))

    def test_rejects_missing_systemui_surface(self):
        self.data["surfaces"] = [item for item in self.data["surfaces"] if item["id"] != "notification_shade"]
        self.assertTrue(any("notification_shade" in error for error in validate(self.data)))

    def test_rejects_incomplete_implementation_evidence(self):
        self.data["evidence_required_before_claiming_implementation"] = []
        self.assertTrue(any("evidence list" in error for error in validate(self.data)))


if __name__ == "__main__":
    unittest.main()
