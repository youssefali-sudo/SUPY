# SUPY OEM / White Label configuration

OEM profiles are declarative JSON data validated against
`config/oem/oem-config.schema.json`.

```bash
python scripts/validate_oem_configs.py
```

The schema allows product identity, form factors, brand assets, regional
defaults, preloaded-app identifiers, and optional service flags. It rejects
executable hooks, arbitrary shell commands, privileged security policy, and
bootloader or kernel parameters. Validation proves schema conformity only; it
does not build firmware, provision cloud tenants, sign releases, or qualify hardware.
