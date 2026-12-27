import unittest
import xml.etree.ElementTree as ET


class SupyDbusPolicyTests(unittest.TestCase):
    def test_service_owner_is_restricted(self):
        root = ET.parse("packaging/dbus/org.supy.Core1.conf").getroot()
        owner = root.find("./policy[@user='supy-core']")
        self.assertIsNotNone(owner)
        self.assertEqual(owner.find("allow").get("own"), "org.supy.Core1")

    def test_default_policy_is_exact_read_only_allowlist(self):
        root = ET.parse("packaging/dbus/org.supy.Core1.conf").getroot()
        default = root.find("./policy[@context='default']")
        self.assertIsNotNone(default)
        rules = default.findall("allow")
        self.assertEqual({r.get("send_member") for r in rules}, {
            "GetVersion", "GetPeerIdentityJson", "GetSnapshotJson",
            "GetCapabilityState", "GetTelephonySnapshotJson",
        })
        for rule in rules:
            self.assertEqual(rule.get("send_destination"), "org.supy.Core1")
            self.assertEqual(rule.get("send_interface"), "org.supy.Core1")
            self.assertEqual(len(rule.attrib), 3)

    def test_no_default_service_ownership_or_unbounded_send_rule(self):
        root = ET.parse("packaging/dbus/org.supy.Core1.conf").getroot()
        default = root.find("./policy[@context='default']")
        self.assertEqual(default.findall("deny"), [])
        for rule in default.findall("allow"):
            self.assertIn("send_member", rule.attrib)
            self.assertNotIn("own", rule.attrib)


if __name__ == "__main__":
    unittest.main()
