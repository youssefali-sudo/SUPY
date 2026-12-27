import json
import tempfile
import unittest
from pathlib import Path

from scripts.aosp.validate_brand_resources import validate

TOKENS = {
    "palette": {
        "navyDeep": "#041126", "navy": "#071A36", "blue": "#1676D2",
        "blueBright": "#299FEA", "blueSoft": "#8EDFFF",
        "silver": "#DCEBFA", "white": "#F7FCFF",
    }
}
COLORS = """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="supy_icon_background">#041126</color>
    <color name="supy_navy">#071A36</color>
    <color name="supy_navy_deep">#041126</color>
    <color name="supy_blue">#1676D2</color>
    <color name="supy_blue_bright">#299FEA</color>
    <color name="supy_blue_soft">#8EDFFF</color>
    <color name="supy_silver">#DCEBFA</color>
    <color name="supy_white">#F7FCFF</color>
</resources>
"""
STRINGS = """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="supy_brand_name">SUPY OS</string>
    <string name="supy_brand_tagline">A calmer way to connect</string>
</resources>
"""


class SupyBrandResourceTests(unittest.TestCase):
    def run_validation(self, colors=COLORS, strings=STRINGS):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            values = root / "res" / "values"
            values.mkdir(parents=True)
            (values / "colors.xml").write_text(colors, encoding="utf-8")
            (values / "strings.xml").write_text(strings, encoding="utf-8")
            token_file = root / "tokens.json"
            token_file.write_text(json.dumps(TOKENS), encoding="utf-8")
            return validate(root / "res", token_file)

    def test_valid_resources_match_tokens(self):
        self.assertEqual(self.run_validation(), [])

    def test_rejects_color_drift(self):
        errors = self.run_validation(colors=COLORS.replace("#1676D2", "#000000"))
        self.assertTrue(any("must match palette.blue" in item for item in errors))

    def test_rejects_unreviewed_resource(self):
        changed = COLORS.replace("</resources>", '    <color name="android_status_bar">#000000</color>\n</resources>')
        self.assertTrue(any("allowlist" in item for item in self.run_validation(colors=changed)))

    def test_rejects_string_drift(self):
        changed = STRINGS.replace("SUPY OS", "Other OS")
        self.assertTrue(any("string allowlist" in item for item in self.run_validation(strings=changed)))


if __name__ == "__main__":
    unittest.main()
