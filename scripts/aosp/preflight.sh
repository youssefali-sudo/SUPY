#!/usr/bin/env bash
set -u

# Read-only environment check. This script does not install packages,
# download AOSP source, provision cloud resources, or modify the host.

SOURCE_DIR="${AOSP_SOURCE_DIR:-"$HOME/aosp"}"
CHECK_DIR="$(dirname "$SOURCE_DIR")"
if [[ ! -d "$CHECK_DIR" ]]; then
  CHECK_DIR="$HOME"
fi

failures=0

pass() { printf '[PASS] %s\n' "$1"; }
fail() { printf '[FAIL] %s\n' "$1"; failures=$((failures + 1)); }
info() { printf '[INFO] %s\n' "$1"; }

printf 'SUPY AOSP host preflight (read-only)\n'
printf 'Planned source directory: %s\n\n' "$SOURCE_DIR"

if [[ "$(uname -s)" == "Linux" ]]; then
  pass "Operating system is Linux"
else
  fail "AOSP build host must run Linux"
fi

ARCH="$(uname -m)"
if [[ "$ARCH" == "x86_64" ]]; then
  pass "Host architecture is x86_64"
else
  fail "Expected x86_64 host; detected $ARCH"
fi

if [[ -r /proc/meminfo ]]; then
  MEM_KB="$(awk '/^MemTotal:/ {print $2}' /proc/meminfo)"
  if [[ "$MEM_KB" =~ ^[0-9]+$ ]] && (( MEM_KB >= 67108864 )); then
    pass "RAM is at least 64 GiB"
  else
    fail "RAM is below the current AOSP 64 GiB minimum"
  fi
else
  fail "Cannot read /proc/meminfo to verify RAM"
fi

if command -v df >/dev/null 2>&1 && [[ -d "$CHECK_DIR" ]]; then
  FREE_KB="$(df -Pk "$CHECK_DIR" | awk 'NR==2 {print $4}')"
  if [[ "$FREE_KB" =~ ^[0-9]+$ ]] && (( FREE_KB >= 419430400 )); then
    pass "At least 400 GiB free on the planned source filesystem"
  else
    fail "Less than 400 GiB free on the planned source filesystem"
  fi
else
  fail "Cannot inspect free disk space for $CHECK_DIR"
fi

if command -v repo >/dev/null 2>&1; then
  REPO_VERSION="$(repo version 2>/dev/null | head -n 1 || true)"
  pass "Repo launcher is installed: ${REPO_VERSION:-version unavailable}"
else
  fail "Repo launcher is not installed"
fi

if [[ -e /dev/kvm ]]; then
  pass "KVM device exists; Cuttlefish virtualization may be available"
else
  info "No /dev/kvm detected; Cuttlefish may require a different host or virtualization setup"
fi

printf '\n'
if (( failures == 0 )); then
  printf 'Preflight passed. This only checks host prerequisites; it does not build AOSP.\n'
  exit 0
fi

printf 'Preflight failed: %d requirement(s) need attention. No host changes were made.\n' "$failures"
exit 1
