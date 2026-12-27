# AOSP Build Host Requirements

**Status:** Planning baseline; no build host provisioned or validated.

## Official AOSP requirements

The current AOSP setup documentation specifies:
- 64-bit x86 workstation.
- 64-bit Linux distribution with glibc 2.17 or later.
- At least 400 GB free disk space for checkout and build (documented breakdown: approximately 250 GB checkout + 150 GB build).
- At least 64 GB RAM.

Google's current build documentation recommends using the toolchain and prebuilts supplied by the selected AOSP branch. Re-check upstream requirements before provisioning because they can change.

Official references:
- https://source.android.com/docs/setup/start/requirements
- https://source.android.com/docs/setup/start
- https://source.android.com/docs/setup/build/building

## SUPY project operating profile

| Area | Project requirement |
|---|---|
| CPU architecture | 64-bit x86_64 Linux host |
| Memory | 64 GB RAM minimum per current AOSP guidance; more headroom is preferable |
| Storage | At least 400 GB free for one checkout/build; extra capacity for caches, logs, and artifacts |
| OS | Supported 64-bit Linux distribution meeting the selected branch's current glibc requirements |
| Source control | Git plus verified Repo launcher |
| Build tools | Use toolchain versions supplied/recommended by the selected AOSP branch |
| Network | Stable high-bandwidth connection for multi-repository source sync |
| Virtualization | KVM support if running Cuttlefish locally |
| Artifact storage | Separate controlled storage; do not commit large build outputs to source repository |
| Secrets | Signing keys and credentials stored outside Git and CI logs, with restricted access |

## CI and cloud-host policy

- Ordinary hosted CI runners are suitable for lightweight checks: schema validation, linting, unit tests, manifest validation, and documentation checks.
- Do not assume a standard GitHub-hosted runner can perform a full AOSP build.
- A full build runner must be selected only after confirming RAM, disk, CPU, runtime limits, cache policy, virtualization access, and artifact retention.
- Cloud capacity can create ongoing costs. No paid machine or resource should be provisioned without an explicit budget and approval.
- Do not put private signing keys, OEM credentials, proprietary vendor blobs, or licensed firmware in public logs or source control.
- Use least-privilege access and record the exact host image/toolchain for each build.

## Host readiness checklist

- [ ] Host is 64-bit x86_64 Linux.
- [ ] RAM and free disk meet the selected branch's current requirements.
- [ ] Linux distribution and glibc meet upstream requirements.
- [ ] Repo launcher installation and integrity process are documented.
- [ ] Network and source mirror strategy are approved.
- [ ] KVM availability is confirmed if Cuttlefish is to run on this host.
- [ ] Build cache and artifact retention are sized.
- [ ] Cloud/host cost is approved before provisioning.
- [ ] Secret storage and access policy are approved.
- [ ] A clean environment can be recreated from documented configuration.

A checked box must represent an observed verification, not an intention.
