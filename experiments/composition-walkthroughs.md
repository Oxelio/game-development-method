# Initial composition walkthroughs
Status: synthetic desk evaluation | 2026-12-27
No participants, playable builds, measurements or real approvals. Examples are invented and generic. This is a reasoning test, not a playtest or field validation.

## Procedure
Compare A (independent methods with local integration), B (composition via contracts), C (shared generic core) against the same seven scenarios. Check single authority, optional software dependency, separation of learning and production, feedback routing, proportionality and explicit missing evidence. Qualitative assessments only; no numerical score.

| Scenario | Candidate route / expected resolution | Conflict or cost exposed |
|---|---|---|
| Tabletop bluffing rule is unclear | GDM discovery, paper trial, compare observations to intended tension, revise or abandon, owner accepts rule. | SEM should not be required. C is problematic if core imports software-specific states or artifacts. |
| Two-day jam tests a movement feel | One bounded prototype and quick observation, record the decision in the work item, budget a playable release and cut extras. | B must not demand a separate formal specification, risk register, role handoff document or milestone file for each experiment. |
| Digital feature with authorized rule | One game functional owner supplies SEM-required behavior, edges and acceptance, human approval recorded once; engineering prepares, implements and verifies; later experiential evaluation. | A needs custom mapping for every adopting project; B offers an explicit adapter; C helps only if shared semantics are proven. |
| Systemic economy rebalancing | Approved rule matches software; observation reveals dominant exploit not prohibited by the rule. GDM proposes change with systemic consequence analysis; production evaluates scope; SEM delivers only after authority. | Not a defect unless an existing requirement is violated. A test pass does not prove a good economy. |
| Content-only audio cue | Direction defines perceptual purpose, content owner creates audio and integrates; test audibility and accessibility in build. If code/input routing changes, link SEM Work. | Do not manufacture a Technical Design for asset-only work; keep evidence of integrated experience. |
| Engine maintenance outside game project | SEM technical change route, verification against existing contracts. No GDM/GDev requirement. | C must preserve SEM independence and not impose player-facing metadata. |
| Agent finds contradictory rule owners | Context is conflicted; identify subject, owner and versions, surface ambiguity, do not approve or implement unapproved behavior. | B must carry authority and revision information, not just forward text. A relies on project policy; C alone cannot resolve owner ambiguity. |

## Variant tests
- A failed playtest can close discovery with a negative conclusion; it cannot close an unfulfilled production feature as delivered.
- A successful prototype can be thrown away; reuse requires evidence for production suitability.
- A designer and producer may be one human; creative approval and capacity commitment remain distinct decisions.
- A released game's urgent crash fix can use SEM Quick if expected behavior and deployment risk permit; a release decision remains product/operations policy.

## Comparison
A is viable for a single project willing to maintain its own mapping; duplication and drift become risks across several projects. B is the leading experiment because it preserves independent methods and makes cross-discipline mappings explicit. C has plausible benefits for generic concepts but no demonstrated need for an additional dependency or migration yet. B still needs executable templates/examples, actual game cases and a minimal composition mechanism.

## Findings
F1: The functional handoff needs semantic compatibility, not a second specification.
F2: Discovery and software research can nest without a forced second state machine.
F3: Quality gates need explicit scope; functional compliance and experiential judgment differ.
F4: Product investment and release authority must remain separate from work-state completion.
F5: Work depth should depend on risk/uncertainty, not team size alone.
F6: A content-only route exposes the need for integration and quality criteria without engineering paperwork.
F7: A shared core is not ruled out; defer extraction until repeated independent adoption reveals stable shared semantics.

## Next experiment
Use actual low-cost tabletop/digital prototypes and independent participants, collect time/effort, decision quality and friction. Compare with a baseline process. Test actual plugin routing separately. No architecture decision is accepted by this exercise.
