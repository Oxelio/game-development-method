# Candidate production and integration artifact contracts

Status: proposed extension after pilot 0.1.1; not a deployed plugin feature.
Basis: [production and milestones](production-and-milestones.md), [pilot](pilot-method.md), [composed profile](project-method-profile.md).

A production record supports a decision. A project may use an existing work tracker, milestone, brief, table or one short note; do not require a separate document for each responsibility. Reference the single subject owner. Method artifacts guide the project; they do not own its actual commitments.

| Responsibility | Trigger | Required meaning |
|---|---|---|
| Product scope | Decide what a product/tranche covers | Audience/outcome, included scope/non-goals, constraints, assumptions, acceptance and authority |
| Discovery investment | Spend time/resources to resolve uncertainty | Question or opportunity, time/cost bound, responsible owner, evidence and stop/revisit trigger |
| Production commitment | Engage delivery resources | Authorized scope/target or dependency references, priority, capacity assumptions, constraints, accountable decision, exclusions |
| Work tracking | Coordinate execution or dependencies | Work identity, primary outcome, owner, route/depth as needed, dependencies, state/disposition and links; not duplicate specs |
| Material risk | Uncertainty can invalidate a commitment or decision | Risk/impact, owner, evidence/assumptions, mitigation or explicit acceptance, review/decision trigger |
| Milestone definition | A meaningful integrated investment or progression decision | Purpose, representative scope and exclusions, required evidence/quality floors, dependencies/capacity, decision owner |
| Milestone review | Decide whether evidence supports progression | Build/data/rule revisions, criteria and actual evidence, untested/unrepresentative aspects, residual risk, authority and decision/disposition |
| Content delivery brief | Coordinate bounded creative output | Intent, accepted behavior constraints, output/integration scope, review and evidence expectations |
| Release acceptance | Authorize distribution of a particular version | Identified build/platform/audience, applicable quality and distribution requirements, residual risk, support/recovery, actual decision authority |
| Post-release review | Decide support, changes or sunset | Evidence of operation, incidents/feedback, outstanding commitments, capacity and decision |

The product scope may authorize discovery without authorizing production. A commitment record may include several independently approved targets; a funded target does not become functionally accepted or engineering-ready by being prioritized. Work closure is scoped and does not imply a release. A milestone acceptance records a decision about evidence; it does not rewrite rule or architecture owners.

## Transition contracts

These are decision boundaries, not a fixed sequence or extra Work States. Investigations, design, delivery and production can overlap.

| Boundary | Before crossing | Outcome |
|---|---|---|
| Start bounded discovery | Relevant intent/question, known constraints, spend/risk permission where applicable | Experiment authorized within bounds, not committed production |
| Propose a stable target | Sufficient understanding of intended behavior, significant interactions and open choices | Candidate functional owner ready for applicable approval |
| Accept target | Resolved authority and required design criteria; evidence or explicitly accepted uncertainty | Accepted target, not effective behavior or commitment |
| Commit delivery | Explicit resources/scope, material risks and dependencies, authorized target or conditional commitment | Commitment with conditions; no unresolved target-level choices delegated silently |
| Start committed software implementation | Applicable SEM Readiness Gate and required project authority; commitment conditions satisfied | Engineering Work may proceed under SEM |
| Start committed content delivery | Accepted brief, authorized behavior bounds, feasible integration and validation expectations | Content scope may proceed; software/functional changes reroute |
| Close scoped work | Applicable reviews/evidence and synchronized owners, explicit disposition | Work concluded in its own scope, not automatic milestone acceptance |
| Accept milestone | Representative integrated evidence, residual risks and applicable capacity/quality criteria | Human decision to continue, revise, stop, defer or accept |
| Release | Applicable release policy, identified build and evidence, permission and decision authority | Authorized release; execution/operation evidence still separate |

A conditional investment can fund discovery, preparation or a delivery option before functional approval, but cannot bypass required acceptance for committed realization. Evidence that contradicts a target routes to its owner; stop or defer when unresolved conflicts block the next decision. A review of a paper rule can be enough for a paper-game scope; do not require a technical design or platform release policy there.

## Vertical slice and content throughput

A vertical slice is a candidate milestone, not a required stage. Define representative experience and the repeatable production path it is intended to test. Include actual effort for a repeat unit, dependencies, pipeline bottlenecks, quality and intentionally unrepresentative shortcuts. If no capacity/throughput evidence exists, mark production scalability unknown rather than extrapolating from polished appearance. A game jam may use one smaller playable target and explicit exclusions instead.

## Minimal handoff

Reference the work identity and target owner/revision, relevant acceptance and commitment evidence, intended outcome, applicable constraints and dependency owners, validation expectations and residual uncertainty. State destination responsibility and blocker disposition. Reuse an existing record if it fulfills this meaning. Do not create a second Functional Specification to feed SEM; confirm it satisfies SEM's adopted responsibility.

For integration, route findings according to semantic effect: functional or quality violation -> relevant correction owner; experience issue without violated requirement -> discovery; new scope or cost -> product/production decision; implementation feasibility -> engineering with escalation to design when behavior must change. A change to data, content or presentation may require functional approval.

This contract does not establish a universal document set, operating cadence, numerical scoring system or delegated permission. See the [fictional end-to-end walkthrough](../examples/composed-delivery.md) for a desk test.
