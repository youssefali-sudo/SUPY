# SUPY Tests

This directory is reserved for cross-component test plans, test fixtures that contain no sensitive data, compatibility matrices, performance benchmarks, and release qualification evidence.

Tests must state the component version, target device or environment, prerequisites, expected result, actual result, and evidence. Hardware compatibility must be demonstrated on the named hardware revision.

## Executable component test suites

The following suites run in the `SUPY product components` GitHub Actions workflow:

- `tests/test_brain_action_policy.py`
- `tests/test_cloud_offline_queue.py`
- `tests/test_security_audit_chain.py`

The workflow also compiles Python sources and checks that the SUPY Notes QML
source includes its local database and core note operations. This is a source
contract check, not a QML runtime or Ubuntu Touch device test.

The C++ capability service has a separate workflow:
`.github/workflows/supy-capability-service.yml`.
