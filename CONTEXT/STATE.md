# STATE as of 2026-12-01 end (local EST; = 12-02 CST) — W11 G1 vertical slice EXECUTED (all acceptance PASS); next = E0 design decisions
## Canonical formulation (unchanged)
**Q:** when and where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only. Outcome vector: SR_G, Mess, AccessFailures, Moves; no approved scalar. Latest: W06 `docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md`.
**W11 framing (approved):** "Closing the Human Loop: From Manipulation to Assistance".
**Meeting:** Mon 2026-12-07 ~22:30 CST (Tom, Yixuan).
## W11 plan (approved D1–D8, 2026-12-01)
`weeks/W11_2026-12-07_closing-the-human-loop/{docs/detailed_plan.md (v1.0.1), plan.md}`. Gates: G0 ✓ · G1 ✓ (ahead of Thu) · G2 Fri E0 · G3 Sat E1 · G4 Sun freeze · G5 Mon deck.
## Verified so far (privileged diagnostics / T2; dev seeds 0–2; $0)
- **G0** `experiments/G0/REPORT.md`: selective MOVE 9/9; L4 3/3; L3 placement OK but full-MOVE retreat collision; L2 2/3; shelf-sourced pick FAIL; consecutive MOVEs OK. Review: conditional PASS.
- **G1** `experiments/G1/REPORT.md`, code `homeostasis w11-human-loop @ d6c65dd`:
  - visible 5-module scripted resident (S-Finish, S-Pause-visible, S-Pause-away) in one persistent turn-based env;
  - 2 fixed robot camera poses (0.43 s per observation, AWAY 0 px), values detected / not_detected_covered / unobserved;
  - PublicHistory → Never / Immediate / History-v0 → real targeted MOVE to L4.
  - Causal path verified: MOVE after release → cleanup unneeded (3/3); MOVE while parked → access failure + search + retrieval (9/9).
  - 19/19 rollout MOVEs completed + placement + full-MOVE; persistence after env termination 6/6; 0 robot-side state writes; history leakage 0.
  - `plan_exhausted` = normal plan completion (G0 30/30 re-annotated).
  - W09 S1 15/15 and G0 34/34 identical; pytest 198/198.
- Tiers: decision = visibility_filtered (privileged segmentation gating, NOT perception); MOVE planning privileged; sensor-grounded detection not implemented. Boundaries: `experiments/G1/BOUNDARIES.md`.
## Known confounders (from G1)
- Dev seeds 0–2 all drew c = 2, p = 4 → History-v0 = Never in S-Finish / S-Pause-visible. Not evidence about history-aware policies.
- A helpful MOVE saves the resident's transport, not the trip (robot-awareness off).
- In S-Pause-visible, a visible resident coincides with an active commitment (design cue); S-Finish-linger is missing.
## Open (Ruby decides before E0)
1. Human-effort metric: transports vs trips (vs both, reported separately).
2. E0 seed protocol: more dev seeds or stratified c / p; held-out 10–19 untouched so far.
3. E0 scenario additions: S-Finish-linger, a resident with θ ≠ L4 (corrective relocation B4), S-Two-Object / S-Away-Release scope.
4. A5 sensor-grounded human observation: $0 proxy-specific detector on saved frames first; W11 paid-API cap (proposal $10) not yet set; G1 spent $0.
## Code / env (prpl-ws-0)
- `code/homeostasis w11-human-loop @ d6c65dd`: G1 = `experiments/w11/g1/` (household package, config `g1_v1` frozen); G0 helpers `experiments/w11/g0/`; eval frozen at `104d607`.
- Pinned deps: `homeostasis_s2 @ d30fa12`, `kindergarden @ 3f57bb6`, `kinder-baselines @ 0c13d8b`, `tiptop @ d8f5afd`.
- venv py3.11; KinDER `set_state` rewrites the robot from float32 values → use the G1 guard for object writes.
## Next step
Ruby: decide Open 1–3 → `/spec e0-validity` (G2). In parallel, decide the A5 detector route.
## Pointers
W11 README; G1 REPORT / BOUNDARIES / viz; session `sessions/2026-12-01_g1-execution.md`; `CONTEXT/MENTOR_LENS.md` (v1.0.1); `CONTEXT/WORKFLOW.md`.
