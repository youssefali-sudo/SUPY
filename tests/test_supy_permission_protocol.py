import tempfile
import unittest
import uuid
from pathlib import Path
from OS.apps.permission_store import PermissionStore
from OS.apps.permission_protocol import authorize_request, PROTOCOL_VERSION

class PermissionProtocolTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = PermissionStore(Path(self.temp.name) / "permissions.sqlite3")
        self.manifest = {"id": "org.supy.phone", "permissions": ["telephony.call", "telephony.sms"]}

    def request(self, **changes):
        value = {"protocol": PROTOCOL_VERSION, "request_id": str(uuid.uuid4()),
                 "app_id": "org.supy.phone", "permission": "telephony.call",
                 "operation": "call", "resource": "telephony"}
        value.update(changes)
        return value

    def test_default_deny_and_explicit_grant(self):
        self.assertFalse(authorize_request(self.store, self.manifest, "user-1", self.request())["allowed"])
        self.store.record_consent(self.manifest, "telephony.call", "user-1", "allow")
        self.assertTrue(authorize_request(self.store, self.manifest, "user-1", self.request())["allowed"])

    def test_replayed_request_id_is_denied(self):
        request = self.request()
        authorize_request(self.store, self.manifest, "user-1", request)
        result = authorize_request(self.store, self.manifest, "user-1", request)
        self.assertFalse(result["allowed"])
        self.assertEqual(result["reason"], "replay_detected")

    def test_identity_and_operation_mismatch_fail_closed(self):
        self.assertFalse(authorize_request(self.store, self.manifest, "user-1", self.request(app_id="org.supy.other"))["allowed"])
        self.assertFalse(authorize_request(self.store, self.manifest, "user-1", self.request(operation="shell"))["allowed"])

    def test_protocol_and_permission_binding_fail_closed(self):
        self.assertFalse(authorize_request(self.store, self.manifest, "user-1", self.request(protocol="SUPY-PERM/9"))["allowed"])
        self.assertFalse(authorize_request(self.store, self.manifest, "user-1", self.request(permission="telephony.sms"))["allowed"])

    def test_missing_fields_fail_closed(self):
        request = self.request()
        del request["request_id"]
        self.assertFalse(authorize_request(self.store, self.manifest, "user-1", request)["allowed"])

if __name__ == "__main__":
    unittest.main()
