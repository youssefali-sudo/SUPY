import json
import tempfile
import unittest
from pathlib import Path

from OS.settings.catalog import SettingsCatalogError, find_setting, load_catalog, validate_catalog
from scripts.settings.validate_settings_catalog import validate

def sample():
    return {"schemaVersion":"1.0.0","status":"proposed","categories":[{
        "id":"display","title":"الشاشة","titleEn":"Display","icon":"sun","offline":"fully_available",
        "items":[{"id":"dark_theme","title":"المظهر الداكن","owner":"supy_settings",
        "operation":"platform_supported_preference","sensitivity":"normal",
        "capability":"system_theme","offline":"fully_available"}]}]}

class SettingsCatalogTests(unittest.TestCase):
    def test_existing_validator_accepts_valid_catalog(self):
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/"catalog.json"
            path.write_text(json.dumps(sample(),ensure_ascii=False),encoding="utf-8")
            self.assertEqual(validate(path),[])
    def test_rejects_duplicate_item(self):
        data=sample()
        data["categories"][0]["items"].append(dict(data["categories"][0]["items"][0]))
        with self.assertRaisesRegex(SettingsCatalogError,"duplicate setting id"):
            validate_catalog(data)
    def test_rejects_duplicate_category(self):
        data=sample()
        data["categories"].append(dict(data["categories"][0]))
        with self.assertRaisesRegex(SettingsCatalogError,"duplicate category id"):
            validate_catalog(data)
    def test_rejects_unknown_owner(self):
        data=sample()
        data["categories"][0]["items"][0]["owner"]="android_platform"
        with self.assertRaisesRegex(SettingsCatalogError,"unsupported owner"):
            validate_catalog(data)
    def test_rejects_unsafe_operation_pair(self):
        data=sample()
        data["categories"][0]["items"][0]["operation"]="delegate_platform_settings"
        with self.assertRaisesRegex(SettingsCatalogError,"SUPY-owned preference"):
            validate_catalog(data)
    def test_loads_repository_catalog(self):
        root=Path(__file__).resolve().parents[1]
        catalog=load_catalog(root/"config/settings/settings-catalog.v1.json")
        self.assertIsNotNone(find_setting(catalog,"screen_lock"))
    def test_unknown_setting_returns_none(self):
        self.assertIsNone(find_setting(validate_catalog(sample()),"missing"))

if __name__ == "__main__":
    unittest.main()
