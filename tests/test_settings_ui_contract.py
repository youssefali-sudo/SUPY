import unittest
from pathlib import Path

class SettingsUiContractTests(unittest.TestCase):
    def test_settings_page_is_a_real_qml_component(self):
        source = (Path(__file__).resolve().parents[1] / "UI/settings/SettingsPage.qml").read_text(encoding="utf-8")
        for required in ("import QtQuick", "property var categories", "function visibleItems()",
                         "signal settingRequested(string settingId)", "LayoutMirroring.enabled: true",
                         "Platform Bridge غير متصل بعد"):
            self.assertIn(required, source)
    def test_settings_page_does_not_claim_platform_integration(self):
        source = (Path(__file__).resolve().parents[1] / "UI/settings/SettingsPage.qml").read_text(encoding="utf-8")
        self.assertIn("property bool platformBridgeAvailable: false", source)
        self.assertIn("الكتالوج للعرض فقط", source)

if __name__ == "__main__":
    unittest.main()
