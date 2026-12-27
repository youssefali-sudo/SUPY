import unittest

from OS.apps.installed_inventory import (
    InstalledInventoryError,
    validate_installed_snapshot,
    authenticate_installed_snapshot,
)


VALID = {
    "schema_version": 1,
    "source": "click-list",
    "scope": "current-user",
    "packages": [
        {"name": "org.supy.notes", "version": "1.2.0", "title": "SUPY Notes"},
        {"name": "com.example.reader", "version": "2.0", "title": "Reader"},
    ],
}


class InstalledInventoryTests(unittest.TestCase):
    def test_valid_snapshot_is_normalized_and_sorted(self):
        result = validate_installed_snapshot(VALID)
        self.assertEqual(result["summary"]["total"], 2)
        self.assertEqual(result["entries"][0]["name"], "com.example.reader")
        self.assertFalse(result["capabilities"]["install"])
        self.assertFalse(result["capabilities"]["snapshot_trusted"])

    def test_rejects_wrong_source_and_scope(self):
        for patch in ({"source": "filesystem"}, {"scope": "system"}):
            with self.subTest(patch=patch), self.assertRaises(InstalledInventoryError):
                validate_installed_snapshot({**VALID, **patch})

    def test_rejects_malformed_package_identity_or_version(self):
        for package in (
            {"name": "../escape", "version": "1.0"},
            {"name": "org.supy.notes", "version": "latest"},
            {"name": "org.supy.notes", "version": "1.0", "title": " "},
        ):
            with self.subTest(package=package), self.assertRaises(InstalledInventoryError):
                validate_installed_snapshot({**VALID, "packages": [package]})

    def test_rejects_duplicate_ids(self):
        duplicate = {"name": "org.supy.notes", "version": "1.0"}
        with self.assertRaisesRegex(InstalledInventoryError, "duplicate_installed_package_id"):
            validate_installed_snapshot({**VALID, "packages": [duplicate, duplicate]})

    def test_authenticated_snapshot_is_detached_from_caller_input(self):
        original = {**VALID, "packages": [dict(VALID["packages"][0])]}
        trusted = authenticate_installed_snapshot(original, verifier=lambda snapshot: True)
        original["packages"][0]["version"] = "9.9.9"
        self.assertEqual(trusted.inventory["entries"][0]["version"], "1.2.0")

    def test_authenticated_inventory_reads_are_defensive_copies(self):
        trusted = authenticate_installed_snapshot(VALID, verifier=lambda snapshot: True)
        exposed = trusted.inventory
        exposed["entries"][0]["version"] = "9.9.9"
        exposed["entries"].clear()
        self.assertEqual(trusted.inventory["summary"]["total"], 2)
        self.assertEqual(trusted.inventory["entries"][0]["version"], "2.0")

    def test_rejects_non_json_snapshot_values(self):
        malformed = {**VALID, "extra": object()}
        with self.assertRaisesRegex(InstalledInventoryError, "canonical_json"):
            authenticate_installed_snapshot(malformed, verifier=lambda snapshot: True)

    def test_rejects_non_object_and_non_array_inputs(self):
        with self.assertRaises(InstalledInventoryError):
            validate_installed_snapshot([])
        with self.assertRaises(InstalledInventoryError):
            validate_installed_snapshot({**VALID, "packages": {}})


if __name__ == "__main__":
    unittest.main()
