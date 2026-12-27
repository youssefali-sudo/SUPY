# SUPY AOSP host tools

## Read-only preflight

Run:

`bash scripts/aosp/preflight.sh`

Optional source directory override:

`AOSP_SOURCE_DIR=/path/to/aosp bash scripts/aosp/preflight.sh`

The script checks Linux, x86_64, current documented minimum RAM and free disk, and the Repo launcher. It reports KVM availability as an informational check for Cuttlefish.

The script is intentionally read-only. It does not install software, download source, modify system settings, provision cloud resources, or incur costs.

A passing result is not an AOSP build. It only indicates that the basic host checks passed. Re-check the selected AOSP branch's official requirements before provisioning.

Official requirements: https://source.android.com/docs/setup/start/requirements
