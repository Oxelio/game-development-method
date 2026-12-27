# Experimental pilot plugins 0.2.0

Date: 2026-12-27. Status: deployed privately; candidate methods, not validated standards or adopted project policies.

## Consolidation and loading

The 0.2.0 operating models are the entry points for the candidate release. Earlier research, design explorations and examples explain the rationale or provide evidence; they do not override the released contracts. No shared Method Core or mandatory agent hierarchy was introduced. The Game Design pilot remains independent of the global method and SEM. Game Development imports the exact two design references and resolves the adopting project's actual engineering method externally.

The new skills direct the assistant to load relevant contracts on demand: artifact/design activity, project profile, context/agent authority, and production/integration. This is a proposed context strategy, not an observed token-use reduction.

Whitespace-delimited word counts from the upload ZIPs:

| Package | 0.1.1 skill + own operating model | 0.2.0 skill + own operating model | All Markdown 0.1.1 -> 0.2.0 |
|---|---:|---:|---:|
| Game Design | 1454 | 699 | 1454 -> 1454 |
| Game Development | 1508 | 807 | 2746 -> 3943 |

Thus the default substantive entry material is shorter; total available development guidance increases. Loading behavior and task efficiency remain unmeasured.

## Source and build

| Component | Pinned revision |
|---|---|
| Game Design sources | [cc936d9](https://github.com/Oxelio/game-design-method/tree/cc936d9237c5578e82986b79bfd0ce2ea9049685) |
| Game Development sources | [a11fd4a](https://github.com/Oxelio/game-development-method/tree/a11fd4a5ccaa2628b8a2e7a3c3c6b98db9b6446c) |
| SEM baseline (external) | [a8f7b6d](https://github.com/Oxelio/software-engineering-method/tree/a8f7b6d36f9907fc5f0c125ae62c0b223da7d79e) |
| Build tool and development lock | [af08464](https://github.com/Oxelio/game-development-method/tree/af0846438734590361c2e1ae6e14ca5e2543e2eb) |
| Design lock | [7f3a184](https://github.com/Oxelio/game-design-method/blob/7f3a18449edc2e0352e41df13badf3f150f154f6/plugin/locks/0.2.0.json) |

From a directory containing clones of the two repositories:
```sh
mkdir -p snapshots/game-design-method snapshots/game-development-method
git -C game-design-method archive cc936d9237c5578e82986b79bfd0ce2ea9049685 | tar -xf - -C snapshots/game-design-method
git -C game-development-method archive a11fd4a5ccaa2628b8a2e7a3c3c6b98db9b6446c | tar -xf - -C snapshots/game-development-method
python game-development-method/tools/build_locked_plugin.py --lock game-design-method/plugin/locks/0.2.0.json --sources snapshots --output dist
python game-development-method/tools/build_locked_plugin.py --lock game-development-method/plugin/locks/0.2.0.json --sources snapshots --output dist
```
Use the identified builder revision and locks. The builder validates allowed package inventory, exact source mappings, one revision per source repository, Git blob identity, manifest/skill metadata and declared skill reference inventory. It is intentionally limited to the supported pilot releases; it is not a general-purpose plugin SDK. Commit membership is checked separately against GitHub.

| Upload | ZIP files | SHA-256 |
|---|---:|---|
| Game Design 0.2.0 | 6 | `4bf933118863bf703b1c73cf28819a434c8e989ecc07711ab75c72ecb3a17b8d` |
| Game Development 0.2.0 | 10 | `245d3114a3bc4b4b737d50a61467c9b9c9e3f21a4eda2a53326d4b76d9b33486` |

## Executed verification

All ten distinct source inputs were reconstructed locally and matched the GitHub blob IDs at the locked revisions; the builder and both locks also matched GitHub. Direct network cloning was unavailable in the execution environment.

24 local checks passed: deterministic reconstruction, provenance digests, preserved portable manifest metadata apart from version, YAML frontmatter, compatibility metadata and source mapping for each package (12); two identical imported Game Design reference checks; exact reconstruction of both 0.1.1 ZIPs with the upgraded builder (2); Game Design-only source build (1); rejected missing reference, wrong source path, wrong repository, mixed revision, bad digest, unsupported release and modified source bytes (7). Rejected cases produced no archive. These checks were executed using a local verification script; no CI run or persisted automated test suite is claimed.

Both existing private personal plugins were updated with their observed release guards. Read-back confirmed release/version/scope, exact inventories, all skill and method text matching their Git sources, matching provenance source mappings, and equivalent manifest metadata except host-normalized author/developer fields. Compatibility manifests had synchronized versions and presentation. Histories retain 0.1.0 and 0.1.1. No new plugin identity was created.

## Method review and limits

The release integrates existing artifact, profile, context/role and production contracts into activity references rather than requiring all detail for every request. It preserves the separate authority, commitment, readiness and actual-evidence boundaries; SEM's existing roles, context classes, artifact ownership, Work States and gates remain externally owned. A design-only project is not required to adopt SEM or the global method.

Remaining validation: independent plugin sessions using the existing fixture protocols (including context cases), human playtests and representative production experiments. Build and read-back checks do not prove assistant behavior, lower token consumption, game quality or productivity improvement. The actual experiment materials for an adopting private project remain private. SEM and adopting project governance were not modified. Release ZIP assets are not attached to GitHub Releases; the available GitHub connector does not expose release asset uploads.
