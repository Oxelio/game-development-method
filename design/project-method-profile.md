# Candidate composed project method profile

Status: proposed extension after pilot 0.1.1. Not an adopted project policy or deployed plugin feature.
Basis: [pilot](pilot-method.md), [authority contract](authority-and-work-contract.md), SEM [Project Method Profile](https://github.com/Oxelio/software-engineering-method/blob/a8f7b6d36f9907fc5f0c125ae62c0b223da7d79e/project-method-profile.md) and [Context Manifest](https://github.com/Oxelio/software-engineering-method/blob/a8f7b6d36f9907fc5f0c125ae62c0b223da7d79e/context-manifest.md).

## One project profile, independently consumable methods

A profile is a semantic index of project-owned sources and policy. Prefer extending an existing SEM-compatible profile rather than creating three independent, competing indexes. It may be a Markdown document, structured configuration or service; no parser or format is assumed. The profile owns adoption configuration only where explicitly assigned. Project facts remain in their owners.

Each method can be absent, evaluated without adoption, or adopted at an explicit revision/scope. Version pins identify the method sources, not plugin UI versions. The project identifies its effective policy, deliberate deviations and responsible authority. The installed pilot cannot declare itself adopted. A tabletop project may use Game Design alone, a non-game software project SEM alone, and a game project all three. No artificial method dependency is required.

## Bindings

Retain SEM's existing slot meanings unchanged where applicable. These are candidate additions, not new SEM requirements. A slot identifies a responsibility; a binding can resolve a scope-specific collection or locator rule.

| Slot | Semantic owner |
|---|---|
| project.vision | Top-level project intent (existing SEM slot); can cover both product and creative direction where scopes are explicit |
| project.scope | Current scope and non-goals (existing SEM slot) |
| game.direction | Creative direction and experiential intent, if distinct from project.vision |
| game.pillars | Design arbitration criteria, if used |
| game.rules | Scope-indexed rule/system and functional target owners; may point to a rulebook or feature registry |
| game.world / game.narrative | Applicable world and narrative owners, only if relevant |
| game.experience_evidence | Discoverable playtest/experiment evidence, indexed by subject and revision, not a normative rule owner |
| game.presentation | Presentation intent and content constraints |
| production.commitment | Operational owner of authorized investment/scope commitments and sequencing |
| production.milestones | Milestone objectives, acceptance criteria, evidence and decision owner |
| production.capacity | Observed capacity/throughput and forecast sources, when needed |
| production.release_policy | Applicable quality floors, release authority, distribution/platform and support policy |
| governance.authority | Project-specific decision rights, delegation and approval records; may be covered by governance.delivery |
| governance.documentation / governance.delivery | Existing SEM slots; local conventions, routes, policy and permitted deviations |
| architecture.*, development.conventions, validation.policy, agents.* | Existing SEM slot families; activate their actual defined slots for relevant software or agent activities |

The dotted names are illustrative semantic keys, not a mandatory schema. Do not bind a slot merely to fill a table. A source may fulfill several responsibilities, and different scopes may resolve to different owners. Multiple candidates with overlapping authority are a conflict unless policy explicitly scopes them. An accepted future target is distinct from current effective behavior. A missing future milestone is not missing context for brainstorming.

## Activity-scoped resolution

| Activity | Required when relevant | Conditional |
|---|---|---|
| Explore a mechanic | Intended experience, relevant proposed/accepted direction, known rule owners, question and constraints | Related systems, previous evidence, scope, cost, participant safeguards |
| Approve a functional target | Relevant direction/scope and rules, complete bounded behavior, decision authority, acceptance evidence/criteria | World/narrative/UX constraints, delegated ranges, feasibility findings |
| Commit investment | Product scope, target or bounded discovery objective, capacity/cost/risk, commitment authority | Dependency and pipeline evidence, alternative scope |
| Prepare software delivery | SEM's actual requirements plus accepted target and commitment scope | Relevant game rules/constraints, content integration, experiential evidence |
| Produce content | Accepted intent and relevant functional bounds, integration and quality expectations | SEM when software work is necessary; accessibility review by impact |
| Evaluate integrated build | Build/rule/content revision, target and applicable quality/experience criteria, evidence method | Participant data, platform constraints, performance, regression history |
| Accept milestone/release | Applicable criteria, integrated evidence, residual risk and decision authority | Capacity forecast, platform approvals, support/recovery and release operations |

Use SEM's distinction between authority, working context and evidence where it applies, without requiring the SEM plugin for non-software work. Resolve progressively; re-resolve when activity or decision authority changes. Identify missing/conflicting required context, its consequence and resolution owner. Optional irrelevant sources do not block progress. Bounded exploration can proceed with declared assumptions; binding activity cannot pretend that required sources are resolved. An accessible plugin or repository is not proof of adopted method version, human approval or permission to write.

## Illustrative profile (fictional)

```yaml
methods:
  game-design:
    mode: evaluating
    revision: "<exact reviewed commit>"
    scope: "paper and digital discovery"
  game-development:
    mode: evaluating
    revision: "<exact reviewed commit>"
    scope: "milestone coordination"
  software-engineering:
    mode: adopted
    revision: "<exact project-adopted commit>"
    scope: "software work"
bindings:
  project.vision: docs/direction.md
  project.scope: docs/scope.md
  game.pillars: docs/direction.md#principles
  game.rules: docs/rules/index.md
  game.experience_evidence: evidence/playtests/
  production.commitment: "tracker: scoped work commitments"
  production.milestones: docs/milestones/
  governance.delivery: docs/delivery-policy.md
  governance.authority: docs/delivery-policy.md#authority
  architecture.current: docs/architecture.md
```

This fixture omits unrelated slots on purpose; placeholders are not valid adopted pins. It does not declare any real project policy. The project must verify required bindings, scope/authority, compatibility and actual adoption before relying on it. No software or governance changes follow automatically.

## Adoption exit criteria (candidate)

Identify the current project policy and proposed method revisions, map owners and activities, distinguish compatibility from real contradictions, resolve or explicitly defer deviations, select a bounded pilot, and agree how the owner will evaluate it. Adopt only with explicit human authorization and synchronized owners. Preserve historical meaning rather than bulk relabeling status metadata. No global migration of all work in progress is required for a pilot.
