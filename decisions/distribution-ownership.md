# Distribution ownership decision

Status: accepted repository organization; does not approve any pilot method rule.
Date: 2026-12-27.

## Context and decision

The owner selected three active method repositories (Software Engineering Method, Game Design Method and Game Development Method) and removed the separate plugin snapshot repository. Editable method and plugin inputs remain in the corresponding method repository, logically separated. The method is independent of the adapter; generated copies of its documents are distribution inputs, not editable normative owners. No independent plugin-source repository or shared Method Core is required now.

Each method may evolve its method semantics and its plugin version separately. Pin exact source revisions and imported method references; preserve release provenance. A plugin account publication is distinct from a Git source release. GitHub Releases are the intended long-term location for reproducible distribution ZIPs and receipts. Do not claim an asset has been uploaded merely because a tag, a release entry or a successful CI run exists. An archived original host package and a reconstructed upload ZIP are also distinct artifacts. Keep private account data out of public repositories.

## Alternatives and consequences

Separate source repositories would allow independent ownership and access control but add coordination, revision pinning and release overhead. One repository per method provides atomic local changes and simpler ownership without forcing the three methods into one repository. Review the decision if actual separate team ownership, license boundaries, substantial backend infrastructure or independent product lifecycles require it. This decision does not require relocating SEM's existing root documentation.

## Current verification

- The three active repositories are accessible; the former SEM plugin snapshot repository returns 404.
- SEM main and tag v0.12.0 both resolve to a8f7b6d36f9907fc5f0c125ae62c0b223da7d79e. The [tag workflow](https://github.com/Oxelio/software-engineering-method/actions/runs/40956572015) reports success. The GitHub release has no uploaded assets and the tag run has no retained artifacts. The account plugin still reports version 0.12.0 with 17 package files. Thus the source/build recipe and installed version survive; the removed snapshot and original compressed archive have not been independently recovered.
- The two 0.1.0 game method packages were built from pinned sources and installed privately; no account changes are required by this decision. The corresponding release artifacts still need durable distribution storage. Direct release-asset upload is not exposed by the available GitHub connector. Do not recreate the deleted repository to work around that.

## Follow-up

Retain or rebuild the exact reviewed upload distributions and checksum receipts, verify against account read-back with allowed host manifest transformations, and attach them to the intended GitHub releases through an authorized release mechanism. Keep the existing SEM source and installed plugin unchanged until a justified reviewed change is needed. No new license is inferred from public visibility.
