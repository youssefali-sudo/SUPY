import json
import tempfile
import unittest
from pathlib import Path

from scripts.settings.validate_settings_catalog import validate


def valid_catalog():
    return {
        "schemaVersion": "1.0.0",
        "status": "proposed",
        "categories": [{
            "id": "security", "title": "الأمان", "titleEn": "Security",
            "icon": "lock", "offline": "show_cached_state",
            "items": [{
                "id": "screen_lock", "title": "قفل الشاشة",
                "owner": "android_platform",
                "operation": "delegate_platform_settings",
                "sensitivity": "critical", "capability": "keyguard",
                "offline": "show_local_state"
            }]
        }]
    }


class SettingsCatalogTests(unittest.TestCase):
    def validate_data(self, data):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "catalog.json"
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            return validate(path)

    def test_accepts_valid_catalog(self):
        self.assertEqual(self.validate_data(valid_catalog()), [])

    def test_rejects_duplicate_setting_id(self):
        data = valid_catalog()
        duplicate = dict(data["categories"][0]["items"][0])
        data["categories"][0]["items"].append(duplicate)
        self.assertTrue(any("duplicate setting id" in error for error in self.validate_data(data)))

    def test_rejects_critical_ui_owned_setting(self):
        data = valid_catalog()
        data["categories"][0]["items"][0]["owner"] = "supy_settings"
        self.assertTrue(any("critical setting cannot be owned" in error for error in self.validate_data(data)))

    def test_rejects_unknown_operation(self):
        data = valid_catalog()
        data["categories"][0]["items"][0]["operation"] = "fake_toggle"
        self.assertTrue(any("invalid operation" in error for error in self.validate_data(data)))


if __name__ == "__main__":
    unittest.main()
