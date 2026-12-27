import json
import unittest
from pathlib import Path

from OS.apps.registry import load_manifest


class SupyPhoneContractTests(unittest.TestCase):
    def test_phone_manifest_declares_only_explicit_telephony_permissions(self):
        root = Path(__file__).resolve().parents[1] / "APPS/supy-phone"
        manifest = load_manifest(root / "manifest.json", root)
        self.assertEqual(manifest["id"], "org.supy.phone")
        self.assertEqual(manifest["permissions"], ["telephony.call", "telephony.sms"])

    def test_phone_ui_uses_platform_handlers_and_requires_user_handoff(self):
        root = Path(__file__).resolve().parents[1] / "APPS/supy-phone"
        source = (root / "Main.qml").read_text(encoding="utf-8")
        self.assertIn('Qt.openUrlExternally("tel:" + number)', source)
        self.assertIn('Qt.openUrlExternally(uri)', source)
        self.assertIn("راجع المستلم واضغط إرسال داخله", source)
        self.assertNotIn("org.ofono.MessageManager", source)
        self.assertNotIn("org.ofono.VoiceCallManager", source)

    def test_phone_ui_validates_number_before_handoff(self):
        root = Path(__file__).resolve().parents[1] / "APPS/supy-phone"
        source = (root / "Main.qml").read_text(encoding="utf-8")
        self.assertIn('/^\\+?[0-9]+$/', source)
        self.assertIn("function normalizedNumber()", source)


if __name__ == "__main__":
    unittest.main()
