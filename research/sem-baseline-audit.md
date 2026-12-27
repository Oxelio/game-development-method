# Software Engineering Method — baseline audit
Status: preliminary desk review, not a change proposal or a normative decision.
Date: 2026-12-27.

## Baseline and evidence
Repository: [Oxelio/software-engineering-method](https://github.com/Oxelio/software-engineering-method), main at [a8f7b6d](https://github.com/Oxelio/software-engineering-method/tree/a8f7b6d36f9907fc5f0c125ae62c0b223da7d79e). The installed plugin 0.12.0 pins that same revision. Reviewed all eleven normative root Markdown files, CONTRIBUTING.md, plugin/build.json, docs/plugin-release.md and selected package_plugin.py functions. No local CI execution or runtime plugin behavior evaluation. This is a static baseline review, not an independent effectiveness audit.

## Established strengths
| Existing owner | Finding | Implication |
|---|---|---|
| core-model.md | Separates Work Type, Change Characteristic, Depth, Work State, Activity, Gate and Role; planning orthogonal to state; current truth, approved target and historical rationale distinct. | Reuse vocabulary where the same semantics apply; no parallel generic model without justification. |
| lifecycle.md | Selectable routes, return upstream, Research / Discovery route with POCs, technical design as activity, approval as authority result, review and validation distinct. | Already supports software discovery and iteration. Do not frame SEM as waterfall. |
| work-classification.md | Risk-based depth and conditional artifact triggers; human functional approval; no artificial spec for pure architecture changes. | Good basis for proportional game-related software work; test game-specific scope and uncertainty. |
| artifact-ownership.md | One authority per subject; current vs target; external operational owners allowed. | Game design rules, feature behavior, work state and observed play must retain distinct owners. |
| roles.md | Coordinator cannot inherit other authority; capability, permission, role and gate separate. | Global plugin orchestration should respect explicit authority instead of becoming a super-role. |
| context-manifest.md / project-method-profile.md | Activity-scoped context, semantic bindings and missing/conflicting owner handling. | Extend or compose bindings for non-software disciplines only after testing; keep current SEM standalone. |
| working-decision-log.md | Bounded working decisions, integration into durable owners before closure. | Useful for discovery and handoffs; no requirement to turn every design note into a record. |
| readiness-review.md | Checks prerequisites, authority, execution, evidence; quick checks possible. | Preserve readiness for committed implementation; avoid applying production readiness to throwaway prototypes. |
| review-validation.md | Review vs evidence; actual implementation tested against authorized targets. | Add distinct experiential evaluation in game design; a compliant feature can still be unfun. |

## Integration gaps, not defects in a software method
1. Functional Specification owns approved software behavior. GDM needs a compatible owner for game rules that can also exist before or without software. Design a reference contract; avoid two competing specifications or double functional approval.
2. Product creative intent, investment/portfolio decisions and content production are beyond SEM's stated scope. GDM/GDev need to own the coordination rules while adopting projects own concrete decisions.
3. Software discovery already permits POCs. Game discovery needs a separate question/experiment/evidence loop, potentially with software work nested within it. Define bounded prototype scope, external playtest/privacy constraints, and criteria for transition to committed production.
4. SEM's work lifecycle concerns a work item, not game product maturity. Product phases, milestone acceptance, artifact authority and operational work states should not be collapsed.
5. The quality/evidence gates assess engineering compliance. Experiential evidence may contradict the design target rather than implementation. Define distinct feedback paths and no automatic authority promotion.
6. Content/UX/art/audio workflows may require non-software roles, but whether a common core is necessary remains unproven.

## Packaging discovery
Contrary to the earlier assumed split architecture, SEM's active repository already contains canonical source AND plugin inputs, a deterministic builder, validation tests, and a reviewed tag-based publication procedure. The old GPT repository is explicitly historical per CONTRIBUTING.md. Do not move or duplicate these editable inputs now.

A temporary release snapshot repository was created for the deployed plugin and subsequently deleted by the owner after deciding to consolidate on three method repositories. The active SEM source and installed plugin remain available. The snapshot is no longer an available distribution source. All eleven bundled reference texts matched the pinned method commit. Fifteen of sixteen payload digests matched; the compatibility manifest was semantically identical to the builder's generated JSON but had different serialization. Original compressed archive was not retrieved, so full package verification and runtime tests remain open. No account update performed.

## Recommendation for the next design stage (proposed)
Preserve SEM v0.12.0 unchanged. Compare composition with a shared-core option using real routes before extracting common concepts. The owner subsequently confirmed one active repository per method, including editable plugin inputs, with distributions intended for GitHub Releases. This is a repository ownership decision, not approval of experimental method semantics. See [distribution ownership](../decisions/distribution-ownership.md).

## Open verification
Inspect full CI and tests; run package builds and tests in a suitable environment; exercise current plugin against classification, readiness and conflicting-context cases. Conduct comparative workflow walkthroughs across tabletop, exploratory code, approved feature, content-only production, and non-game software. Check newer research and negative results before changing method semantics.
