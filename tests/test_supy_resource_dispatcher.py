import tempfile
import unittest
import uuid
from pathlib import Path

from OS.apps.permission_store import PermissionStore
from OS.apps.resource_guard import AuthorizationTicket, authorize_resource_ticket
from OS.apps.permission_protocol import PROTOCOL_VERSION
from OS.apps.resource_dispatcher import ResourceDispatcher
from OS.apps.trust_registry import manifest_digest


class ResourceDispatcherTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = PermissionStore(Path(self.temp.name) / "permissions.sqlite3")
        self.manifest = {
            "id": "org.supy.notes", "manifest_version": 1, "version": "1.0.0",
            "permissions": ["storage.local"],
        }
        self.registry = {self.manifest["id"]: {
            "app_id": self.manifest["id"], "publisher_id": "supy.official",
            "key_id": "test-key", "manifest_sha256": manifest_digest(self.manifest),
            "signature": "valid",
        }}
        self.peer = {
            "authenticated_peer": True, "identity_source": "system_dbus_credentials",
            "sender_unique_name": ":1.8", "unix_uid": 1002,
        }
        self.request = {
            "protocol": PROTOCOL_VERSION, "request_id": str(uuid.uuid4()),
            "app_id": "org.supy.notes", "permission": "storage.local",
            "resource": "storage", "operation": "read",
        }
        self.resolver = lambda sender, uid: {
            "app_id": "org.supy.notes", "user_id": "user-2"
        }
        self.verifier = lambda publisher, key, payload, signature: (
            publisher == "supy.official" and key == "test-key"
            and bool(payload) and signature == "valid"
        )

    def ticket(self):
        self.store.record_consent(self.manifest, "storage.local", "user-2", "allow")
        decision, ticket = authorize_resource_ticket(
            self.store, self.manifest, self.peer, self.request, self.resolver,
            self.registry, self.verifier,
        )
        self.assertTrue(decision["allowed"])
        self.assertIsNotNone(ticket)
        return ticket

    def test_arbitrary_dictionary_cannot_authorize_dispatch(self):
        dispatcher = ResourceDispatcher()
        dispatcher.register("storage", "read", lambda ticket, payload: "data")
        with self.assertRaises(PermissionError):
            dispatcher.dispatch({"allowed": True, "resource": "storage",
                                 "operation": "read"}, {})

    def test_ticket_constructor_is_guard_gated(self):
        with self.assertRaises(PermissionError):
            AuthorizationTicket(object(), resource="storage", operation="read",
                                app_id="org.supy.notes", user_id="user-2",
                                request_id=str(uuid.uuid4()), peer_uid=1002)

    def test_denied_request_never_receives_ticket(self):
        decision, ticket = authorize_resource_ticket(
            self.store, self.manifest, self.peer, self.request, self.resolver,
            self.registry, self.verifier,
        )
        self.assertFalse(decision["allowed"])
        self.assertIsNone(ticket)

    def test_registered_handler_receives_bound_ticket(self):
        dispatcher = ResourceDispatcher()
        dispatcher.register("storage", "read",
                            lambda ticket, payload: (ticket.app_id, payload["key"]))
        result = dispatcher.dispatch(self.ticket(), {"key": "notes-index"})
        self.assertEqual(result, ("org.supy.notes", "notes-index"))

    def test_unknown_operation_is_denied(self):
        dispatcher = ResourceDispatcher()
        with self.assertRaises(PermissionError):
            dispatcher.dispatch(self.ticket(), {})

    def test_duplicate_handler_registration_is_rejected(self):
        dispatcher = ResourceDispatcher()
        handler = lambda ticket, payload: None
        dispatcher.register("storage", "read", handler)
        with self.assertRaises(ValueError):
            dispatcher.register("storage", "read", handler)


if __name__ == "__main__":
    unittest.main()
