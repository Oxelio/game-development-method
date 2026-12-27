# Experimental pilot plugins 0.1.1

Date: 2026-12-27. Status: deployed privately; experimental method proposals, not adopted or validated standards.

## Changes and rationale

This revision addresses the seven adverse variants of the [0.1.0 assisted scenario review](../experiments/assisted-scenario-review-0.1.0.md). Route work by semantic effect, including data-only changes. Distinguish correction of an established requirement from proposed design change, resolve all project-adopted method revisions, separate target acceptance from investment and readiness, identify the scope of closure, and validate affected quality dimensions proportionally. The analytical route-choice experiment also motivated explicit recording of trade-offs after a model criterion passes. See [0.1.1 review](../experiments/revision-review-0.1.1.md).

## Pinned sources and reconstruction

| Component | Source revision |
|---|---|
| Game Design pilot and adapter | [e1a0f87](https://github.com/Oxelio/game-design-method/tree/e1a0f873250d2b2946ea99cc2325bf25668adc6b) |
| Game Development pilot and adapter | [81dfc78](https://github.com/Oxelio/game-development-method/tree/81dfc78b8302c147b346872380f4f552742ab49d) |
| SEM reference baseline (not bundled) | [a8f7b6d](https://github.com/Oxelio/software-engineering-method/tree/a8f7b6d36f9907fc5f0c125ae62c0b223da7d79e) |
| Packaging tool | [98b66b8](https://github.com/Oxelio/game-development-method/blob/98b66b823e98f60d54d905e8bba96ee301dd7bf4/tools/build_locked_plugin.py) |

The two version-specific source locks are owned by their respective repositories: [Game Design](https://github.com/Oxelio/game-design-method/blob/bcc7990b9e0a4ebfa5939a8d8b4e0c88f3841fda/plugin/locks/0.1.1.json) and [Game Development](../plugin/locks/0.1.1.json). The common packaging tool is infrastructure, not a normative dependency of Game Design. It builds Game Design using its source snapshot and its lock alone; building Game Development additionally requires the pinned Game Design snapshot. The 0.1.0 builder and original source revisions remain preserved.

From a directory containing clones of both method repositories, export the locked sources and use the newer packaging tool:

```sh
mkdir -p snapshots/game-design-method snapshots/game-development-method
git -C game-design-method archive e1a0f873250d2b2946ea99cc2325bf25668adc6b | tar -xf - -C snapshots/game-design-method
git -C game-development-method archive 81dfc78b8302c147b346872380f4f552742ab49d | tar -xf - -C snapshots/game-development-method
python game-development-method/tools/build_locked_plugin.py --lock game-design-method/plugin/locks/0.1.1.json --sources snapshots --output dist
python game-development-method/tools/build_locked_plugin.py --lock game-development-method/plugin/locks/0.1.1.json --sources snapshots --output dist
```

The standard-library builder checks exact Git blob hashes, validates the controlled manifest and skill metadata, derives the compatibility manifest from the single portable source, records provenance and produces deterministic ZIPs. It checks lock content against source bytes, not Git commit membership itself; the release review separately checked each locked path against its stated GitHub revision. This tool is intentionally scoped to the two current skills-only pilots, not a general plugin packaging SDK.

## Build and deployment receipts

| Upload | ZIP files | SHA-256 |
|---|---:|---|
| Game Design Method 0.1.1 | 5 | `5eec760649685fb3deaa92cf8072b6ad6855bee6155f1902cba00a701cb327cc` |
| Game Development Method 0.1.1 | 6 | `b272035554e415da4b37fca522c95a5ab0ae118c35e98119ed1810f757e4360b` |

Both builds were repeated byte-for-byte, all payload digests matched provenance, manifests parsed as JSON and skill frontmatter parsed as YAML. Existing portable metadata matched 0.1.0 except the version. An independent Game Design source-only build produced the same ZIP; a modified method blob was rejected before writing an archive. All six source blob IDs and the packaging tool/lock blobs matched GitHub. Network Git cloning was unavailable in the build environment; exact local source snapshots were reconstructed and hash-checked instead.

Both existing private personal plugins were updated with their observed release guards. Read-back confirmed current version 0.1.1, unchanged private personal scope, expected inventory, both skills and all three method reference copies matching their locked Git sources, correct provenance source mappings, and equivalent manifest presentation apart from account author/developer metadata. Compatibility manifests have synchronized versions and presentation. The release histories retain 0.1.0. No new plugin identity was created. Account identifiers and private contact data are omitted from this public receipt.

## Verification boundary

Upload ZIPs are reproducible source distributions, not guaranteed byte-identical host exports. The two updated releases are saved and inspected, not independently behavior-tested. Independent scenario runs, real participant playtests, method adoption and demonstrated outcome improvements remain pending. ZIP assets have not been attached to GitHub Releases because the available GitHub connector does not expose release asset uploads. No SEM, Tales of Nolia or public-directory publication changes were made.
