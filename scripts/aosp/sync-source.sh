#!/usr/bin/env bash
set -Eeuo pipefail

# Explicitly guarded AOSP source sync. No packages are installed and no build is run.
# Usage: scripts/aosp/sync-source.sh --execute [--root PATH] [--jobs N]

readonly MANIFEST_URL="https://android.googlesource.com/platform/manifest"
readonly MANIFEST_BRANCH="android17-qpr2-release"
ROOT="${AOSP_ROOT:-$HOME/aosp}"
JOBS="${AOSP_SYNC_JOBS:-4}"
EXECUTE=0

while (($#)); do
  case "$1" in
    --execute) EXECUTE=1; shift ;;
    --root) [[ $# -ge 2 ]] || { echo "Missing value for --root" >&2; exit 2; }; ROOT="$2"; shift 2 ;;
    --jobs) [[ $# -ge 2 ]] || { echo "Missing value for --jobs" >&2; exit 2; }; JOBS="$2"; shift 2 ;;
    -h|--help)
      sed -n '1,6p' "$0"
      exit 0
      ;;
    *) echo "Unknown argument: $1" >&2; exit 2 ;;
  esac
done

if [[ ! "$JOBS" =~ ^[1-9][0-9]*$ ]] || (( JOBS > 32 )); then
  echo "ERROR: --jobs must be an integer from 1 to 32." >&2
  exit 2
fi

if [[ "$EXECUTE" != 1 ]]; then
  echo "SAFE MODE: no source was downloaded."
  echo "Review the prerequisites, then rerun with --execute to start the large AOSP sync."
  echo "Root: $ROOT"
  echo "Manifest: $MANIFEST_URL"
  echo "Branch: $MANIFEST_BRANCH"
  echo "Sync jobs: $JOBS"
  exit 0
fi

[[ "$(uname -s)" == "Linux" ]] || { echo "ERROR: AOSP sync host must be Linux." >&2; exit 3; }
[[ "$(uname -m)" == "x86_64" ]] || { echo "ERROR: expected x86_64 host." >&2; exit 3; }
command -v repo >/dev/null 2>&1 || { echo "ERROR: install the official repo launcher first; this script will not install it." >&2; exit 3; }
[[ -r /proc/meminfo ]] || { echo "ERROR: cannot verify host RAM." >&2; exit 3; }
MEM_KB="$(awk '/^MemTotal:/ {print $2}' /proc/meminfo)"
[[ "$MEM_KB" =~ ^[0-9]+$ ]] && (( MEM_KB >= 67108864 )) || { echo "ERROR: at least 64 GiB RAM is required by this project preflight." >&2; exit 3; }

PARENT="$(dirname "$ROOT")"
mkdir -p "$PARENT"
FREE_KB="$(df -Pk "$PARENT" | awk 'NR==2 {print $4}')"
[[ "$FREE_KB" =~ ^[0-9]+$ ]] && (( FREE_KB >= 419430400 )) || { echo "ERROR: at least 400 GiB free space is required." >&2; exit 3; }

if [[ -e "$ROOT" ]]; then
  if [[ ! -d "$ROOT" ]] || [[ -n "$(find "$ROOT" -mindepth 1 -maxdepth 1 -print -quit)" ]]; then
    echo "ERROR: target path exists and is not empty: $ROOT" >&2
    echo "Choose a new empty directory; this script will not overwrite an existing checkout." >&2
    exit 3
  fi
else
  mkdir -p "$ROOT"
fi

echo "Initializing AOSP manifest branch: $MANIFEST_BRANCH"
repo init -u "$MANIFEST_URL" -b "$MANIFEST_BRANCH"
echo "Syncing AOSP source; this can take many hours and hundreds of GiB."
repo sync -c --fail-fast -j"$JOBS"
echo "Recording the exact resolved manifest revisions."
repo manifest -r -o "$ROOT/supy-aosp-manifest-lock.xml"
echo "Source sync completed. No AOSP build or boot test has been performed."
echo "Manifest lock: $ROOT/supy-aosp-manifest-lock.xml"
