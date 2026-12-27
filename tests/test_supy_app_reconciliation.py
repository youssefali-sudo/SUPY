import unittest

from OS.apps.reconciliation import ReconciliationError, reconcile_app_inventories


class InventoryReconciliationTests(unittest.TestCase):
    def test_reports_all_relationship_states(self):
        source = [
            {"app_id": "org.supy.match", "version": "1.0", "manifest_valid": True},
            {"app_id": "org.supy.drift", "version": "2.0", "manifest_valid": True},
            {"app_id": "org.supy.new", "version": "1.0", "manifest_valid": True},
            {"app_id": "org.supy.bad", "version": None, "manifest_valid": False},
        ]
        installed = [
            {"app_id": "org.supy.match", "name": "SUPY Match", "version": "1.0"},
            {"app_id": "org.supy.drift", "name": "SUPY Drift", "version": "1.5"},
            {"app_id": "org.supy.orphan", "name": "SUPY Orphan", "version": "3.0"},
        ]
        result = reconcile_app_inventories(source, installed)
        states = {item["app_id"]: item["status"] for item in result["entries"]}
        self.assertEqual(states["org.supy.match"], "source_and_installed_match")
        self.assertEqual(states["org.supy.drift"], "version_mismatch")
        self.assertEqual(states["org.supy.new"], "source_not_installed")
        self.assertEqual(states["org.supy.orphan"], "installed_without_source")
        self.assertEqual(states["org.supy.bad"], "source_blocked")
        self.assertFalse(result["capabilities"]["update"])

    def test_blocked_source_does_not_mask_installed_package(self):
        result = reconcile_app_inventories(
            [{"app_id": "org.supy.app", "version": None, "manifest_valid": False}],
            [{"name": "org.supy.app", "version": "1.0"}],
        )
        states = [item["status"] for item in result["entries"]]
        self.assertEqual(states.count("source_blocked"), 1)
        self.assertEqual(states.count("installed_without_source"), 1)


    def test_installed_identity_prefers_app_id_over_display_name(self):
        result = reconcile_app_inventories(
            [{"app_id": "org.supy.notes", "version": "1.0", "manifest_valid": True}],
            [{"app_id": "org.supy.notes", "name": "ملاحظات SUPY", "version": "1.0"}],
        )
        self.assertEqual(result["summary"]["source_and_installed_match"], 1)
        self.assertEqual(result["entries"][0]["app_id"], "org.supy.notes")

    def test_rejects_duplicate_ids_and_malformed_inputs(self):
        valid = {"app_id": "org.supy.app", "version": "1.0", "manifest_valid": True}
        with self.assertRaisesRegex(ReconciliationError, "duplicate_valid_source_id"):
            reconcile_app_inventories([valid, valid], [])
        with self.assertRaisesRegex(ReconciliationError, "duplicate_installed_id"):
            reconcile_app_inventories([], [
                {"name": "org.supy.app", "version": "1.0"},
                {"name": "org.supy.app", "version": "2.0"},
            ])
        with self.assertRaises(ReconciliationError):
            reconcile_app_inventories({}, [])


if __name__ == "__main__":
    unittest.main()
