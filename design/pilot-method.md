# Game Development Method — pilot operating model

Status: Experimental proposal, 0.1.0. Not a validated standard or adopted project policy.
Basis: composition.md, authority-and-work-contract.md, production-and-milestones.md, research/initial-synthesis.md, research/risk-and-experience-synthesis.md and experiments/composition-walkthroughs.md.

## Purpose and composition
Coordinate making a video game across direction, discovery, delivery, integration, production and release. This is a composition layer, not a replacement for Game Design Method (GDM) or Software Engineering Method (SEM). Preserve both as independently usable methods. Use contracts and project-owned policy; no Method Core extraction yet. Direction, discovery, delivery, integration and production are concurrent responsibilities, not a linear pipeline.

## Facts, owners and authority
Resolve product proposition/audience/platforms/constraints and investment with product/production authority; intended player experience and design principles with game direction; rules and functional targets with game design; technical means and architecture with engineering; content creation with content owners; actual behavior with integrated build/evidence; execution state with the designated operational owner. Scope and creative direction co-evolve through explicit trade-offs.
A human with applicable authority accepts consequential functional/creative targets, material investment and release. One person can hold multiple scopes; no coordinator or plugin inherits these authorities. Tool capability, project permission and decision authority remain separate. Accepted target is not effective state, funding, readiness, or quality evidence. Never promote a conversation, experiment, review or observed build into canon by default.

## Route by primary outcome
| Primary outcome | Lead method or activity | Typical result |
|---|---|---|
| New product opportunity, scope, investment | Game Development / product and production | Bounded exploration or explicit commitment/cut/defer |
| Player experience, rule or system uncertainty | Game Design / discovery | Hypothesis, experiment, evidence, disposition |
| New functional target or deliberate rebalance | Game Design / design and human approval | One authorized behavioral owner; production selects funded scope |
| Technical research, defect, architecture, software realization | SEM | Its selected Work Type, Depth, route, gates and evidence |
| Art, audio, narrative asset, level or localization production | Content delivery | Accepted brief, integrated content, applicable review and evidence |
| Playable integration and experience assessment | Integration with relevant owners | Identified build, technical/functional/experiential evidence and feedback |
| Milestone, release, support or sunset | Game Development / production | Decision at defined quality/capacity/platform criteria |
| Method or governance change | Relevant policy owner | Proposed change, impact, applicable authority and integration |

Mixed work can link supporting work with a distinct outcome or authority. Do not copy one Work State into several tools or create child tickets for every activity. SEM governs software Work States; design uses GDM candidate routes. For content-only delivery use brief -> acceptance where required -> preparation -> creation/integration -> review/evidence -> closure, with reversible iteration. Project operational owner records state. Product phases and milestones are different axes; a milestone may remain unaccepted even when its individual works are Done. Record stopped/deferred disposition; not delivered. Depth is Quick, Standard or Complex based on uncertainty, impact, risk, reversibility and cost; formal records are conditional.

## Composition and context
Resolve the adopting project's method versions and bindings, vision, scope, relevant targets, existing behavior, constraints, operational ownership, build evidence and decision authority. Project-specific technology, workflow, planning and artifact conventions stay project-owned. If context is missing or conflicting, surface it; permit bounded exploration with labeled assumptions but block claims requiring absent authority.
Functional handoff: one source/revision, human acceptance where required, behavior, rules, invariants, edge cases, dependencies, constraints, acceptance criteria, residual uncertainty and funded scope. If it satisfies SEM's Functional Specification contract, reuse the owner; do not create a second specification or approval. A prototype may be disposable. Retention for production requires explicit scope and applicable engineering checks.
Use SEM's authoritative adopted revision for detailed software classification, readiness, architecture, review and validation. No invented alternate SEM rules. If not available, identify handoff and missing method context; do not claim engineering Ready. Route non-game software directly to SEM without requiring game metadata.

## Production and milestones
Regularly inspect the integrated playable result, dependencies, observed throughput/capacity, risks and scope. Prioritize a bounded next outcome. Each significant risk has an owner, mitigation or explicit acceptance and revisit trigger. Adjust scope, funding, schedule or direction explicitly rather than hiding changes or assuming overtime. Distinguish engine progress from game progress; independent technical investment can be justified separately.
Select milestone evidence according to the decision: concept funds discovery; gameplay prototype tests core interaction; integrated prototype tests combined experience; vertical slice tests representative experience AND a repeatable production path; production milestone tests progress and forecast; release candidate tests a specific build; release readiness covers product authority, platform requirements, honest store promises, recovery/support; post-release review informs ongoing support or sunset. These are optional types, not mandatory stages.
Quality dimensions: experience/coherence, functional/systemic, art/audio/content, UX/accessibility, technical, production feasibility, product/release. Define project-specific quality floors; no universal numeric score. A blocker cannot be averaged away. Review and validation are separate from creative/investment acceptance.

## Feedback and closure
A mismatch with accepted behavior routes to defect/correction. Correct behavior with disappointing play routes to design investigation or proposed rule change. Infeasibility or over-budget scope routes to the relevant design, product and technical owners; content issues route to content owners. Evidence insufficient -> additional research or authorized bounded uncertainty. A passed technical test is not a playtest. AI cannot invent players, tests, builds, approvals, or release results.
Before closing work check scope, applicable reviews, evidence and owner synchronization. Before accepting a milestone check integrated evidence, residual risk and decision authority. The coordinator can summarize and propose next action, not silently approve.

## Minimum useful records
Use existing project work notes/issues when sufficient: identity, intended outcome, primary route/depth, authoritative links, applicable authority, next decision or evidence, blockers and disposition. Create separate records only for material risk, consequential decision rationale, functional/technical design when triggered, evidence, production coordination or release acceptance. A short one-person project note may combine scopes. No fixed Scrum, universal roles, mandatory document tree or release phase model.

## Practical output
Identify primary outcome, responsible discipline/method, authority, scope, dependencies, decision/evidence needed, and next valid action. Distinguish user-approved policy from this pilot. For exploratory questions answer usefully without a governance ceremony. Do not change project governance or deploy a release without the proper explicit permission.
