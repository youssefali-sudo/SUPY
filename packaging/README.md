# SUPY Core service packaging notes

The initial capability service is a read-only system D-Bus service. It is built
with CMake and Qt 5 Core/DBus (Qt 5.12 or newer).

## Build and test

From the repository root:

```sh
cmake -S core -B build -DBUILD_TESTING=ON
cmake --build build --parallel
ctest --test-dir build --output-on-failure
```

## Integration files

- `dbus/org.supy.Core1.conf`: system-bus ownership and client-call policy.
- `dbus/org.supy.Core1.service`: D-Bus activation metadata.
- `systemd/supy-capability-service.service`: hardened service unit.

The target package must create a dedicated unprivileged `supy-core` system
account before enabling the service, install the executable as
`/usr/bin/supy-capability-service`, install the D-Bus files under
`/usr/share/dbus-1/`, and install the systemd unit under
`/usr/lib/systemd/system/` (or the distribution's equivalent).

No privileged helper, hardware write, board-provider plugin, or device-specific
driver is included in this first implementation. The service reports only
read-only kernel metadata and a conservative UNKNOWN state for all hardware
capabilities. A future provider loader must validate ABI/version/structure
sizes and be separately security-reviewed before it is enabled.
