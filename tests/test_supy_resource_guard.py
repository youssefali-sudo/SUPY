import tempfile
import unittest
import uuid
from pathlib import Path

from OS.apps.permission_store import PermissionStore
from OS.apps.resource_guard import authorize_resource_access
from OS.apps.permission_protocol import PROTOCOL_VERSION
from OS.apps.trust_registry import manifest_digest


class ResourceGuardTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = PermissionStore(Path(self.temp.name) / "permissions.sqlite3")
        self.manifest = {
            "id": "org.supy.phone", "manifest_version": 1, "version": "1.0.0",
            "permissions": ["telephony.call"],
        }
        self.registry = {self.manifest["id"]: {
            "app_id": self.manifest["id"], "publisher_id": "supy.official",
            "key_id": "test-key", "manifest_sha256": manifest_digest(self.manifest),
            "signature": "valid",
        }}
        self.peer = {
            "authenticated_peer": True, "identity_source": "system_dbus_credentials",
            "sender_unique_name": ":1.42", "unix_uid": 1001,
        }
        self.request = {
            "protocol": PROTOCOL_VERSION, "request_id": str(uuid.uuid4()),
            "app_id": "org.supy.phone", "permission": "telephony.call",
            "resource": "telephony", "operation": "call",
        }
        self.resolver = lambda sender, uid: {
            "app_id": "org.supy.phone", "user_id": "user-1"
        }
        self.verifier = lambda publisher, key, payload, signature: (
            publisher == "supy.official" and key == "test-key"
            and bool(payload) and signature == "valid"
        )

    def authorize(self, **changes):
        return authorize_resource_access(
            self.store, self.manifest, changes.get("peer", self.peer),
            changes.get("request", self.request),
            changes.get("resolver", self.resolver),
            self.registry, self.verifier,
        )

    def test_untrusted_peer_is_denied_before_policy(self):
        peer = dict(self.peer, authenticated_peer=False)
        self.assertEqual(self.authorize(peer=peer)["reason"], "peer_identity_untrusted")

    def test_payload_cannot_override_resolved_app_identity(self):
        request = dict(self.request, app_id="org.supy.other")
        self.assertEqual(self.authorize(request=request)["reason"], "peer_app_request_mismatch")

    def test_manifest_must_match_os_resolved_app(self):
        manifest = dict(self.manifest, id="org.supy.other")
        result = authorize_resource_access(
            self.store, manifest, self.peer, self.request, self.resolver,
            self.registry, self.verifier,
        )
        self.assertEqual(result["reason"], "peer_app_manifest_mismatch")

    def test_missing_or_failing_resolver_fails_closed(self):
        self.assertEqual(self.authorize(resolver=None)["reason"], "identity_resolver_unavailable")
        broken = lambda sender, uid: (_ for _ in ()).throw(RuntimeError("unavailable"))
        self.assertEqual(self.authorize(resolver=broken)["reason"], "identity_resolution_failed")

    def test_explicit_grant_is_scoped_to_os_resolved_user_and_app(self):
        self.store.record_consent(self.manifest, "telephony.call", "user-1", "allow")
        result = self.authorize()
        self.assertTrue(result["allowed"])
        self.assertEqual(result["peer_uid"], 1001)
        self.assertEqual(result["identity_source"], "system_dbus_credentials")

    def test_uid_must_be_a_real_nonnegative_integer(self):
        peer = dict(self.peer, unix_uid=True)
        self.assertEqual(self.authorize(peer=peer)["reason"], "peer_identity_untrusted")


if __name__ == "__main__":
    unittest.main()
