# STATE as of 2026-12-01 end (local EST; = 12-02 CST) — W11 G0 EXECUTED, awaiting Ruby's scientific review; G1 not started
## Canonical formulation (unchanged)
**Q:** when and where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only; outcome vector (SR_G, Mess, AccessFailures, Moves); no approved scalar. Latest: W06 `docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md`.
**W11 framing (approved):** "Closing the Human Loop: From Manipulation to Assistance" — under what observable information conditions can an autonomous robot decide when / where / whether to intervene so that it actually helps the resident?
**Meeting:** Mon 2026-12-07 ~22:30 CST (Tom, Yixuan). Last meeting 2026-11-23.
## W11 plan (approved D1–D8, 2026-12-01)
Shelf3D+ primary, W09 frozen reference; scripted visible resident; four scenario families; turn-based ticks (15 household-min); three worlds / three observer modes; reaction interface; E0 validity + E1 information ablation primary. Files: `weeks/W11_2026-12-07_closing-the-human-loop/{docs/detailed_plan.md (v1.0.1), plan.md}`. Gates: G0 Wed · G1 Thu vertical slice · G2 Fri E0 · G3 Sat E1 · G4 Sun freeze · G5 Mon deck.
## G0 result [verified, privileged feasibility diagnostic, dev seeds 0–2, $0] — `weeks/W11_*/experiments/G0/REPORT.md`
- Selective MOVE of a named cube with others present: 9/9 strict (W09 MC window), non-target 0.0 mm / 0.0°; o3 too.
- Destinations: L3 3/3, L4 3/3, L2 2/3; L1 and floor placement unsupported. Robot picks from the floor only (G0.5 FAIL) → layer→layer and shelf→desk WHERE = abstract tier.
- Consecutive MOVEs in one env: OK with a new planner per MOVE; state continuity exact; env terminates only when all cubes are up.
- New failure mode: post-release lift collides with the just-placed cube (full-MOVE strict 0/9 at L3, L4 3/3); W09 never executed this phase.
- Human proxy (humanoid ×0.25): visible in 9/64 scan views (wrist lookup), non-colliding, base camera floor-only. PrplLab3D-o1 plan + goal in 6 s.
- Code: runtime patches P1 (layer-parameterised place, incl. D1), P2 (per-object goal) in `experiments/w11/g0/`; adapter accepts Shelf3D-oN; S1 dev regression 15/15 byte-identical pre/post; rerun 34/34 identical.
## Open (Ruby decides)
1. Primary strict window (proposal: W09-comparable window primary, retreat reverts reported separately; no G1 patch).
2. Shelf3D+ scope block in REPORT (o2 primary; robot floor→{L3, L4}, L2 flagged; resident put-down on floor DESK via resident executor only).
3. G1 constraints: per-tick human observation needs wrist lookup views (~25 s per full D6r2 scan); resident must stay out of the robot path (proxy non-colliding); identical-texture cube variant for H5.
4. W11 paid-API cap (proposal $10; W09 spent $5.672). Human-proxy detectability by Gemini/OWLv2 [missing evidence].
## Code / env (prpl-ws-0)
`code/homeostasis w11-human-loop @ e16a42c` (from `w09-final @ 55dfc58`; eval frozen `104d607`), `homeostasis_s2 @ d30fa12`, `kindergarden @ 3f57bb6`, `kinder-baselines @ 0c13d8b`, `tiptop @ d8f5afd`, all clean. Read-only `code/homeostasis-at-home-backup experiment-w @ d751a9c`. venv py3.11; pixi for cuTAMP/detection; keys in `~/.secrets`.
## Evidence base (W09, verified; details in W09 README + `experiments/F/REPORT.md`)
P3 perceived 10/10 = privileged 10/10; ~4.5 mm one-sided place window; GDR 30/70 → 65–66/70 strict; KinDER vs cuTAMP+GDR0 matched 10/10 vs 9/10 (priv.). Exp W (W06): Wait60 94.1/84.5/84.0 % vs privileged 99.9/99.7/99.8 %, losses PREEMPTED; configs `code/homeostasis-at-home-backup/configs/experiment_w/r{0,1,2}.toml`.
## Next step
Ruby: scientific review of G0 evidence → decisions 1–3 → `/spec g1-vertical-slice` (first embodied human loop).
## Pointers
W11 README; G0 REPORT / ledger / PATCHES; `CONTEXT/MENTOR_LENS.md` (v1.0.1); `CONTEXT/ARCHITECTURE.md` §W11; `CONTEXT/WORKFLOW.md`.
