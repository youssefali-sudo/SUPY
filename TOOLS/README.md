# SUPY developer tools

`supyctl.py` is a repository-local, read-only inspection utility.

```bash
python TOOLS/supyctl.py apps
python TOOLS/supyctl.py validate-apps
```

It discovers `APPS/*/manifest.json` and validates each manifest with the shared
`OS.apps.registry` rules. It never installs, launches, removes, updates, or grants
permissions to applications. It is a developer utility, not a privileged shell.
