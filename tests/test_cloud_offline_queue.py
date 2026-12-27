import tempfile
import unittest
from pathlib import Path
from CLOUD.sync.offline_queue import OfflineQueue

class OfflineQueueTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.queue = OfflineQueue(Path(self.temp.name) / "queue.sqlite3")
    def tearDown(self):
        self.temp.cleanup()
    def test_enqueue_and_read_pending(self):
        event_id = self.queue.enqueue("note.updated", {"note_id": "n1", "text": "مرحبا"}, "evt-1")
        self.assertEqual(self.queue.pending()[0]["id"], event_id)
        self.assertEqual(self.queue.pending()[0]["payload"]["text"], "مرحبا")
    def test_enqueue_is_idempotent(self):
        self.queue.enqueue("note.updated", {"v": 1}, "evt-1")
        self.queue.enqueue("note.updated", {"v": 1}, "evt-1")
        self.assertEqual(self.queue.counts()["pending"], 1)
    def test_rejects_event_id_reuse_with_other_payload(self):
        self.queue.enqueue("note.updated", {"v": 1}, "evt-1")
        with self.assertRaises(ValueError):
            self.queue.enqueue("note.updated", {"v": 2}, "evt-1")
    def test_acknowledgement_is_one_way(self):
        self.queue.enqueue("note.updated", {"v": 1}, "evt-1")
        self.assertTrue(self.queue.acknowledge("evt-1"))
        self.assertFalse(self.queue.acknowledge("evt-1"))
        self.assertEqual(self.queue.counts(), {"pending": 0, "acknowledged": 1})
    def test_rejects_oversized_payload(self):
        with self.assertRaises(ValueError):
            self.queue.enqueue("note.updated", {"text": "x" * 300000})
if __name__ == "__main__":
    unittest.main()
