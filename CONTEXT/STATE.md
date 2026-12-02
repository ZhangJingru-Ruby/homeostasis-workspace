# STATE as of 2026-12-02 ~09:00 EST — W11 overnight sprint (Ruby's delegation) done through E1/E2/E3, A4/A5/A6, RECON; awaiting Ruby's review
## Canonical formulation (unchanged)
**Q:** when and where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only. Outcome vector: SR_G, Mess, AccessFailures, Moves; no approved scalar. Latest: W06 `docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md`.
**W11 framing:** "Closing the Human Loop: From Manipulation to Assistance". **Meeting:** Mon 2026-12-07 ~22:30 CST (Tom, Yixuan).
## Where we are (all $0; dev + held-out seeds 10–19 used once by E1 after its freeze)
- **Delegation record:** `weeks/W11_*/sessions/2026-12-02_overnight-sprint.md` and `2026-12-02_overnight-final-report.md`. Every choice there is **delegated, not approved**: Ruby must review the freeze, the distribution, H4 and the E1 protocol.
- **E0 frozen** (`w11-e0-frozen = 14dd32f`): leakage 0, real A4 evaluate() 1794/1794, T-repro 59/59; H4 initialization swap as predicted; DESIGN addendum v1.1 (errata). **Unaware: 0/176 probe timings Pareto-help** (a MOVE removes the carry, adds a search). Witnessed: helpful and harmful timings coexist.
- **E1 held-out** (1300 runs, `E1/REPORT.md`): human history removes **all** premature MOVEs in visible pauses (AF −1.0/case) at a Mess cost (linger +2.2/case). Nothing gained where commitment is hidden. **Clock confound:** scripted onsets at t0. Privileged residual.
- **E3:** awareness flips consequences; harm requires a future resumption. **E2:** put-back events carry θ; initialization does not (abstract sweep caveat: fixed θ-rest).
- **A5 Stage 3:** `sg_human` = vf on 54/54 nominal; occlusion → the policy reads "unseen" as "absent" (9/9 premature).
- **A6:** 1 pose/tick + glance: 7/46 stale MOVEs correctly cancelled.
- **A4:** ambiguity sets for lookalikes after unwatched intervals (vs 12 confident errors); adjacent objects = silent miss.
- **RECON:** one MOVE planned in the perceived world = privileged 10/10 (one perception sample). In-loop: 30/30 full-MOVE; reconstruction refused 54/84 when the resident stands next to the object (confound: acts as a presence gate). **`sg_full+recon`** (human + objects + planning from robot sensors): 18/18 outcomes = the sg_human tier, 15/15 full-MOVE.
## Next steps (in order)
1. Ruby: review the delegated decisions (final report §Decisions): E0 freeze + stop-condition reading, H4 / `e0_dev_v2`, `e1_eval_v1`, E1 analysis choices, B5 + S-Two-Object deferral.
2. Deck: `slides/2026-12-02_deck_draft_walkthrough.md` → .pptx (Ruby). Figures in `slides/figures/` and `experiments/*/viz/`.
3. Open science questions: wider or unbounded onset distributions (residual clock information); policies that treat `unobserved` as unknown; informing the resident (awareness as a robot action); S-Two-Object spec; layout-dependent execution (seeds 19 / 25).
## Known confounders / limits
- One active object; 3 zones; L4 the only embodied WHERE; deterministic scripted resident; memory-first search rule (drives +1 search).
- Main runs: objects vf (privileged gating + identity), planning privileged; sensor-grounded loop only on 9 dev cases, Unaware.
- Execution is layout-dependent: env seed 19 retreat reverts (placement kept); env seed 25 `collision_reverted` (87/1003 onset MOVEs, placement lost).
- E1 v1.1 onset control (fresh seeds 20–29): clock artefact partially supported; the human-history result replicates.
## Code / env (prpl-ws-0)
- `code/homeostasis`: `w11-e0` (= tag `w11-e0-frozen`); `w11-integration` (E0 + A5 + A4/A6/E1/E2/E3/RECON; worktree `code/homeostasis_int_worktree`); `w11-sg-loop` (in-loop recon + sg_full; worktree `code/homeostasis_dev_worktree`). All pushed; final `w11-integration @ f0974f1`, freeze tag `w11-overnight-2026-12-02 = 4faa6f0`.
- Symbolic engine `homeostasis-at-home-backup @ d751a9c` (read-only). Pinned deps unchanged.
## Pointers
W11 README; `sessions/2026-12-02_overnight-final-report.md`; `CONTEXT/MENTOR_LENS.md`; `CONTEXT/ARCHITECTURE.md` (W11 status table).
