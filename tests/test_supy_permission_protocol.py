import tempfile
import unittest
import uuid
from pathlib import Path

from OS.apps.permission_store import PermissionStore
from OS.apps.permission_protocol import authorize_request, PROTOCOL_VERSION
from OS.apps.trust_registry import manifest_digest


class PermissionProtocolTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = PermissionStore(Path(self.temp.name) / "permissions.sqlite3")
        self.manifest = {"id": "org.supy.phone", "manifest_version": 1,
                         "version": "1.0.0",
                         "permissions": ["telephony.call", "telephony.sms"]}
        self.entry = {
            "app_id": self.manifest["id"], "publisher_id": "supy.official",
            "key_id": "test-key", "manifest_sha256": manifest_digest(self.manifest),
            "signature": "valid-test-signature",
        }
        self.registry = {self.manifest["id"]: self.entry}

    def verifier(self, publisher, key, payload, signature):
        return (publisher == "supy.official" and key == "test-key"
                and bool(payload) and signature == "valid-test-signature")

    def authorize(self, request):
        return authorize_request(self.store, self.manifest, "user-1", request,
                                 self.registry, self.verifier)

    def request(self, **changes):
        value = {"protocol": PROTOCOL_VERSION, "request_id": str(uuid.uuid4()),
                 "app_id": "org.supy.phone", "permission": "telephony.call",
                 "operation": "call", "resource": "telephony"}
        value.update(changes)
        return value

    def test_default_deny_and_explicit_grant_for_trusted_app(self):
        self.assertFalse(self.authorize(self.request())["allowed"])
        self.store.record_consent(self.manifest, "telephony.call", "user-1", "allow")
        self.assertTrue(self.authorize(self.request())["allowed"])

    def test_untrusted_app_is_denied_before_grant_check(self):
        self.store.record_consent(self.manifest, "telephony.call", "user-1", "allow")
        result = authorize_request(self.store, self.manifest, "user-1",
                                   self.request(), None, self.verifier)
        self.assertFalse(result["allowed"])
        self.assertEqual(result["reason"], "app_not_trusted")

    def test_modified_manifest_invalidates_trust(self):
        changed = dict(self.manifest, version="9.0.0")
        result = authorize_request(self.store, changed, "user-1",
                                   self.request(), self.registry, self.verifier)
        self.assertFalse(result["allowed"])
        self.assertEqual(result["trust_reason"], "manifest_digest_mismatch")

    def test_replayed_request_id_is_denied(self):
        request = self.request()
        self.authorize(request)
        result = self.authorize(request)
        self.assertFalse(result["allowed"])
        self.assertEqual(result["reason"], "replay_detected")

    def test_identity_and_operation_mismatch_fail_closed(self):
        self.assertFalse(self.authorize(self.request(app_id="org.supy.other"))["allowed"])
        self.assertFalse(self.authorize(self.request(operation="shell"))["allowed"])

    def test_protocol_and_permission_binding_fail_closed(self):
        self.assertFalse(self.authorize(self.request(protocol="SUPY-PERM/9"))["allowed"])
        self.assertFalse(self.authorize(self.request(permission="telephony.sms"))["allowed"])

    def test_missing_fields_fail_closed(self):
        request = self.request()
        del request["request_id"]
        self.assertFalse(self.authorize(request)["allowed"])


if __name__ == "__main__":
    unittest.main()
