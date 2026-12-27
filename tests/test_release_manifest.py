import hashlib
import unittest

from OS.update.release_manifest import (
    ReleaseManifestError,
    validate_release_manifest,
)


class ReleaseManifestTests(unittest.TestCase):
    def setUp(self):
        self.artifact = b"SUPY test release image bytes"
        self.manifest = {
            "schema_version": 1,
            "release_id": "supy-test-1",
            "version": "1.2.0",
            "channel": "stable",
            "minimum_os_version": "1.0.0",
            "security_patch_date": "2026-12-01",
            "board_ids": ["supy.reference.phone"],
            "artifact": {
                "size_bytes": len(self.artifact),
                "sha256": hashlib.sha256(self.artifact).hexdigest(),
            },
        }

    def validate(self, manifest=None, artifact=None, installed="1.1.0", board="supy.reference.phone"):
        return validate_release_manifest(
            manifest or self.manifest,
            installed_version=installed,
            board_id=board,
            artifact=self.artifact if artifact is None else artifact,
        )

    def test_valid_release_metadata_and_artifact(self):
        result = self.validate()
        self.assertEqual(result["version"], "1.2.0")
        self.assertFalse(result["publisher_authenticated"])
        self.assertFalse(result["installation_permitted"])

    def test_rejects_downgrade_and_same_version(self):
        with self.assertRaisesRegex(ReleaseManifestError, "newer"):
            self.validate({**self.manifest, "version": "1.1.0"})
        with self.assertRaisesRegex(ReleaseManifestError, "newer"):
            self.validate({**self.manifest, "version": "1.0.0"}, installed="1.0.0")

    def test_rejects_incompatible_board(self):
        with self.assertRaisesRegex(ReleaseManifestError, "not compatible"):
            self.validate(board="other.device")

    def test_rejects_minimum_version_gate(self):
        with self.assertRaisesRegex(ReleaseManifestError, "minimum_os_version"):
            self.validate(installed="0.9.0")

    def test_rejects_artifact_size_or_digest_mismatch(self):
        with self.assertRaisesRegex(ReleaseManifestError, "size"):
            self.validate(artifact=b"short")
        wrong = {**self.manifest, "artifact": {
            "size_bytes": len(self.artifact), "sha256": "0" * 64
        }}
        with self.assertRaisesRegex(ReleaseManifestError, "SHA-256"):
            self.validate(wrong)

    def test_rejects_duplicate_board_and_unknown_fields(self):
        duplicate = {**self.manifest, "board_ids": [
            "supy.reference.phone", "supy.reference.phone"
        ]}
        with self.assertRaisesRegex(ReleaseManifestError, "unique"):
            self.validate(duplicate)
        with self.assertRaisesRegex(ReleaseManifestError, "unknown fields"):
            self.validate({**self.manifest, "shell_command": "unsafe"})

    def test_rejects_malformed_versions_and_dates(self):
        with self.assertRaisesRegex(ReleaseManifestError, "major.minor.patch"):
            self.validate({**self.manifest, "version": "latest"})
        with self.assertRaisesRegex(ReleaseManifestError, "ISO date"):
            self.validate({**self.manifest, "security_patch_date": "01/12/2026"})


if __name__ == "__main__":
    unittest.main()
