# Spec — W11 Phase II learner-ready sprint (execution specs G1–G7)
Version 1.0 · 2026-12-03 · Status: APPROVED (Ruby GO, 2026-12-03) → IN_EXECUTION · Plan: `docs/2026-12-03_phase2_engineering_plan.md`
Code: `homeostasis w11-learner-ready` (from `f0974f1`), package `experiments/w11/p2/hh2/`, configs `experiments/w11/p2/configs/`, scripts `experiments/w11/p2/*.py`, tests `tests/test_p2_*.py`. Outputs: heavy artifacts under `experiments/w11/p2/runs/` in the app repo worktree (gitignored if large) with manifests; receipts/figures in `weeks/W11_*/experiments/P2/`.
Allowed: additive code in the new package + scripts + tests; runtime (process-scoped) patches documented like G0 P1/P2. Prohibited: editing frozen G1/E0/E1–E4 code paths used by frozen evidence, pinned upstream repos, paid APIs, new dependencies, seeds ≥ 1000.

## Mentor Lens pre-check (≤ 8 lines)
1 General case: ≥ 2 active objects/activity, 4 households, 2 programs, 2 envs — assumptions listed in plan §6. 2 Provenance: policy/belief read PublicHistory only; tokens + import tests. 3 Reconstruct-and-simulate: new runs use privileged planning (labelled); `w11-sg-loop` stays the sensor-derived reference (GIF 06). 4 Patch vs mechanism: consequences derive from program requirements + world state (no scripted reactions to robot labels). 5 Minimal info: reference accumulator = counts, not a model. 6 Causal: matched exogenous intentions per (household, episode seed); Never reference same horizon. 7 Relevance: substrate for a WHEN/WHERE learner; no learning claim. 8 One sentence per mechanism in each receipt.

## G1-A PrplLab3D capability audit (time box 2 h)
Transitions × dev seeds {100,101,102}: T1 floor→counter (upstream models, targeted goal, other cube present); T2 floor→counter-LEFT vs -RIGHT (place x-offset sub-ranges via application-side controller subclass); T3 counter→counter (state-access setup on the counter; upstream models: is the goal already "true"? then application-side `CounterPick` operator with `OnFixture` precondition reusing the upstream pick controller); T4 counter→floor (expected unsupported: no floor place controller). Per attempt record: source, destination, goal representation correct?, plan found, grasped object (sim truth), final placement (region classifier), non-target displacement, full-MOVE (incl. retreat) result, reverted steps/collisions, failure category. Goal flag alone ≠ success. **Accept:** capability table + decision for the slice.

## G1-B Standard renderer
`hh2/render.py`: W03 layout (900×560 scene, 500 px panel, 190 px timeline, BG/ACTIVE/SUSPENDED/RESUMED/COMPLETE colours), trace-driven panel: clock, activity + step, resident action, objects (semantic proxy labels) + placements + commitment (evaluator annotation, marked), robot decision + execution status, observation/planning tier, counters; timeline per activity + robot markers; phase holds. **Accept:** one GIF with a visible resident from a reproduced frozen G1 rollout (recorded code/config) + 3 inspected frames.

## G2 Human Activity Engine v2 (+ G4 time model)
Primitives: navigate, inspect, retrieve(take), carry/hold, use, put_down/park, suspend, resume, clear, put_back, relocate, complete/abandon. Programs: Reading (book + mug; variants finish / park-pause / leave-for-mug / resume / search-if-moved / put-back) and Interrupted Cooking (spice + bowl; future A needs spice again; future B needs a clear prep region by footprint; bowl needed in both). **Accept:** G2 list of the GO message (both programs through shared primitives; 2 objects; clear region gates progress; world differences → different reactions; Never completes; matched WAIT/MOVE helpful/harmful/neutral; completion/abandon logged; private-boundary tests; demos from actual execution).

## G3 Households, EpisodeSeries, reference accumulator
4 households = timing habit {A: short pauses, often resumes; B: long pauses, often abandons/finishes} × placement {A, B} (Θ_h sets differ); identical public initial state; per-episode stochastic onsets/durations/futures; ≥ 3–5 episodes; `BeliefStore` keyed by household; isolation + reproducibility tests; reference accumulator (WHERE counts from observed non-robot resting destinations; WHEN return-gap counts) changes a later baseline decision. **Accept:** G3 list of the GO message; timeline + belief-update figure.

## G4 Effort / Burden meter
C_H (eq. 1) = Σ non-overlapping find/retrieve/clear/recover intervals; ΔE_H (eq. 2) vs `Never` (passive-robot reference, same intentions and horizon); D_h (eq. 5) with g_t(o) = 1 iff o is not held and not required by an unfinished activity (private activity state, independent of robot actions); Θ_h(o, c_t) sets with context; M_h (eq. 4) exact piecewise-constant integral / T. Self-cleanup put-back time reported separately (not in eq. 1). Completion/abandon diagnostics alongside; A4-analogue alongside; canonical A4 evaluator untouched. Hand-computed tests (12 listed in the GO message). Small TimeModel sensitivity.

## G5 Embodied integration
Shelf3D+ (`KinematicShelf3D-o3`: 2 activity objects + 1 static distractor): resident through `ShelfWorld` (guarded writes), robot MOVE via `execute_move` (privileged planning), observer visibility-filtered; ≥ 1 complete Reading and ≥ 1 complete Cooking closed loop, multiple MOVEs, object-specific consequences, meter on embodied traces. PrplLab3D slice per G1-A decision or labelled fallback.

## G6 Verification + demos; G7 dossier
Tests (unit/integration/regression incl. `tests/test_g1_household.py`, E0 compat), leakage + reserved-seed tests; GIFs 01–06, figures 1–8 per GO §12; evidence dossier + slide-ready content per GO §13. Every asset: config, seed, code SHA, tier, source trace.

## Stop / rollback
GO §18–19. Commit+push spec/config before batches; verified milestones every 20–40 min. Never edit a running batch's code (worktree per batch if needed).
