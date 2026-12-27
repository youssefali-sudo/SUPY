# SUPY AOSP Source Sync Runbook

- Status: Prepared; not executed.
- Candidate manifest branch: `android17-qpr2-release`.
- Manifest URL: `https://android.googlesource.com/platform/manifest`.
- Scope: upstream AOSP source checkout only; this does not create a SUPY image.

## Why this gate exists

SUPY platform patches must be based on the exact checked-out Android source. Resource IDs, overlayable policies, Settings extension points, build targets, and product makefiles must be inspected in that source tree. Do not invent these details from documentation or a different Android branch.

## Host requirements

Use a dedicated x86_64 Linux build host. The current SUPY preflight requires at least 64 GiB RAM and 400 GiB free disk. Network access must allow access to Android Git repositories. The official `repo` launcher must already be installed. This project script does not install packages, provision a cloud VM, or change host configuration.

Run the existing read-only check first:

```bash
bash scripts/aosp/preflight.sh
```

## Guarded source sync

The sync script defaults to a dry-run and will not download source unless `--execute` is explicitly supplied. It refuses non-Linux/non-x86_64 hosts, insufficient RAM/disk, missing `repo`, and non-empty target directories.

```bash
bash scripts/aosp/sync-source.sh
bash scripts/aosp/sync-source.sh --execute --root "$HOME/aosp" --jobs 4
```

Choose a job count appropriate for the host and network. AOSP sync is large and may take many hours. Do not run it on a school tablet, a constrained browser sandbox, or a machine without the required free disk.

## Provenance lock

After sync, the script records `supy-aosp-manifest-lock.xml` using `repo manifest -r`. Preserve that file with the build evidence. It captures the exact resolved project revisions used by the checkout; the branch name alone is not a reproducible source lock.

Review the lock and record its SHA-256:

```bash
sha256sum "$HOME/aosp/supy-aosp-manifest-lock.xml"
```

Do not replace the recorded manifest with a newer moving branch during a build. A deliberate baseline update requires a reviewed decision record and a fresh baseline build.

## After sync — do not skip the baseline

1. Confirm the manifest lock exists and archive its hash.
2. Run source-tree inventory against the checked-out Settings, SystemUI, Launcher3, build, and overlayable policy files.
3. Confirm the documented Cuttlefish target exists in this branch before using it.
4. Build unmodified upstream AOSP using the guarded baseline build script.
5. Boot the resulting image in Cuttlefish and preserve logs, image hashes, and test results.
6. Only after the upstream baseline passes, create SUPY platform patches and overlays.

## Failure and recovery

- If `repo sync` fails, preserve the logs and rerun `repo sync` from the same checkout; do not delete partial source blindly.
- If the manifest branch no longer resolves, stop and update the ADR through review rather than silently switching branches.
- If host checks fail, do not bypass them or claim the checkout is complete.
- A successful source sync is not a successful build, boot, device flash, or compatibility qualification.

## Current project truth

No AOSP source checkout has been completed by this repository workflow. No SUPY system image exists yet. The script is committed as a guarded procedure only; it has not been executed.
