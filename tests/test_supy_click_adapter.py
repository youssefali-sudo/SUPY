import json
import tempfile
import unittest
from pathlib import Path

from OS.apps.click_adapter import ClickPackageError, validate_click_source


def write_package(root: Path, *, framework="ubuntu-touch-test", groups=None):
    (root / "qml").mkdir()
    (root / "assets").mkdir()
    (root / "qml" / "Main.qml").write_text(
        """import QtQuick 2.0
Item {}
""",
        encoding="utf-8",
    )
    (root / "assets" / "icon.svg").write_text(
        "<svg xmlns='http://www.w3.org/2000/svg'/>", encoding="utf-8"
    )
    (root / "app.desktop").write_text(
        """[Desktop Entry]
Name=SUPY Demo
Exec=qmlscene qml/Main.qml
Icon=assets/icon.svg
Type=Application
Terminal=false
X-Ubuntu-Touch=true
""",
        encoding="utf-8",
    )
    (root / "apparmor.json").write_text(json.dumps({
        "policy_version": 99.0,
        "policy_groups": groups if groups is not None else ["networking"],
    }), encoding="utf-8")
    (root / "manifest.json").write_text(json.dumps({
        "name": "org.supy.demo",
        "title": "SUPY Demo",
        "version": "1.0.0",
        "description": "Fixture app",
        "framework": framework,
        "maintainer": "SUPY Test <test@example.invalid>",
        "hooks": {"demo": {"apparmor": "apparmor.json", "desktop": "app.desktop"}},
    }), encoding="utf-8")


class ClickAdapterTests(unittest.TestCase):
    def validate(self, root):
        return validate_click_source(
            root,
            expected_framework="ubuntu-touch-test",
            supported_policy_versions={"99.0"},
            supported_policy_groups={"networking", "content_exchange"},
        )

    def test_valid_click_source_is_metadata_only(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            write_package(root)
            result = self.validate(root)
            self.assertTrue(result["valid"])
            self.assertFalse(result["installable"])
            self.assertFalse(result["buildable"])
            self.assertEqual(result["hooks"]["demo"]["policy_groups"], ["networking"])

    def test_framework_mismatch_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            write_package(root, framework="different-framework")
            with self.assertRaisesRegex(ClickPackageError, "framework"):
                self.validate(root)

    def test_unknown_apparmor_group_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            write_package(root, groups=["networking", "privileged_everything"])
            with self.assertRaisesRegex(ClickPackageError, "unsupported AppArmor groups"):
                self.validate(root)

    def test_shell_exec_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            write_package(root)
            desktop = root / "app.desktop"
            desktop.write_text(
                desktop.read_text().replace("qmlscene qml/Main.qml", "qmlscene qml/Main.qml; id"),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ClickPackageError, "shell control"):
                self.validate(root)

    def test_path_escape_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            write_package(root)
            manifest_path = root / "manifest.json"
            data = json.loads(manifest_path.read_text())
            data["hooks"]["demo"]["desktop"] = "../app.desktop"
            manifest_path.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaisesRegex(ClickPackageError, "stay inside"):
                self.validate(root)

    def test_missing_icon_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            write_package(root)
            (root / "assets" / "icon.svg").unlink()
            with self.assertRaises(ClickPackageError):
                self.validate(root)

    def test_symlinked_launcher_target_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            write_package(root)
            (root / "qml" / "linked.qml").symlink_to(root / "qml" / "Main.qml")
            desktop = root / "app.desktop"
            desktop.write_text(
                desktop.read_text().replace("qml/Main.qml", "qml/linked.qml"),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ClickPackageError, "symlinks"):
                self.validate(root)

    def test_missing_qml_entrypoint_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            write_package(root)
            (root / "qml" / "Main.qml").unlink()
            with self.assertRaises(ClickPackageError):
                self.validate(root)


if __name__ == "__main__":
    unittest.main()
