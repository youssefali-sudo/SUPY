# SUPY Click package adapter

`OS/apps/click_adapter.py` validates a staged Ubuntu Touch Click source tree
against an explicitly supplied platform profile.

The validator checks Click manifest identity/version/framework/hooks, the
AppArmor policy version and groups, desktop launcher metadata, QML runtime
command allowlisting, and package-relative file paths. It rejects unknown
policy groups, symlinked path targets, shell control characters and framework
mismatches.

The target framework and supported AppArmor policy versions/groups must be
provided by a pinned target profile. The adapter deliberately has no guessed
defaults because policy groups and framework compatibility vary by platform
release.

## Important boundary

This is a metadata validator, not a Click builder or package manager. It does
not produce a `.click` archive, install or launch applications, generate or
load AppArmor profiles, or modify system policy. The result explicitly reports
`buildable=false`, `installable=false`, and `launchable=false`.

Ubuntu Touch Click packages require a package manifest, AppArmor policy and
desktop launcher entry. The trusted platform Click tooling and AppArmor
confinement remain responsible for package lifecycle and isolation.
