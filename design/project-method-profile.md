# Composed project method profile

Status: experimental 0.2.0; candidate adoption contract, not an adopted policy.

## Scope

A profile is a semantic index of project-owned sources and policy, not a second project summary. Prefer extending an existing SEM-compatible profile rather than creating three indexes. No required file format, parser or directory layout. Each method can be absent, evaluating, or adopted at an explicit revision and scope. Pin method source revisions, not just plugin versions. Identify local policy, deviations and decision authority. Installed plugins do not establish adoption. Standalone design and non-game software need not adopt the global method.

## Bindings

Retain actual SEM slots and meanings unchanged. Candidate additional slots:

| Slot | Semantic owner |
|---|---|
| project.vision / project.scope | Existing SEM slots for intent and scope/non-goals |
| game.direction / game.pillars | Creative intent and design arbitration criteria |
| game.rules | Scope-indexed rule/system and functional target owners |
| game.world / game.narrative | Applicable world and narrative owners |
| game.experience_evidence | Discoverable experiment/playtest evidence, not normative rules |
| game.presentation | Presentation intent and content constraints |
| production.commitment | Authorized investment/scope and sequencing |
| production.milestones | Objectives, acceptance criteria, evidence and authority |
| production.capacity | Observed throughput/capacity and forecast |
| production.release_policy | Quality floors, release authority, distribution and support |
| governance.authority | Project decision rights/delegation, possibly in delivery policy |
| governance.documentation / governance.delivery | Existing SEM local conventions/routes/policy |
| architecture.*, development.conventions, validation.policy, agents.* | Actual SEM-defined slots when relevant |

Bindings identify a source, scope, or locator rule. One source can fulfill multiple roles; different scopes may resolve to different owners. Multiple overlapping authoritative claims are a conflict unless policy resolves them. A future target is distinct from current effective behavior. Do not populate irrelevant slots or duplicate facts. A project without a profile may resolve owners directly.

## Activity scope

| Activity | Resolve when relevant |
|---|---|
| Explore mechanic | Intended experience, relevant proposed/accepted direction, known rules, question/constraints; prior evidence and linked systems as needed |
| Review or accept target | Direction/scope, rules, bounded behavior, decision authority, criteria and dependencies |
| Commit investment | Product scope, target or bounded discovery objective, capacity/cost/risk, commitment authority |
| Prepare software | Actual adopted SEM requirements, authorized target/commitment, relevant game constraints |
| Produce content | Accepted intent and functional limits, integration and quality expectations |
| Evaluate build | Tested revision, target, applicable criteria, evidence method and dependencies |
| Accept milestone/release | Applicable criteria, integrated evidence, residual risk and decision authority; platform/support/capacity when applicable |

Context is resolved for the requested activity, not the entire project. Missing future milestones need not block brainstorming. Re-resolve on changed activity, role, target or dependency. Use the context contract for conflicts and gates.

## Adoption

Identify current policy and candidate method pins; map owners, activities and real contradictions; resolve or explicitly defer deviations; choose a bounded pilot and evaluation criteria. Adoption requires explicit human authorization and synchronized owners. Preserve historical status meanings; do not bulk relabel documents or migrate all work for a pilot. The profile only owns adoption configuration when intentionally assigned. No automatic changes follow from a proposed profile.
