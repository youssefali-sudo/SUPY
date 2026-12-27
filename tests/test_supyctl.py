import tempfile
import unittest
from pathlib import Path

from TOOLS.supyctl import app_dirs


class SupyCtlTests(unittest.TestCase):
    def test_discovers_only_manifest_directories(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "APPS" / "one").mkdir(parents=True)
            (root / "APPS" / "two").mkdir()
            (root / "APPS" / "one" / "manifest.json").write_text("{}", encoding="utf-8")
            (root / "APPS" / "two" / "README.md").write_text("docs", encoding="utf-8")
            self.assertEqual(app_dirs(root), [root / "APPS" / "one"])


if __name__ == "__main__":
    unittest.main()
