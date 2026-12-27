import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/aosp"))
from inspect_systemui_source import PROJECT_PATH, SYSTEMUI_PATH, inspect


class SystemUiSourceInspectionTests(unittest.TestCase):
    def make_checkout(self, base: Path) -> Path:
        root = base / "aosp"
        (root / ".repo").mkdir(parents=True)
        systemui = root / PROJECT_PATH / SYSTEMUI_PATH
        systemui.mkdir(parents=True)
        (systemui / "Android.bp").write_text("// fixture only\n", encoding="utf-8")
        (systemui / "AndroidManifest.xml").write_text(
            '<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="com.android.systemui" />',
            encoding="utf-8",
        )
        (systemui / "src").mkdir()
        for area, filename in (
            ("statusbar", "StatusBarService.java"),
            ("notifications", "NotificationEntry.java"),
            ("quicksettings", "QuickSettingsPanel.kt"),
            ("keyguard", "KeyguardManager.java"),
            ("privacy", "PrivacyIndicatorController.kt"),
        ):
            folder = systemui / "src" / area
            folder.mkdir(parents=True)
            (folder / filename).write_text("// fixture only\\n", encoding="utf-8")
        (root / "supy-aosp-manifest-lock.xml").write_text(
            '<manifest><project name="platform/frameworks/base" path="frameworks/base" '
            'revision="abcdef0123456789" /></manifest>',
            encoding="utf-8",
        )
        return root

    def test_reports_frameworks_base_revision_and_systemui_module(self):
        with tempfile.TemporaryDirectory() as tmp:
            result, errors = inspect(self.make_checkout(Path(tmp)))
        self.assertEqual(errors, [])
        self.assertEqual(result["resolved_revision"], "abcdef0123456789")
        self.assertEqual(result["android_package"], "com.android.systemui")
        self.assertEqual(result["systemui_module_path"], "frameworks/base/packages/SystemUI")
        self.assertTrue(result["read_only"])
        self.assertFalse(result["build_performed"])
        self.assertFalse(result["patches_applied"])

    def test_discovers_platform_areas_without_assuming_source_layout(self):
        with tempfile.TemporaryDirectory() as tmp:
            result, errors = inspect(self.make_checkout(Path(tmp)))
        self.assertEqual(errors, [])
        areas = result["discovered_platform_areas"]
        for area in ("status_bar", "notifications", "quick_settings", "keyguard", "privacy"):
            self.assertEqual(areas[area]["matching_file_count"], 1)
            self.assertEqual(len(areas[area]["examples"]), 1)
        self.assertTrue(result["read_only"])

    def test_rejects_missing_manifest_lock(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.make_checkout(Path(tmp))
            (root / "supy-aosp-manifest-lock.xml").unlink()
            result, errors = inspect(root)
        self.assertIsNone(result)
        self.assertTrue(any("manifest" in error and "missing" in error for error in errors))

    def test_rejects_duplicate_frameworks_base_manifest_entries(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.make_checkout(Path(tmp))
            (root / "supy-aosp-manifest-lock.xml").write_text(
                '<manifest><project path="frameworks/base" revision="a" />'
                '<project path="frameworks/base" revision="b" /></manifest>',
                encoding="utf-8",
            )
            result, errors = inspect(root)
        self.assertIsNone(result)
        self.assertTrue(any("exactly one frameworks/base" in error for error in errors))

    def test_rejects_missing_systemui_build_definition(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.make_checkout(Path(tmp))
            (root / PROJECT_PATH / SYSTEMUI_PATH / "Android.bp").unlink()
            result, errors = inspect(root)
        self.assertIsNone(result)
        self.assertTrue(any("SystemUI Android.bp is missing" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
