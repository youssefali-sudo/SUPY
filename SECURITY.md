# SUPY OS Security Policy

## Scope

This policy covers security issues in SUPY-maintained repository content, tooling, configuration, documentation and any future SUPY integration code.

SUPY is an early-stage project and does **not** currently claim a released or qualified SUPY operating-system image. Ubuntu Touch, Lomiri, Linux kernel and third-party components have their own security processes; report upstream issues to the relevant project as well when appropriate.

## Reporting a vulnerability

**Do not publish an unpatched vulnerability, exploit steps, credentials, private keys or sensitive device logs in a public issue.**

Use GitHub's private vulnerability reporting / Security Advisories feature for this repository if it is enabled. If private reporting is unavailable, contact the repository owner through the contact method shown on the GitHub profile and ask for a private reporting channel. Share only the minimum information needed to establish the issue.

Please include:
- A concise description of the affected component and impact.
- The affected commit, version or file path.
- Reproduction conditions, if safe to share privately.
- Any mitigations already known.
- Whether the issue affects upstream components as well as SUPY code.

Do not access, alter or disclose another person's data while investigating. Test only systems you own or are explicitly authorized to assess.

## Response expectations

During the foundation phase, reports will be reviewed on a best-effort basis. No formal response-time SLA is claimed. The maintainer will attempt to acknowledge credible reports, confirm scope and severity, coordinate a fix or upstream disclosure, and publish an advisory when safe and appropriate. Do not assume a report has been received until acknowledged.

Before any production OEM release, SUPY must publish a maintained security contact, severity process, supported-version policy and response targets.

## Security-sensitive areas

Future review must pay particular attention to:
- Boot chain, verified boot and recovery.
- System update signing, rollback and key custody.
- Privilege boundaries, permissions and inter-process communication.
- Device firmware and vendor components.
- Network services, browser integration and application isolation.
- Secrets in CI, release automation and repository history.
- Privacy-sensitive logs, telemetry and diagnostic uploads.

## Current security status

Security documents and static repository checks are preparatory controls only. They do not establish that a SUPY image, device port, boot chain, OTA system or application sandbox has been implemented or independently audited.
