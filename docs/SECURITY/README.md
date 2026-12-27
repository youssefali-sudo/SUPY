# SUPY OS Security Program

SUPY security is a platform-wide engineering requirement, not a UI feature. This directory defines the minimum security baseline, threat model, verification gates, and incident-response process.

## Documents
- [Security baseline v1](SECURITY_BASELINE_V1.md)
- [Threat model v1](THREAT_MODEL_V1.md)
- [Release security gates v1](RELEASE_SECURITY_GATES_V1.md)
- [Security incident response v1](INCIDENT_RESPONSE_V1.md)

## Status
These documents are requirements and design controls. They do not mean the controls are implemented, tested, certified, or independently audited. Every control must be mapped to an exact AOSP baseline, device target, implementation, and test evidence before being marked complete.

## Non-negotiable principles
1. Preserve Android's security architecture; do not bypass platform permission, SELinux, keyguard, or verified-boot boundaries for convenience.
2. Default to deny, least privilege, and explicit user consent.
3. Keep private signing keys, production credentials, and proprietary vendor material out of source control and CI logs.
4. Fail closed for signature, integrity, authorization, and update-verification failures.
5. Make security claims only from reproducible evidence.
