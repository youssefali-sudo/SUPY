import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/aosp"))
from validate_launcher3_contract import CONTRACT, validate


class Launcher3ContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contract = json.loads(CONTRACT.read_text(encoding="utf-8"))

    def test_contract_is_valid(self):
        self.assertEqual(validate(self.contract), [])

    def test_rejects_static_fake_app_catalog(self):
        data = copy.deepcopy(self.contract)
        data["app_identity"]["static_or_fabricated_app_catalog"] = True
        self.assertTrue(any("static_or_fabricated_app_catalog" in e for e in validate(data)))

    def test_rejects_replacing_all_app_icons(self):
        data = copy.deepcopy(self.contract)
        data["app_identity"]["blanket_supy_icon_replacement"] = True
        self.assertTrue(any("blanket_supy_icon_replacement" in e for e in validate(data)))

    def test_rejects_missing_managed_profile_isolation(self):
        data = copy.deepcopy(self.contract)
        data["workspace"]["prevent_cross_profile_data_leakage"] = False
        self.assertTrue(any("prevent_cross_profile_data_leakage" in e for e in validate(data)))

    def test_rejects_missing_rtl_and_accessibility_support(self):
        data = copy.deepcopy(self.contract)
        data["navigation"]["rtl_and_ltr"] = False
        data["navigation"]["screen_reader_semantics"] = False
        errors = validate(data)
        self.assertTrue(any("rtl_and_ltr" in e for e in errors))
        self.assertTrue(any("screen_reader_semantics" in e for e in errors))

    def test_rejects_unsafe_private_work_search(self):
        data = copy.deepcopy(self.contract)
        data["search"]["expose_private_work_content_without_authorization"] = True
        self.assertTrue(any("private work content" in e for e in validate(data)))

    def test_rejects_omitted_boot_evidence(self):
        data = copy.deepcopy(self.contract)
        data["evidence_required"].remove("phone_and_tablet_boot_evidence")
        self.assertTrue(any("phone_and_tablet_boot_evidence" in e for e in validate(data)))

    def test_requires_honest_not_implemented_state(self):
        data = copy.deepcopy(self.contract)
        data["explicitly_not_implemented"].remove("no_launcher3_source_patch")
        self.assertTrue(any("no_launcher3_source_patch" in e for e in validate(data)))


if __name__ == "__main__":
    unittest.main()
