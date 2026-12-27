import unittest

from OS.apps.permissions import evaluate_permission


class AppPermissionPolicyTests(unittest.TestCase):
    def setUp(self):
        self.manifest = {
            "id": "org.supy.phone",
            "permissions": ["telephony.call", "telephony.sms"],
        }

    def test_explicit_declared_grant_is_allowed(self):
        result = evaluate_permission(
            self.manifest, "telephony.call", {"telephony.call"}
        )
        self.assertTrue(result["allowed"])
        self.assertEqual(result["reason"], "explicit_grant")

    def test_declared_permission_without_grant_is_denied(self):
        result = evaluate_permission(self.manifest, "telephony.sms", set())
        self.assertFalse(result["allowed"])
        self.assertEqual(result["reason"], "user_grant_required")

    def test_undeclared_permission_is_denied_even_if_granted(self):
        result = evaluate_permission(self.manifest, "camera.capture", {"camera.capture"})
        self.assertFalse(result["allowed"])
        self.assertEqual(result["reason"], "not_declared")

    def test_unknown_permission_is_denied(self):
        result = evaluate_permission(self.manifest, "root.shell", {"root.shell"})
        self.assertFalse(result["allowed"])
        self.assertEqual(result["reason"], "unknown_permission")

    def test_invalid_manifest_and_grant_input_fail_closed(self):
        self.assertFalse(evaluate_permission(None, "telephony.call", set())["allowed"])
        self.assertFalse(
            evaluate_permission(self.manifest, "telephony.call", ["telephony.call"])["allowed"]
        )

    def test_grants_are_app_permission_specific_by_call_site(self):
        another_app = {"id": "org.supy.notes", "permissions": ["telephony.call"]}
        self.assertFalse(
            evaluate_permission(another_app, "telephony.call", set())["allowed"]
        )


if __name__ == "__main__":
    unittest.main()
