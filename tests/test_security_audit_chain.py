import json
import tempfile
import unittest
from pathlib import Path
from SECURITY.audit.hash_chain import append_event, verify_log

class AuditChainTests(unittest.TestCase):
    def test_append_and_verify(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "audit.jsonl"
            append_event(p, {"type": "app.permission.prompt", "app": "supy.notes"})
            append_event(p, {"type": "preference.changed", "key": "theme"})
            result = verify_log(p)
            self.assertTrue(result["valid"])
            self.assertEqual(result["events"], 2)
    def test_detects_tampering(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "audit.jsonl"
            append_event(p, {"type": "login", "result": "success"})
            row = json.loads(p.read_text())
            row["event"]["result"] = "failure"
            p.write_text(json.dumps(row) + "\\n")
            self.assertFalse(verify_log(p)["valid"])
    def test_refuses_invalid_chain(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "audit.jsonl"
            p.write_text("{broken\\n")
            with self.assertRaises(ValueError):
                append_event(p, {"type": "new"})
    def test_rejects_reserved_fields(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                append_event(Path(d) / "audit.jsonl", {"hash": "fake"})

if __name__ == "__main__":
    unittest.main()
