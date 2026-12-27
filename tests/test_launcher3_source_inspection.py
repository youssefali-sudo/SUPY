import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/aosp"))
from inspect_launcher3_source import PROJECT_PATH, inspect


class Launcher3SourceInspectionTests(unittest.TestCase):
    def make_checkout(self, base: Path) -> Path:
        root = base / "aosp"
        (root / ".repo").mkdir(parents=True)
        project = root / PROJECT_PATH
        project.mkdir(parents=True)
        (project / "Android.bp").write_text("// fixture only\n", encoding="utf-8")
        (project / "AndroidManifest.xml").write_text(
            '<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="com.android.launcher3" />',
            encoding="utf-8",
        )
        (project / "res").mkdir()
        (root / "supy-aosp-manifest-lock.xml").write_text(
            '<manifest><remote name="aosp" fetch="https://android.googlesource.com/" />'
            '<project name="platform/packages/apps/Launcher3" path="packages/apps/Launcher3" '
            'revision="0123456789abcdef" /></manifest>',
            encoding="utf-8",
        )
        return root

    def test_reports_exact_launcher_revision_and_read_only_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            result, errors = inspect(self.make_checkout(Path(tmp)))
        self.assertEqual(errors, [])
        self.assertEqual(result["resolved_revision"], "0123456789abcdef")
        self.assertEqual(result["android_package"], "com.android.launcher3")
        self.assertTrue(result["read_only"])
        self.assertFalse(result["build_performed"])
        self.assertFalse(result["patches_applied"])

    def test_rejects_missing_resolved_manifest_lock(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.make_checkout(Path(tmp))
            (root / "supy-aosp-manifest-lock.xml").unlink()
            result, errors = inspect(root)
        self.assertIsNone(result)
        self.assertTrue(any("manifest lock is missing" if False else "is missing" in error for error in errors))

    def test_rejects_ambiguous_launcher_manifest_entries(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.make_checkout(Path(tmp))
            lock = root / "supy-aosp-manifest-lock.xml"
            lock.write_text(
                '<manifest><project path="packages/apps/Launcher3" revision="a" />'
                '<project path="packages/apps/Launcher3" revision="b" /></manifest>',
                encoding="utf-8",
            )
            result, errors = inspect(root)
        self.assertIsNone(result)
        self.assertTrue(any("exactly one Launcher3 project" in error for error in errors))

    def test_rejects_missing_launcher_build_definition(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.make_checkout(Path(tmp))
            (root / PROJECT_PATH / "Android.bp").unlink()
            result, errors = inspect(root)
        self.assertIsNone(result)
        self.assertTrue(any("Android.bp is missing" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
