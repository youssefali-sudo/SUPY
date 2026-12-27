# SUPY OEM configuration

This directory contains declarative OEM product configuration. It does not contain executable OEM plugins or permission to change protected security behavior.

## Files

- `oem-config.schema.json` — JSON Schema 2020-12 contract for OEM product configurations.
- `examples/` — non-production example configurations.
- `../../scripts/validate_oem_configs.py` — local validation command.
- `../../tests/test_oem_config_schema.py` — schema boundary tests.

## Validate

Install development dependencies and run:

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_oem_configs.py
python -m unittest discover -s tests -p "test_oem_config_schema.py" -v
```

The validator checks schema validity and all example JSON files. CI runs the same checks for relevant changes.

## Security boundary

OEM configuration is data, not code. It must never be interpreted as shell commands, scripts, arbitrary system properties, privileged permission grants, SELinux policy, boot-chain settings, signing-key material, or OTA trust configuration.

Production configurations require review, signing, provenance, and association with an exact SUPY product target. The example configuration is illustrative and is not a device-ready release profile.
