# Pilot package verification

Date: 2026-12-28. Scope: distribution integrity, not method effectiveness.

## Local verification

Requires Python 3.12 (standard library only) and Git for the Git-source mode. From this repository:

```sh
python -m unittest discover -s tests -v
```

From a parent directory containing full clones named game-design-method and game-development-method:

```sh
python game-development-method/tools/verify_pilot_releases.py --repos . --output verified
```

The verifier reads exact historical lock and source blobs from their pinned Git commits, verifies blob identities and recorded SHA-256 receipts, rebuilds each distribution twice, checks the ZIP and provenance inventories, and compares imported design references. It emits the four reviewed 0.1.1 and 0.2.0 archives only after the checks succeed. The historical release receipts remain the release record; hard-coded expected hashes in the verifier are regression expectations, not a second release definition.

Offline mode, if the original four reviewed upload ZIPs are available in one directory:

```sh
python tools/verify_pilot_releases.py --archives /path/to/archives --output verified
```

This checks original archive receipts, reconstructs the exact source locks and bytes, and reproduces the packages. It does not independently establish membership of a source blob in a Git commit. It is not a substitute for Git-source verification.

## Executed on 2026-12-28

- 14 isolated unit tests passed locally, including invalid source mappings, missing and extra references, mixed/invalid revisions, changed bytes/digests, unsupported versions, missing skill links, manifest version mismatch, unsafe paths, independence of Game Design's source inventory and reproducibility.
- All four original upload archives matched the recorded SHA-256 receipts, and were rebuilt twice in offline mode with identical bytes. All three cross-package imported reference comparisons passed.
- The locally executed builder, verifier and test source blob identities matched the repository sources. The original source-lock commits and archived payload bytes are unchanged.

## Continuous integration

[Verify historical pilot distributions](../.github/workflows/verify-pilots.yml) runs the unit suite and Git-source verification on Linux and Windows for pushes and pull requests to main, and manual dispatch. The workflow pins action revisions and the Game Design history checkout, uses read-only repository permissions, and uploads verified ZIPs as temporary Actions artifacts (30 days). Independent comparison against the same historical receipts on both platforms is required. No publishing or plugin-account updates are performed by CI.

The first [CI run 52195033494](https://github.com/Oxelio/game-development-method/actions/runs/52195033494) completed successfully on both Linux and Windows on 2026-12-28. All unit-test, Git-source reconstruction and artifact-upload steps succeeded. Unlike the local offline check, this run reconstructed the four archives directly from the pinned Git objects and verified the historical receipts on each platform.

Actions artifacts are not durable GitHub Release assets. For long-term storage, attach the verified ZIP corresponding to each method and version to that method's own reviewed release, after checking the recorded SHA-256. Do not copy account-specific metadata or private project artifacts into the release. No automatic release publication is authorized by this verification workflow. The 0.1.0 release uses its preserved release-specific builder and is outside this verifier.

These checks do not demonstrate independent assistant behavior, human playtest results, token savings, or improved production outcomes.
