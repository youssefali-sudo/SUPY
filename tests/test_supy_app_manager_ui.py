from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
QML = ROOT / "UI" / "apps" / "AppManagerPage.qml"


class AppManagerUiContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = QML.read_text(encoding="utf-8")

    def test_page_has_separate_source_and_installed_inputs(self):
        self.assertIn("property var sourceApps: []", self.source)
        self.assertIn("property var installedApps: []", self.source)
        self.assertIn("selectedTab === 1 ? sourceApps", self.source)
        self.assertIn("selectedTab === 2 ? installedApps", self.source)

    def test_empty_installed_state_is_explicit_and_no_fake_apps(self):
        self.assertIn("inventoryBridgeAvailable: false", self.source)
        self.assertIn("لن نعرض تطبيقات وهمية", self.source)
        self.assertIn("لا يمكن قراءة التطبيقات المثبّتة", self.source)

    def test_permissions_are_not_misrepresented_as_grants(self):
        self.assertIn("ليست منحًا فعلية", self.source)

    def test_no_install_launch_or_privileged_command_actions(self):
        for forbidden in ("pkexec", "QProcess", "click install", "onInstall", "onLaunch"):
            self.assertNotIn(forbidden, self.source)
        self.assertIn("لا تثبيت أو تشغيل أو حذف أو تحديث أو منح صلاحيات", self.source)

    def test_arabic_rtl_and_search_are_present(self):
        self.assertIn("LayoutMirroring.enabled: true", self.source)
        self.assertIn("property string searchText", self.source)
        self.assertIn("ابحث باسم التطبيق", self.source)


if __name__ == "__main__":
    unittest.main()
