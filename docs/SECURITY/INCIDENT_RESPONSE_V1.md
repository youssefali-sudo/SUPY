# SUPY OS Security Incident Response v1

**Status:** Initial operating procedure; named responders and contact channel must be assigned before public release.

## Severity levels
- **SEV-1 Critical:** active exploitation, signing-key compromise, verified-boot/update trust compromise, or broad exposure of sensitive user data.
- **SEV-2 High:** exploitable privilege escalation, serious data exposure, or remotely reachable critical flaw with meaningful exposure.
- **SEV-3 Medium:** limited-scope vulnerability with mitigations or constrained prerequisites.
- **SEV-4 Low:** hardening gap or issue with low practical impact.

Severity is provisional and must be adjusted based on affected builds, exploitability, exposure, and available mitigations.

## Response sequence
1. **Receive and preserve:** record report time, reporter contact preference, affected build/device, reproduction summary, and evidence. Restrict access to sensitive reports.
2. **Triage:** assign severity, identify affected components/versions, determine whether exploitation is known, and appoint an incident owner.
3. **Contain:** pause affected OTA/release promotion, revoke exposed credentials where applicable, disable only the affected feature through a safe mechanism, and communicate mitigations.
4. **Investigate:** preserve logs and artifacts, establish scope and root cause, avoid collecting unnecessary personal data, and coordinate with upstream AOSP/vendor maintainers where relevant.
5. **Fix and verify:** prepare a reviewed patch, add regression tests, validate on affected configurations, and check that the fix does not weaken another security boundary.
6. **Release:** sign and distribute a verified update, use staged rollout where possible, monitor uptake/failure signals, and provide clear user guidance.
7. **Close and learn:** publish an advisory when safe, document timeline and impact, complete root-cause analysis, and track preventive actions.

## Signing-key or trust-root incident
- Treat suspected production signing-key exposure as SEV-1.
- Stop release promotion and OTA signing immediately.
- Preserve audit evidence and restrict access to key-management systems.
- Follow a pre-approved key rotation and device recovery strategy; do not improvise trust-root changes.
- Coordinate affected-device recovery with the device/OEM trust-chain owner.

## Vulnerability disclosure
- Establish a monitored security contact before public distribution.
- Acknowledge reports without promising a fixed date before impact is understood.
- Do not publish exploit details or user data while affected users remain exposed.
- Credit reporters only with their consent.
- Coordinate fixes and advisories with upstream maintainers and device vendors when their components are affected.

## Operational readiness blockers
Before any public pilot, SUPY must assign an incident commander, security contact, release authority, vendor escalation contacts, supported-version policy, and an out-of-band communication channel.
