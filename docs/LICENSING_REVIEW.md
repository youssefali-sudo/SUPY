# SUPY licensing review — pre-decision

**Status: review in progress. This document is not a license grant.**

This checklist records what was inspected before adding any project-wide license. It does not provide legal advice and does not establish ownership of every file.

## Current repository facts

- The repository is currently private.
- No root `LICENSE`, `COPYING`, or `NOTICE` file was present at the time of this review.
- A repository-wide GitHub code search for `SPDX-License-Identifier` and `Copyright` returned no matches. Search results are not proof that no third-party material or rights notices exist.
- The repository contains original-looking SUPY documentation, JSON configuration, SVG identity/architecture artwork, shell/Python validation scripts, and a historical Android launcher prototype.
- The historical Android prototype declares Kotlin, Android Gradle Plugin, AndroidX Activity, Jetpack Compose, Material 3, and Lifecycle dependencies. Their applicable licenses and notice requirements must be checked against the exact versions before distributing a combined binary or source package.
- GitHub Actions workflows reference third-party actions. Their use does not automatically mean their source is part of SUPY, but their terms and pinned-version/security practices should be reviewed.
- The AOSP-era documentation and scripts refer to upstream Android components. Before any public release, confirm that no upstream source, copied code, proprietary firmware, vendor blobs, or generated artifacts have been included without permission.
- The branding guide describes the SVGs as clean vector redraws of the initial concept. Confirm the provenance and creator permissions for each logo and illustration before granting broad reuse rights.

## Proposed separation — not yet applied

The following is a candidate model only:

1. **Project-authored software:** consider GPL-3.0-or-later, but only after confirming the provenance of every included code file and compatibility with third-party components.
2. **Project documentation:** consider CC BY 4.0 for original documentation, excluding third-party quotations, screenshots, logos, and other separately licensed material.
3. **SUPY name, logo and brand assets:** keep trademark/brand permissions separate from software and documentation copyright licenses. A software license does not automatically grant trademark rights.
4. **Upstream components:** retain their original licenses and notices. SUPY must not relicense Ubuntu Touch, Lomiri, Android, Linux, or other upstream work as if it owned them.

## Required checks before a license is added

- [ ] Review file history and provenance for code, documents, diagrams, fonts, icons, and images.
- [ ] Identify copied or adapted upstream content and preserve required notices.
- [ ] Review dependency manifests and exact dependency versions.
- [ ] Review workflow actions and any bundled scripts copied from third parties.
- [ ] Confirm the intended owner/rights holder for the SUPY name, logo, and original assets.
- [ ] Decide whether the proposed code and documentation licenses match the project's adoption and commercial goals.
- [ ] Have a trusted adult/guardian and, where possible, a qualified legal reviewer examine the final choice before publication or commercial agreements.
- [ ] Obtain explicit maintainer approval for the exact license texts and scope.
- [ ] Only then add license files and update contribution guidance.

## Release rule

Until the review is complete and an explicit license is published, do not assume that repository content is licensed for reuse. Keep the repository private unless the owner separately authorizes a visibility change. Do not add a license file, change repository visibility, or claim that SUPY is open source based only on this proposal.

## Review scope and limitation

This is a preliminary file-tree and code-search review of the repository's current default branch. It is not a complete legal provenance audit, does not inspect every historical commit or every binary asset, and cannot establish ownership or license compatibility on its own.
