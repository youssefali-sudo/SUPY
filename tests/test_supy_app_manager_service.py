import tempfile
import unittest
from pathlib import Path

from OS.apps.manager_service import AppManagerServiceError, build_manager_snapshot
from OS.apps.installed_inventory import (
    InstalledInventoryError,
    authenticate_installed_snapshot,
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
    "schema_version": 1, "source": "click-list", "scope": "current-user",
    "packages": [{"name": "org.supy.notes", "version": "1.0.0", "title": "SUPY Notes"}],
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

    def test_raw_snapshot_is_not_exposed(self):
        with tempfile.TemporaryDirectory() as temp:
            result = build_manager_snapshot(self.make_root(Path(temp)))
        self.assertEqual(result["installed_apps"], [])
        self.assertFalse(result["inventory_bridge_available"])

    def test_boolean_cannot_attest_snapshot(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(TypeError):
                build_manager_snapshot(self.make_root(Path(temp)), bridge_authenticated=True)

    def test_authenticated_wrapper_cannot_be_forged(self):
        with self.assertRaises(PermissionError):
            from OS.apps.installed_inventory import AuthenticatedInstalledSnapshot
            AuthenticatedInstalledSnapshot(object(), {"entries": []})

    def test_authenticated_bridge_snapshot_is_normalized(self):
        trusted = authenticate_installed_snapshot(INSTALLED, verifier=lambda snapshot: True)
        with tempfile.TemporaryDirectory() as temp:
            result = build_manager_snapshot(self.make_root(Path(temp)), authenticated_snapshot=trusted)
        self.assertTrue(result["inventory_bridge_available"])
        self.assertEqual(result["installed_apps"][0]["app_id"], "org.supy.notes")
        self.assertEqual(result["installed_apps"][0]["display_name"], "SUPY Notes")
        self.assertFalse(result["capabilities"]["launch"])
        self.assertEqual(result["reconciliation"]["summary"]["version_mismatch"], 1)
        self.assertEqual(result["reconciliation"]["entries"][0]["status"], "version_mismatch")

    def test_false_verifier_fails_closed(self):
        with self.assertRaisesRegex(InstalledInventoryError, "untrusted"):
            authenticate_installed_snapshot(INSTALLED, verifier=lambda snapshot: False)

    def test_verifier_exception_fails_closed(self):
        def broken(snapshot):
            raise RuntimeError("bridge offline")
        with self.assertRaisesRegex(InstalledInventoryError, "verification_failed"):
            authenticate_installed_snapshot(INSTALLED, verifier=broken)

    def test_invalid_authenticated_snapshot_fails_closed(self):
        with self.assertRaises(InstalledInventoryError):
            authenticate_installed_snapshot({**INSTALLED, "source": "unknown"},
                                             verifier=lambda snapshot: True)


if __name__ == "__main__":
    unittest.main()
