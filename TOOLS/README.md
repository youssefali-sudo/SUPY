# SUPY developer tools

`supyctl.py` is a repository-local, read-only inspection utility.

```bash
python TOOLS/supyctl.py apps
python TOOLS/supyctl.py validate-apps
python TOOLS/supyctl.py settings
python TOOLS/supyctl.py settings --category display
python TOOLS/supyctl.py validate-settings
```

It discovers `APPS/*/manifest.json` and validates each manifest with the shared
`OS.apps.registry` rules. It never installs, launches, removes, updates, or grants
permissions to applications. It is a developer utility, not a privileged shell.


## Settings catalog

The settings commands load and validate `config/settings/settings-catalog.v1.json`.
They expose proposed navigation metadata only; they do not change device settings.
Platform-owned entries are assigned to the Ubuntu Touch/Lomiri integration layer,
not Android Settings APIs.
