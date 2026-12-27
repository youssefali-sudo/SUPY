import json
import tempfile
import unittest
from pathlib import Path

from OS.apps.registry import AppManifestError, load_manifest, validate_manifest


VALID = {
    "manifest_version": 1,
    "id": "org.supy.notes",
    "name": {"en": "SUPY Notes", "ar": "ملاحظات SUPY"},
    "version": "0.1.0",
    "description": "Local-first notes.",
    "entrypoint": "Main.qml",
    "permissions": ["storage.local"],
}


class AppRegistryTests(unittest.TestCase):
    def test_valid_manifest_is_normalized(self):
        result = validate_manifest(VALID)
        self.assertEqual(result["id"], "org.supy.notes")
        self.assertEqual(result["permissions"], ["storage.local"])

    def test_unknown_permission_is_rejected(self):
        manifest = {**VALID, "permissions": ["root.shell"]}
        with self.assertRaisesRegex(AppManifestError, "unsupported permissions"):
            validate_manifest(manifest)

    def test_explicit_telephony_permissions_are_allowed(self):\n        manifest = {**VALID, "permissions": ["telephony.call", "telephony.sms"]}\n        result = validate_manifest(manifest)\n        self.assertEqual(result["permissions"], ["telephony.call", "telephony.sms"])\n\n    def test_path_traversal_is_rejected(self):
        manifest = {**VALID, "entrypoint": "../outside.qml"}
        with self.assertRaisesRegex(AppManifestError, "must not escape"):
            validate_manifest(manifest)

    def test_duplicate_permissions_are_rejected(self):
        manifest = {**VALID, "permissions": ["storage.local", "storage.local"]}
        with self.assertRaisesRegex(AppManifestError, "duplicates"):
            validate_manifest(manifest)

    def test_load_requires_existing_entrypoint_inside_app(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "notes"
            root.mkdir()
            (root / "Main.qml").write_text("// test app", encoding="utf-8")
            manifest_path = root / "manifest.json"
            manifest_path.write_text(json.dumps(VALID), encoding="utf-8")
            loaded = load_manifest(manifest_path, root)
            self.assertEqual(loaded["id"], "org.supy.notes")
            manifest_path.write_text(json.dumps({**VALID, "entrypoint": "missing.qml"}), encoding="utf-8")
            with self.assertRaisesRegex(AppManifestError, "does not exist"):
                load_manifest(manifest_path, root)


if __name__ == "__main__":
    unittest.main()
