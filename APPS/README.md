# SUPY APPS

First-party application source is maintained in independent app folders.
The first implementation is [SUPY Notes](supy-notes/README.md), a local-only
Qt Quick application with note creation, editing, listing and deletion.

Apps must declare only the platform permissions they need, prefer local-first
behavior, and pass accessibility, RTL/LTR, lifecycle, data-retention and
permission reviews. Source code is not a package: Click packaging, installation
and device validation remain release gates.


The first-party app set also includes [SUPY Phone](supy-phone/README.md),
an Arabic-first call and SMS handoff interface that delegates to trusted
platform applications and requires user confirmation before sending.
