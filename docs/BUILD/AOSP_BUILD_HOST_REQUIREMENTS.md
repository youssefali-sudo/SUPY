# AOSP Build Host Requirements

**Status:** Planning baseline; no build host provisioned or validated.

## Official AOSP requirements

The current AOSP setup documentation specifies a 64-bit x86 workstation, a 64-bit Linux distribution with glibc 2.17 or later, at least 400 GB free disk space for checkout and build, and at least 64 GB RAM. AOSP's documented software flow uses Git, Repo, Python 3, OpenJDK/build prebuilts, and the Soong/Ninja build system.

These are upstream requirements, not a claim that SUPY has tested a host. Re-check the official documentation before provisioning because requirements can change.

References:
- https://source.android.com/docs/setup/start/requirements
- https://source.android.com/docs/setup/start
- https://source.android.com/docs/setup/build

## SUPY project operating profile

| Area | Project requirement |
|---|---|
| CPU architecture | 64-bit x86_64 Linux host |
| Memory | 64 GB RAM minimum per current AOSP guidance; more headroom is preferable for parallel builds |
| Storage | At least 400 GB free for one working checkout/build; provision extra for caches, artifacts, logs, and multiple branches |
| OS | Supported 64-bit Linux distribution meeting current AOSP glibc requirements |
| Source control | Git plus verified Repo launcher |
| Build tools | Use toolchain versions supplied/recommended by the selected AOSP branch |
| Network | Stable high-bandwidth connection for multi-repository source sync |
| Artifact storage | Separate controlled storage; do not commit large build outputs to source repository |
| Secrets | Signing keys and credentials stored outside Git and CI logs, with restricted access |

## CI and cloud-host policy

- Ordinary hosted CI runners are suitable for lightweight checks: schema validation, linting, unit tests, manifest validation, and documentation checks.
- Do not assume a standard GitHub-hosted runner can perform a full AOSP build.
- A full build runner must be selected only after confirming RAM, disk, CPU, runtime limits, cache policy, and artifact retention.
- Do not put private signing keys, OEM credentials, proprietary vendor blobs, or licensed firmware in public logs or source control.
- Use least-privilege access and record the exact host image/toolchain for each build.

## Host readiness checklist

- [ ] Host is 64-bit x86_64 Linux.
- [ ] RAM and free disk meet the selected branch's current requirements.
- [ ] Linux distribution and glibc meet upstream requirements.
- [ ] Repo launcher installation and signature/integrity process are documented.
- [ ] Network and source mirror strategy are approved.
- [ ] Build cache and artifact retention are sized.
- [ ] Secret storage and access policy are approved.
- [ ] A clean environment can be recreated from documented configuration.

A checked box must represent an observed verification, not an intention.