import unittest

from OS.apps.trust_registry import (
    evaluate_trust, manifest_digest, signature_payload,
)


class TrustRegistryTests(unittest.TestCase):
    def setUp(self):
        self.manifest = {
            "id": "org.supy.notes",
            "manifest_version": 1,
            "version": "1.0.0",
            "permissions": ["storage.local"],
        }
        digest = manifest_digest(self.manifest)
        self.entry = {
            "app_id": self.manifest["id"],
            "publisher_id": "supy.official",
            "key_id": "release-2026",
            "manifest_sha256": digest,
            "signature": "test-signature",
        }
        self.registry = {self.manifest["id"]: self.entry}

    def verifier(self, publisher, key, payload, signature):
        self.assertEqual(publisher, "supy.official")
        self.assertEqual(key, "release-2026")
        self.assertEqual(payload, signature_payload(
            self.manifest["id"], publisher, key, self.entry["manifest_sha256"]))
        return signature == "test-signature"

    def test_valid_entry_requires_verifier_success(self):
        result = evaluate_trust(self.manifest, self.registry, self.verifier)
        self.assertTrue(result["trusted"])
        self.assertEqual(result["state"], "verified")

    def test_missing_verifier_fails_closed(self):
        result = evaluate_trust(self.manifest, self.registry, None)
        self.assertFalse(result["trusted"])
        self.assertEqual(result["reason"], "trusted_verifier_unavailable")

    def test_modified_manifest_fails_digest_check(self):
        changed = dict(self.manifest, version="2.0.0")
        result = evaluate_trust(changed, self.registry, self.verifier)
        self.assertFalse(result["trusted"])
        self.assertEqual(result["reason"], "manifest_digest_mismatch")

    def test_bad_signature_fails_closed(self):
        bad = dict(self.entry, signature="bad")
        result = evaluate_trust(self.manifest, {self.manifest["id"]: bad}, self.verifier)
        self.assertFalse(result["trusted"])

    def test_missing_or_malformed_entry_fails_closed(self):
        self.assertFalse(evaluate_trust(self.manifest, {}, self.verifier)["trusted"])
        malformed = dict(self.entry)
        malformed["unexpected"] = True
        self.assertFalse(evaluate_trust(
            self.manifest, {self.manifest["id"]: malformed}, self.verifier)["trusted"])

    def test_verifier_exception_fails_closed(self):
        def broken(*_args):
            raise RuntimeError("key service unavailable")
        self.assertFalse(evaluate_trust(self.manifest, self.registry, broken)["trusted"])


if __name__ == "__main__":
    unittest.main()
