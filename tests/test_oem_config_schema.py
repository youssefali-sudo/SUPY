"""Tests for SUPY OEM configuration validation."""

import copy
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "config/oem/oem-config.schema.json").read_text(encoding="utf-8"))
EXAMPLE = json.loads(
    (ROOT / "config/oem/examples/supy-original-phone.example.json").read_text(encoding="utf-8")
)
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


class OemConfigSchemaTests(unittest.TestCase):
    def test_reference_example_is_valid(self):
        self.assertEqual(list(VALIDATOR.iter_errors(EXAMPLE)), [])

    def test_unknown_security_configuration_is_rejected(self):
        config = copy.deepcopy(EXAMPLE)
        config["security"] = {"disableVerifiedBoot": True}
        self.assertTrue(list(VALIDATOR.iter_errors(config)))

    def test_unknown_root_property_is_rejected(self):
        config = copy.deepcopy(EXAMPLE)
        config["arbitraryScript"] = "run-this"
        self.assertTrue(list(VALIDATOR.iter_errors(config)))

    def test_invalid_product_identifier_is_rejected(self):
        config = copy.deepcopy(EXAMPLE)
        config["product"]["productId"] = "Bad Product Name"
        self.assertTrue(list(VALIDATOR.iter_errors(config)))

    def test_invalid_color_is_rejected(self):
        config = copy.deepcopy(EXAMPLE)
        config["branding"]["theme"]["accentLight"] = "blue"
        self.assertTrue(list(VALIDATOR.iter_errors(config)))

    def test_empty_form_factor_list_is_rejected(self):
        config = copy.deepcopy(EXAMPLE)
        config["product"]["formFactors"] = []
        self.assertTrue(list(VALIDATOR.iter_errors(config)))


if __name__ == "__main__":
    unittest.main()
