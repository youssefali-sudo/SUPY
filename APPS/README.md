# SUPY APPS

First-party application source is maintained in independent app folders.
The first implementation is [SUPY Notes](supy-notes/README.md), a local-only
Qt Quick application with note creation, editing, listing and deletion.

Apps must declare only the platform permissions they need, prefer local-first
behavior, and pass accessibility, RTL/LTR, lifecycle, data-retention and
permission reviews. Source code is not a package: Click packaging, installation
and device validation remain release gates.
