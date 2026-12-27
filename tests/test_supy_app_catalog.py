import json
import tempfile
import unittest
from pathlib import Path

from OS.apps.catalog import build_app_catalog


VALID = {
    "manifest_version": 1,
    "id": "org.supy.notes",
    "name": {"en": "SUPY Notes", "ar": "ملاحظات SUPY"},
    "version": "0.1.0",
    "description": "Local-first notes.",
    "entrypoint": "Main.qml",
    "permissions": ["storage.local"],
}


class AppCatalogTests(unittest.TestCase):
    def _write_app(self, root: Path, folder: str, manifest: dict, entry: bool = True):
        app = root / folder
        app.mkdir()
        (app / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
        if entry:
            (app / "Main.qml").write_text("// fixture", encoding="utf-8")
        return app

    def test_valid_apps_are_discovered_without_claiming_installation(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self._write_app(root, "notes", VALID)
            result = build_app_catalog(root)
            self.assertEqual(result["summary"]["total"], 1)
            self.assertEqual(result["summary"]["valid"], 1)
            self.assertEqual(result["entries"][0]["status"], "source_available")
            self.assertFalse(result["entries"][0]["launchable"])
            self.assertFalse(result["capabilities"]["install"])

    def test_invalid_manifest_is_reported_as_blocked(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self._write_app(root, "broken", {**VALID, "entrypoint": "../escape.qml"}, entry=False)
            result = build_app_catalog(root)
            self.assertEqual(result["summary"]["blocked"], 1)
            self.assertFalse(result["entries"][0]["manifest_valid"])

    def test_duplicate_app_ids_block_all_conflicts(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self._write_app(root, "notes-a", VALID)
            self._write_app(root, "notes-b", VALID)
            result = build_app_catalog(root)
            self.assertEqual(result["summary"]["blocked"], 2)
            self.assertTrue(all(x["reason"] == "duplicate_application_id" for x in result["entries"]))

    def test_application_directory_symlink_is_blocked(self):\n        with tempfile.TemporaryDirectory() as temp:\n            root = Path(temp)\n            outside = root / "outside"\n            outside.mkdir()\n            self._write_app(outside, "real-app", VALID)\n            (root / "linked-app").symlink_to(outside / "real-app", target_is_directory=True)\n            result = build_app_catalog(root)\n            linked = next(x for x in result["entries"] if x["source_directory"] == "linked-app")\n            self.assertEqual(linked["status"], "blocked")\n            self.assertEqual(linked["reason"], "application_directory_symlink")\n\n    def test_inventory_is_sorted_and_empty_directories_are_ignored(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "empty").mkdir()
            self._write_app(root, "z-notes", VALID)
            self._write_app(root, "a-notes", {**VALID, "id": "org.supy.archive"})
            result = build_app_catalog(root)
            self.assertEqual([x["source_directory"] for x in result["entries"]], ["a-notes", "z-notes"])


if __name__ == "__main__":
    unittest.main()
