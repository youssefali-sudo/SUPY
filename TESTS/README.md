# SUPY automated tests

Run checks from the repository root:

```bash
python -m unittest discover -s tests -v
python TOOLS/supyctl.py validate-apps
python scripts/settings/validate_settings_catalog.py
python scripts/validate_oem_configs.py
```

GitHub Actions runs focused suites for platform contracts, product components,
OEM configuration, and security checks. A passing workflow proves only the
checks it runs; it does not prove SUPY boots on hardware or that permissions are
enforced at runtime. New components should include negative tests for malformed
input, traversal, duplicate IDs, missing files, and unauthorized operations.
