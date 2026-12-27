# SUPY licensing decision and scope

**Decision recorded: 2026-12-27.** SUPY adopts a split licensing model for project-authored material. This file documents the intended scope; it is not a legal opinion or a substitute for checking the provenance of each contribution.

## Adopted project licenses

1. **Project-authored software and configuration:** GNU General Public License v3.0 or any later version, as published in the root [LICENSE](../LICENSE) file. SPDX identifier: `GPL-3.0-or-later`.
2. **Original project documentation:** Creative Commons Attribution 4.0 International, as described in [LICENSE-DOCS.md](../LICENSE-DOCS.md). SPDX identifier: `CC-BY-4.0`.
3. **SUPY name, logo and brand identity:** not granted by either license. Brand assets and identifiers are excluded; contact the project owner for permission to use them in a way that implies official affiliation or endorsement.
4. **Third-party and upstream material:** remains under its original license and notices. This repository does not relicense Ubuntu Touch, Lomiri, AOSP, Linux, Halium, vendor components, or third-party dependencies.

## Important scope limits

- The GPL applies only to software and configuration authored by the SUPY project and eligible for licensing by its rights holders. It does not override third-party licenses or automatically relicense every file in the repository.
- CC BY 4.0 applies only to original project-authored documentation. Third-party quotations, screenshots, images, fonts, icons, diagrams, and other separately licensed material are excluded.
- The SUPY brand exclusion is a copyright/trademark policy statement, not a claim that every logo or design right has been registered.
- Existing contributions must be reviewed for provenance and contributor authority. Do not assume a file is project-owned solely because it appears in this repository.
- The historical Android launcher prototype and its dependencies need their own dependency/license review before distributing a combined build or binary.
- No proprietary firmware, vendor blobs, private signing keys, credentials, or restricted upstream source should be added to this repository.

## Before public release

- [ ] Review file history and provenance for code, documentation, diagrams, fonts, icons, and images.
- [ ] Identify copied or adapted upstream content and preserve required notices.
- [ ] Review dependency manifests and exact dependency versions.
- [ ] Review workflow actions and scripts copied from third parties.
- [ ] Confirm rights to all SUPY identity assets and original illustrations.
- [ ] Check all contributors have authority to license their contributions under the stated terms.
- [ ] Complete secret scanning and remove any accidentally committed credentials before making the repository public.
- [ ] Have a trusted adult/guardian and, where possible, a qualified legal reviewer check the licensing and publication decision.

## Repository visibility and project status

The license files do not change GitHub repository visibility. The repository may remain private until its owner changes visibility in GitHub settings. A private repository with license files is not yet publicly accessible as an open-source project.

SUPY remains an engineering foundation: no Ubuntu Touch source checkout, SUPY system image, boot, or device qualification is claimed.
