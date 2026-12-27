# Production and integration activity contracts

Status: experimental 0.2.0; candidate decision boundaries, not a mandatory pipeline.

A record supports a decision. Reuse an existing work note, tracker, milestone, brief or owner where sufficient. No separate document per responsibility.

| Responsibility | Establish when needed |
|---|---|
| Product scope | Audience/outcome, included scope/non-goals, constraints, assumptions, acceptance and authority |
| Discovery investment | Question, cost/time bound, owner, evidence and stop/revisit trigger |
| Production commitment | Authorized scope/target references, priority, capacity assumptions, constraints, accountable decision, exclusions |
| Work tracking | Identity, primary outcome, owner, route/depth as needed, dependencies, state/disposition and links |
| Material risk | Impact, owner, evidence/assumptions, mitigation or explicit acceptance, review trigger |
| Milestone definition | Purpose, representative scope/exclusions, required evidence/quality floors, dependencies/capacity and authority |
| Milestone review | Build/data/rule revisions, criteria and actual evidence, untested aspects, residual risk and decision |
| Content brief | Intent, authorized behavior bounds, output/integration scope, review and evidence |
| Release acceptance | Identified build/platform/audience, applicable quality/distribution requirements, residual risk, support/recovery and actual authority |
| Post-release review | Operational evidence, feedback/incidents, outstanding commitments, capacity and decision |

## Decision boundaries

| Boundary | Before crossing | Result |
|---|---|---|
| Start discovery | Question, intent, constraints and applicable spend/risk permission | Bounded experiment, not production |
| Propose target | Behavior, interactions and open choices sufficiently understood | Candidate ready for review |
| Accept target | Resolved authority, applicable criteria and evidence or authorized uncertainty | Accepted target, not effective behavior or commitment |
| Commit delivery | Explicit resources, scope, dependencies, risks, authorized target or conditional commitment | Commitment with conditions |
| Start committed software | Applicable SEM Readiness Gate, project authority and commitment conditions satisfied | Engineering Work may proceed |
| Start committed content | Accepted brief, authorized behavior bounds, integration and validation expectations | Content delivery; reroute functional/software changes |
| Close scoped work | Applicable review/evidence, owner synchronization, disposition | Work concluded in its scope |
| Accept milestone | Representative integrated evidence, residual risks, quality/capacity criteria | Human continuation/revision/stop/defer/accept decision |
| Release | Applicable release policy, build/evidence, permission and authority | Authorized release; execution evidence separate |

A conditional commitment may fund discovery or preparation before acceptance, but does not bypass approval for committed realization. A target may be accepted while unfunded. A handoff references work identity, target/revision, approval and commitment evidence, intended outcome, constraints/dependencies, validation expectations, uncertainty, blockers and destination. Reuse the functional owner when it meets adopted SEM requirements.

## Milestones and quality

Optional milestone types: concept (discovery investment), gameplay prototype (core interaction), integrated prototype (combined experience), vertical slice (representative experience AND repeatable production path), production milestone (progress/forecast), release candidate (specific build), release readiness (policy/platform/support), post-release review (future commitment). Not mandatory stages.

For a vertical slice record actual effort for a repeat unit, dependencies, bottlenecks, quality and unrepresentative shortcuts. Without repeatability/capacity evidence, production scalability is unknown. A game jam may use one smaller playable goal and explicit exclusions.

Define applicable quality floors and evidence according to affected dimensions and regressions: experience/coherence, functional/systemic, art/audio/content, UX/accessibility, technical, feasibility, release. Never average away a blocker. A localized hotfix need not trigger a full new playtest; justify scoped evidence while preserving applicable floors, operational risks and release authority. Paper games need no engineering or digital platform gate unless relevant.

## Feedback

Route semantic effects to owners: rule or quality violation -> correction; unmet experience without requirement violation -> design; cost/scope -> explicit production/design trade-off; technical feasibility -> engineering with escalation if rules change. A review or completed software Work does not imply milestone/release acceptance. Record actual integrated evidence and owner synchronization. No invented measurements or universal scoring.
