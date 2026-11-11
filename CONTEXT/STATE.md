# STATE as of 2026-11-11 (W08 Foundation F0-F3 complete)

## Canonical formulation (unchanged)
Q: when should a household robot intervene (WAIT / MOVE one object to legal placement) to maintain hidden household-specific preferred placements theta without disrupting resident's unfinished activities? Robot sees only public history H_t; PARKED/RELEASED, commitments, future needs hidden. Outcomes = vector (SR_G, Mess, AccessFailures, Moves), no approved scalar. Latest: weeks/W06_*/docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md
- Unresolved: where the WHEN/WHERE layer lives; b1 (perception into unchanged planner) vs b2 (uncertainty into decisions); 4-vector vs ONE cost metric (Greg); Kitchen vs Entryway. W07 human-effort / preference-burden metrics are PROPOSED, not approved.

## Verified findings (W06; synthetic, not real-user evidence)
- [verified] Exp W v2: Wait60 SR 94.1/84.5/84.0% vs privileged release-aware 99.9/99.7/99.8%; loss = PREEMPTED 270/743/773
- [verified] Pure Agent 100-case probe: 98 valid, $1.3633; PublicGap75 SR < Wait60 (one weak rule, not proof of no public signal)
- [hypothesis] Public history carries calibrated info enabling better-than-fixed-wait intervention (untested)

## Engineering evidence (W07; one seed, not scientific validation)
- [verified] E0-A static audit: SESAME fully-observed, planner input = privileged ObjectCentricState, no camera->state path, no human/preference model (kinder 3f57bb6, kinder-baselines 0c13d8b, bilevel_planning 0.1.4)
- [verified] E0-B: kinder/KinematicShelf3D-o1-v0 runs locally, outcome A, planning 41.6s/60s, 210 steps; no source modified. Says nothing on PrplLab3D, perception, WHEN/WHERE

## W08 Foundation (complete as of 2026-11-11)
- [verified] F0: PR-F1 diff archived as patches in sessions/; final_uncommitted.patch sha256 matches git diff 3f57bb6..6408482; patches tracked in workspace git (commit 973b6b2). Note: working_diff_backup.patch sha256 does NOT match git diff 3f57bb6..ba37c7f — origin unknown, preserve until clarified.
- [verified] F1: Engineering Architecture v0 approved by Ruby (direction decision 2026-11-11). Ownership: homeostasis repo = application code; kindergarden/kinder-baselines = read-only pinned deps; bilevel_planning = PyPI pin.
- [verified] F2: code/kindergarden @ 3f57bb6 clean (full clone, 0 dirty files); code/kinder-baselines @ 0c13d8b clean; ZhangJingru-Ruby/homeostasis private repo created and pushed (445ab10).
- [verified] F3: homeostasis skeleton (pyproject.toml, src/homeostasis/{core/types.py,adapters,perception}, experiments/w08/run.py, tests/test_smoke.py); uv venv; 4/4 smoke tests pass (source path, ObservedFrame, SceneEstimate, bilevel_planning==0.1.4).

## W08 direction (weekly priority approved by Ruby 2026-11-11)
- Primary: perception-first. Camera observations -> estimated scene -> existing TAMP -> manipulation. Checklist: docs/plan.md; detail: docs/2026-11-11_W08_perception_first_working_plan.md
- Option B (human embodiment / conditional human consequences) is OPTIONAL, only after A evidence; no human-benefit claims
- Official KinDER, kinder-baselines, bilevel_planning reused with narrow integration checks; no new full readiness audit
- Engineering Architecture v0: APPROVED. New homeostasis repo: CREATED (ZhangJingru-Ruby/homeostasis, private)
- Dates: W07 meeting = 2026-11-09 23:25 CST per recording header [verified]; W08 meeting 2026-11-16 still ASSUMED

## PR-F1 (PAUSED)
- [verified 2026-11-11] patches archived in sessions/; kindergarden-homeostasis-backup.zip preserved in code/backup/
- [missing evidence] working_diff_backup.patch origin unclear (sha256 mismatch vs ba37c7f); do not delete ba37c7f until clarified

## Blockers
- (as of 11-08) pro6000 unreachable; server-only commits ebf0709f, 64263de8 missing

## Next steps
- E0: reuse W07 baseline evidence; run narrow import/HEAD/source-path check in new homeostasis venv against pinned deps
- E1: capture actual camera frame(s) with provenance from KinematicShelf3D-o1-v0
- Then E2–E5 per docs/plan.md

## Pointers
- W08: weeks/W08_2026-11-16_from-privileged-state-to-robot-perception/ (README.md, docs/, sessions/)
- W07: weeks/W07_2026-11-09_from-tidying-to-helping/ (meeting/20261110_meeting.txt, docs/plan.md, experiments/E0B/)
- Code: homeostasis 445ab10 (ZhangJingru-Ruby/homeostasis, private); kindergarden 3f57bb6 (code/kindergarden); kinder-baselines 0c13d8b (code/kinder-baselines)
