# Game Development Method

**Status: Research / Exploration — proposed, not normative.**

An evidence-informed, adaptable method for developing games from concept through release and post-release. The goal is to improve learning, player experience, production feasibility and software quality without imposing a universal studio pipeline.

## Scope and composition

- Game Development Method (this repository): product direction, production, multidisciplinary integration, quality, risk and release decisions.
- [Game Design Method](https://github.com/Oxelio/game-design-method): game direction, player experience, rules, systems and experiential discovery/validation.
- [Software Engineering Method](https://github.com/Oxelio/software-engineering-method): software work governance, engineering preparation, implementation, review and validation.

The boundaries are hypotheses until the existing method and real use cases have been audited. A common Method Core is an option, not a commitment. The methods must be usable by humans without an AI plugin; plugins are separately versioned adapters. Each active method repository owns its editable plugin inputs; see [distribution ownership](decisions/distribution-ownership.md).

## Start here

**Current experimental release: 0.2.0.** Start with the operating model, then load the relevant project profile, context/agent or production contract. Research notes and earlier proposals supply rationale, not competing released rules.

- [Research plan](research/research-plan.md) — questions, evidence protocol and work packages.
- [Source register](research/source-register.md) — initial primary sources and limitations.
- [Architecture exploration](design/composition.md) — candidate boundaries and contracts.
- [Evaluation plan](research/evaluation-plan.md) — scenarios and evidence needed before claiming effectiveness.
- [Software Engineering Method baseline audit](research/sem-baseline-audit.md) — existing semantics, integration gaps and packaging findings.
- [Initial research synthesis](research/initial-synthesis.md) — testable hypotheses and evidence gaps.
- [Risk and player-experience synthesis](research/risk-and-experience-synthesis.md) — failure cases, production risks and player research.
- [Candidate authority and work contract](design/authority-and-work-contract.md) — boundaries, discovery, handoffs and feedback routing.
- [Production and integrated milestones](design/production-and-milestones.md) — candidate operating model and quality dimensions.
- [Composition walkthroughs](experiments/composition-walkthroughs.md) — synthetic comparison across seven scenarios.
- [Composed project profile](design/project-method-profile.md) — proposed method bindings, activity context and adoption conditions.
- [Production artifact and transition contracts](design/production-artifact-contracts.md) — proposed decision boundaries, ownership and milestone evidence.
- [Composed delivery example](examples/composed-delivery.md) — synthetic end-to-end handoff and counterexamples.
- [Context and agent contracts](design/context-and-agent-contracts.md) — proposed activity-scoped context resolution, role authority and handoff.
- [Context resolution fixtures](experiments/context-resolution-fixtures.md) — 18 candidate test cases, not independent runtime results.
- [Pilot operating model](design/pilot-method.md) — current experimental workflow contract (0.2.0).
- [Pilot plugin distribution](docs/pilot-plugin-release.md) — historical private 0.1.0 releases and verification limits.
- [Pilot plugin distribution 0.1.1](docs/pilot-plugin-release-0.1.1.md) — historical deployments, source locks and deterministic build receipts.
- [Pilot plugin distribution 0.2.0](docs/pilot-plugin-release-0.2.0.md) — current deployments, source locks, loading strategy and verification.
- [Package verification](docs/package-verification.md) — persistent regression tests, historical reproduction and CI.
- [Plugin evaluation protocol](experiments/plugin-evaluation-protocol.md) — behavior test prompts and field experiment design.
- [Assisted scenario review 0.1.0](experiments/assisted-scenario-review-0.1.0.md) — rubric-visible review and seven additional adverse variants.
- [Revision review 0.1.1](experiments/revision-review-0.1.1.md) — targeted corrections and regression fixtures.

## Governance

Do not treat research, proposed workflows or simulated tests as approved method rules. Record evidence and counterexamples, preserve the original source URLs and separate observation from inference. A human accepts normative changes. Do not copy project-specific lore or confidential data into these public repositories. No license has been selected yet.

Initial work began 2026-12-27. Experimental 0.2.0 pilots are deployed privately; 0.1.0 and 0.1.1 remain historical comparison baselines. No validated method release exists.
