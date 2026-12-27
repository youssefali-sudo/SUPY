# SUPY developer tools

`supyctl.py` is a repository-local, read-only inspection utility.

```bash
python TOOLS/supyctl.py app-manager
python TOOLS/supyctl.py apps
python TOOLS/supyctl.py validate-apps
python TOOLS/supyctl.py settings
python TOOLS/supyctl.py settings --category display
python TOOLS/supyctl.py validate-settings
```

The App Manager command builds a deterministic inventory from
`APPS/*/manifest.json`, validates each manifest and reports duplicate IDs or
invalid entries. It does not install, launch, remove, update, or grant
permissions to applications.

Settings commands load and validate `config/settings/settings-catalog.v1.json`.
They expose navigation metadata only; they do not change device settings.
Platform-owned entries belong to the Ubuntu Touch/Lomiri integration layer.
