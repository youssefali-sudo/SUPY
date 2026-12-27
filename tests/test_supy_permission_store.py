import tempfile
import unittest
from pathlib import Path

from OS.apps.permission_store import PermissionStore, PermissionStoreError


class PermissionStoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "permissions.sqlite3"
        self.store = PermissionStore(self.path)
        self.manifest = {
            "id": "org.supy.phone",
            "permissions": ["telephony.call", "telephony.sms"],
        }

    def test_default_deny_then_explicit_allow(self):
        self.assertFalse(self.store.check(self.manifest, "telephony.call", "user-1")["allowed"])
        self.store.record_consent(self.manifest, "telephony.call", "user-1", "allow")
        self.assertTrue(self.store.check(self.manifest, "telephony.call", "user-1")["allowed"])

    def test_decisions_are_isolated_by_user_and_app(self):
        self.store.record_consent(self.manifest, "telephony.call", "user-1", "allow")
        self.assertFalse(self.store.check(self.manifest, "telephony.call", "user-2")["allowed"])
        other = {"id": "org.supy.other", "permissions": ["telephony.call"]}
        self.assertFalse(self.store.check(other, "telephony.call", "user-1")["allowed"])

    def test_deny_and_revoke_remove_effective_grant(self):
        self.store.record_consent(self.manifest, "telephony.call", "user-1", "allow")
        self.store.record_consent(self.manifest, "telephony.call", "user-1", "deny")
        self.assertFalse(self.store.check(self.manifest, "telephony.call", "user-1")["allowed"])
        self.store.record_consent(self.manifest, "telephony.call", "user-1", "allow")
        self.store.revoke(self.manifest, "telephony.call", "user-1")
        self.assertFalse(self.store.check(self.manifest, "telephony.call", "user-1")["allowed"])

    def test_undeclared_and_unknown_permissions_cannot_be_saved(self):
        with self.assertRaises(PermissionStoreError):
            self.store.record_consent(self.manifest, "camera.capture", "user-1", "allow")
        with self.assertRaises(PermissionStoreError):
            self.store.record_consent(self.manifest, "telephony.call", "user-1", "yes")

    def test_audit_history_records_decision_transitions(self):
        self.store.record_consent(self.manifest, "telephony.call", "user-1", "allow")
        self.store.revoke(self.manifest, "telephony.call", "user-1")
        history = self.store.audit_history("user-1", "org.supy.phone")
        self.assertEqual([row["decision"] for row in history], ["granted", "revoked"])

    def test_database_survives_reopen(self):
        self.store.record_consent(self.manifest, "telephony.sms", "user-1", "allow")
        reopened = PermissionStore(self.path)
        self.assertEqual(reopened.granted_permissions("org.supy.phone", "user-1"),
                         {"telephony.sms"})


if __name__ == "__main__":
    unittest.main()
