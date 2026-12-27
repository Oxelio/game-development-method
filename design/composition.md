# Composition exploration
Status: proposed — no architecture selected.

## Alternatives
A. Independent methods plus project-level integration. Low structural coupling; risks duplicated vocabulary and inconsistent handoffs.
B. Game Development Method composes Game Design Method and Software Engineering Method through explicit contracts. Preserves specialization; risks excessive orchestration or ambiguous authority.
C. Shared Method Core with independently consumable methods. May eliminate proven duplication; adds dependency and release coordination. Do not extract until semantics and use cases demonstrate need.

## Candidate boundaries
Game Design: experiential intent, game rules, discovery, functional authority, systems interactions and experiential evidence.
Software Engineering: generic software governance, technical decisions, realization and technical verification; preserves independent non-game use.
Game Development: product investment, scope/resources, integrated milestones, multidisciplinary content production, release and cross-disciplinary coordination.

A functional decision is not a funding commitment. A technical pass is not proof of a good experience. A prototype may learn about experience without production authority. An integrated playtest can reopen functional, technical or product decisions.

## Candidate interface
Pass identifiers/revisions of authoritative sources, functional intent and constraints, approval state, evidence, remaining uncertainty, acceptance criteria, required technical/production decisions and owner. No duplicated normative spec. Feedback routes findings back to the responsible owner rather than editing another discipline's policy.

## Open questions
- Align or map work state, maturity, authority and evidence without redundant mandatory metadata.
- Who owns product direction versus creative direction, and how to arbitrate?
- How to classify exploratory software prototypes and content work?
- How to combine technical validation with experiential evaluation?
- What minimum profile/context is required for agents, without overloading human teams?
- Can plugins share or assemble skills reliably? Verify actual tooling.

Do not revise SEM or adopting project governance on the basis of this proposal.
