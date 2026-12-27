# Pilot plugin distribution — 0.1.0

Status: experimental private deployments, 2026-12-27. Not a validated methodology or public-directory submission.

## Ownership and reconstruction

Plugin inputs live under `plugin/` in each method repository; `design/pilot-method.md` is the candidate method owner, not the skill. This arrangement follows the owner-confirmed single-repository-per-method decision, avoiding a second editable copy. Distribution archives belong in GitHub Releases rather than active plugin-source repositories; uploaded account packages and source releases remain distinct. See [distribution ownership](../decisions/distribution-ownership.md). The Game Development plugin packages the exact Game Design pilot reference, but does not embed SEM's complete method or depend on an undocumented inter-plugin API. For detailed engineering work it resolves the adopting project's SEM revision with authorized tools or reports a missing-context blocker.

The shared, release-specific [builder](../tools/build_pilot_plugins.py) is packaging infrastructure only. It reads pinned Git blobs, embeds source provenance and creates deterministic ZIPs with root manifests and skills. It can build the Game Design plugin alone without the Game Development method documents. Future releases should update the source lock, version and tests; do not rewrite this historical version's source files in place.

Source snapshots:
- [Game Design Method](https://github.com/Oxelio/game-design-method/tree/64c2b0658deb0095326d52e34e21805ef728a518)
- [Game Development Method](https://github.com/Oxelio/game-development-method/tree/4db53ae28691b8bc75fc6185a4c67a7a65e54e49)
- [SEM baseline](https://github.com/Oxelio/software-engineering-method/tree/a8f7b6d36f9907fc5f0c125ae62c0b223da7d79e) (referenced, not bundled)

To rebuild, clone the two method repositories into sibling directories, fetch these commits and export the relevant snapshots with their original repository directory names under a common source directory. Use the builder from the current Game Development repository, not the earlier pinned snapshot. For example, from a parent containing both clones:

```sh
mkdir -p snapshots/game-design-method snapshots/game-development-method
git -C game-design-method archive 64c2b0658deb0095326d52e34e21805ef728a518 | tar -xf - -C snapshots/game-design-method
git -C game-development-method archive 4db53ae28691b8bc75fc6185a4c67a7a65e54e49 | tar -xf - -C snapshots/game-development-method
python game-development-method/tools/build_pilot_plugins.py --sources snapshots --output dist
```

The Python builder has no external runtime dependencies. The release-specific lock rejects changed source blobs. The two clean source snapshots were reconstructed locally from source text, with all six Git blob IDs verified against GitHub; cloning from the execution environment was unavailable. The exact local builder blob was checked against GitHub after saving. Two successive package builds were byte-identical in the local environment. A separate local parse checked manifest JSON and skill YAML and the final ZIP inventory. Additional local checks passed: the Game Design package rebuilt independently without Game Development source files; a modified method blob was rejected before a package was written; every payload digest in each upload ZIP matched its provenance.

## Distribution receipts

| Plugin | Version | Upload ZIP files | Upload SHA-256 |
|---|---|---:|---|
| Game Design Method | 0.1.0 | 4 | `47d4275161f094c88d02b59417e4a44051ee93ca679d62935157622bc897066b` |
| Game Development Method | 0.1.0 | 5 | `3c3cf32d0ea88e59023898e66ade8b12c29d82dce301ec707c6a798f945ca2eb` |

Both account creations succeeded as private personal plugins. Read-back confirmed expected names, versions, all three method reference copies, and both skills matching GitHub text. The service added a compatibility manifest and changed author/developer presentation metadata in both portable manifests, including account contact metadata. These changes are recorded by category, without copying private contact data or account-scoped deployment identifiers into public GitHub. All non-author/non-developer fields in the portable manifests matched; the compatibility manifests presented the expected names, version, capabilities and prompts. Provenance remained present. The uploaded archives are reproducible source distributions; they are not byte-identical exports of the host-transformed packages.

## Verification limits and follow-up
Package creation, local reconstruction, manifest/YAML parsing and source read-back were performed. Host behavior, tool availability inside actual plugin sessions, inter-method routing, participant playtests and real project adoption remain unverified. No public submission, public listing, SEM modification or project-governance change occurred. Do not equate packaging success with methodological efficacy. See [evaluation prompts](../experiments/plugin-evaluation-protocol.md). For updates use the existing plugin identities and fresh release guards, retain the previous package, recheck the account inventory and separate method changes from deployment.
