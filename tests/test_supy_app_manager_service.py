import tempfile
import unittest
from pathlib import Path

from OS.apps.manager_service import (
    AppManagerServiceError,
    build_manager_snapshot,
)


MANIFEST = """{
  "manifest_version": 1,
  "id": "org.supy.notes",
  "name": {"en": "SUPY Notes", "ar": "ملاحظات SUPY"},
  "version": "0.1.0",
  "description": "Local notes",
  "entrypoint": "Main.qml",
  "permissions": ["storage.local"]
}"""

INSTALLED = {
    "schema_version": 1,
    "source": "click-list",
    "scope": "current-user",
    "packages": [
        {"name": "org.supy.notes", "version": "1.0.0", "title": "SUPY Notes"}
    ],
}


class AppManagerServiceTests(unittest.TestCase):
    def make_root(self, root):
        app = root / "notes"
        app.mkdir()
        (app / "manifest.json").write_text(MANIFEST, encoding="utf-8")
        (app / "Main.qml").write_text("// source", encoding="utf-8")
        return root

    def test_source_inventory_is_adapted_for_ui(self):
        with tempfile.TemporaryDirectory() as temp:
            result = build_manager_snapshot(self.make_root(Path(temp)))
        self.assertEqual(result["source_apps"][0]["app_id"], "org.supy.notes")
        self.assertEqual(result["source_apps"][0]["title"], "ملاحظات SUPY")
        self.assertEqual(result["source_apps"][0]["declared_permissions"], ["storage.local"])
        self.assertFalse(result["source_apps"][0]["launchable"])
        self.assertFalse(result["inventory_bridge_available"])
        self.assertIsNone(result["reconciliation"])

    def test_unattested_snapshot_is_not_exposed(self):
        with tempfile.TemporaryDirectory() as temp:
            result = build_manager_snapshot(
                self.make_root(Path(temp)), installed_snapshot=INSTALLED
            )
        self.assertEqual(result["installed_apps"], [])
        self.assertFalse(result["inventory_bridge_available"])

    def test_authenticated_bridge_snapshot_is_normalized(self):
        with tempfile.TemporaryDirectory() as temp:
            result = build_manager_snapshot(
                self.make_root(Path(temp)),
                installed_snapshot=INSTALLED,
                bridge_authenticated=True,
            )
        self.assertTrue(result["inventory_bridge_available"])
        self.assertEqual(result["installed_apps"][0]["app_id"], "org.supy.notes")
        self.assertEqual(result["installed_apps"][0]["display_name"], "SUPY Notes")
        self.assertFalse(result["capabilities"]["launch"])
        self.assertEqual(result["reconciliation"]["summary"]["version_mismatch"], 1)
        self.assertEqual(result["reconciliation"]["entries"][0]["status"], "version_mismatch")

    def test_invalid_authenticated_snapshot_fails_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(AppManagerServiceError):
                build_manager_snapshot(
                    self.make_root(Path(temp)),
                    installed_snapshot={**INSTALLED, "source": "unknown"},
                    bridge_authenticated=True,
                )


if __name__ == "__main__":
    unittest.main()
