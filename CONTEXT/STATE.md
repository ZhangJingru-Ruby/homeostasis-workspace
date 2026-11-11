# STATE as of 2026-11-11 (W08 context sync; docs only, no scientific or code change)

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

## W08 direction (weekly priority approved by Ruby 2026-11-11; no code/metric/science claim approved)
- Primary: perception-first. Camera observations -> estimated scene -> existing TAMP -> manipulation. Checklist: docs/plan.md; detail: docs/2026-11-11_W08_perception_first_working_plan.md
- Option B (human embodiment / conditional human consequences) is OPTIONAL, only after A evidence; no human-benefit claims
- Official KinDER, kinder-baselines, bilevel_planning reused with narrow integration checks; no new full readiness audit
- Engineering Architecture v0: PROPOSED, pending Ruby's final review (docs/engineering_architecture_v0.md). New Homeostasis system repo: planned, NOT created
- Dates: W07 meeting = 2026-11-09 23:25 CST per recording header [verified]; W08 meeting 2026-11-16 still ASSUMED

## PR-F1 (PAUSED, not submitted)
- [verified 2026-11-11] code/kindergarden-homeostasis-backup, branch prpl3d-household-support: local commit 6408482 on upstream/main 3f57bb6, tree clean, no remote branch contains it, no PR
- [verified] sha256: final_uncommitted.patch == diff 3f57bb6..6408482 (2 files); working_diff_backup.patch == diff 3f57bb6..ba37c7f (2 files). Both patches are untracked in the workspace (not on GitHub); 'uncommitted' in filename is outdated
- [missing evidence] default-compatibility and tests (spec G2-G4) of 6408482 not checked here

## Blockers
- (as of 11-08) pro6000 unreachable; server-only commits ebf0709f, 64263de8 missing. at-home uv.lock points to ../kindergarden (missing), pins 0.2.4

## Next steps
- Ruby reviews Engineering Architecture v0 (approve / revise) before any repo initialization
- Then F2/F3 per docs/plan.md; code work needs an approved spec + go

## Pointers
- W08: weeks/W08_2026-11-16_from-privileged-state-to-robot-perception/ (README.md, docs/, sessions/)
- W07: weeks/W07_2026-11-09_from-tidying-to-helping/ (meeting/20261110_meeting.txt, docs/plan.md, experiments/E0B/)
- Code: at-home main e68754b; kinder fork main 23001d4 (+ homeostasis-env-support ba37c7f)
