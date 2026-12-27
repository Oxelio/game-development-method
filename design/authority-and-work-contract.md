# Candidate cross-method authority and work contract
Status: proposal for exploration, not approved governance.
Basis: [SEM baseline audit](../research/sem-baseline-audit.md), [composition alternatives](composition.md), [risk and experience synthesis](../research/risk-and-experience-synthesis.md).

## Design intent
Compose through contracts without requiring a new shared repository or a universal combined lifecycle. Preserve SEM semantics for software Work. For mixed work, choose a primary outcome and link supporting Work when the supporting activity has distinct deliverables, authority or risk. Do not create nested work items mechanically.

## Distinct facts
| Fact | Expected project owner | Interpretation |
|---|---|---|
| Product intent, audience and investment constraints | Product direction / production authority | What product is pursued and within which constraints. |
| Creative intent and design direction | Game direction owner | Desired player experience, design principles and trade-offs. |
| Game rules / functional target | Game design owner, referenced by engineering | Intended observable behavior with explicit authority, not proof of implementation. |
| Realization approach | Engineering or content production owner | Authorized means to implement the target, preserving it. |
| Actual playable state | Integrated build, versioned data and observation | Evidence of actual behavior; does not silently redefine the target. |
| Work status, sequencing, resources | Designated operational owner | Execution metadata, not content authority. |
| Experience findings | Playtest/research evidence owner | Observations, interpretation, limits; not a new game rule. |

A small project may use one file/person for several distinct scopes; the scopes remain separable. Direction and scope co-evolve through explicit trade-offs; no blanket priority rule allows product, design or implementation to silently rewrite another domain.

## Minimal handoff
Reference: work identity; target source and revision; applicable authority/approval; desired behavior and constraints; acceptance evidence; uncertainty and non-goals; operational scope/commitment; destination responsibility. Include only relevant information, never a competing normative specification. A game design specification can fulfill SEM's Functional Specification responsibility for a software scope if it meets the SEM contract and human approval requirement. The owner is the adopting project, not the method repository.

## Nested discovery
A primary design question may lead to a disposable software spike or paper prototype. Authorize the experiment and bound its cost, data handling and risk. Software Research / Discovery uses the existing SEM route. If prototype code is retained for production, establish explicit production scope, authority, architecture and evidence; prototype success alone cannot promote it.

## Feedback routing
- Implementation differs from approved behavior or an applicable quality requirement: correction with the relevant engineering or content owner.
- Implementation matches behavior and applicable quality requirements but experience disappoints: design discovery/behavior change; human functional approval before the new behavior is authorized. A desirable rule-violating exploit can motivate a separate design proposal while the existing rule remains authoritative.
- Required behavior is infeasible within constraints: joint product/design/engineering decision; revise the relevant owner.
- Asset/content quality issue: content owner; escalate if functional or technical change becomes necessary.
- Cost or schedule exceeds investment: production authority can stop, cut or defer; it cannot covertly change approved rules.
- Evidence insufficient: record unknown; choose additional research or explicit bounded decision under uncertainty.

## What is deliberately not prescribed
A shared method-core dependency; fixed product phase sequence; document counts; universal role titles; duplicated approval gates; a plugin-specific runtime protocol. A paper game must be able to apply game design without importing software engineering requirements.

## Proposed detailed contracts

See [project method profile](project-method-profile.md), [production artifact and transition contracts](production-artifact-contracts.md), and [Game Design artifact contracts](https://github.com/Oxelio/game-design-method/blob/f5b6310b54a5a6e86497c9029e204020a5e2731e/design/artifact-contracts.md). These are candidate extensions beyond the deployed 0.1.1 pilot, not automatic changes to adopted project policy.

## Open test
See [synthetic walkthroughs](../experiments/composition-walkthroughs.md) for initial attempts to find contradictions. These examples do not establish effectiveness.
