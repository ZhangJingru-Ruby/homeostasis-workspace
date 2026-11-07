# W07 TODO — Chat (Ruby) × Claude (Work)

**Source:** `docs/plan.md` (work-week plan, approved as working plan 2026-11-06). This is a condensed working list, not a new plan and not an approved spec.
**Target:** Monday 2026-11-09 discussion. Meeting date assumed.
**Status rule:** metric (AHE), D2 experiment, architecture, direction = **NOT approved**. D3 E0-A read-only audit and D1 writing may proceed.

## Interface split

- **Chat (Ruby + ChatGPT):** D1 writing, scenario choice, AHE definition, D2 protocol design, counterexamples, narrative.
- **Work (Ruby + Claude Code):** E0-A read-only code audit, D2 execution after bounded spec, artifact/repro bookkeeping, `/end` indexing.
- **Boundary:** D2 execution, paid Pure Agent calls, or any TAMP solver change need a versioned `/spec` + explicit "go" first.

## Now → Saturday (11-07)

- [ ] **[Chat]** Pick provisional primary scenario (Kitchen proposed; Entryway secondary) and write the WAIT / MOVE / wrong-destination event timeline — *blocks slides 2–3*
- [ ] **[Chat]** Freeze D1 outline to the 6-part structure in plan.md §2
- [x] **[Claude]** E0-A: located the local KinDER checkouts — see "KinDER version decision" below; two distinct repos, neither is `kinder-baselines`
- [x] **[Claude]** Cloned upstream `kinder` to `code/kinder-upstream` @ **3f57bb6** (2026-10-21), shallow `--depth 1`, read-only reference
- [x] **[Claude]** E0-A: cloned `code/kinder-baselines` @ **0c13d8b** — the advisor's step (a) target
- [x] **[Claude]** E0-A: traced goal spec → state sources → planner → execution → success criteria. **Report: `docs/2026-11-07_E0A_audit_results.md`**
- [x] **[Claude]** E0-A: marked per state field: simulator-privileged / camera-recoverable / human-intent — **all planner input is simulator-privileged `ObjectCentricState`; camera-recoverable path does not exist; human-intent not modeled anywhere**
- [x] **[Claude]** Obtained external **`bilevel_planning` 0.1.4** (PyPI sdist, `code/bilevel-planning-src`) and audited the SESAME algorithm — see E0-A report section 15. Open decisions handed to Chat: `docs/2026-11-07_chat_handoff.md`
- [ ] **[Claude]** Confirm pro6000 status; if still down, write the missing-artifact list as an honest blocker (server commits eb0709f, 64263de8) — **CONFIRMED DOWN 2026-11-07 (see env findings)**
- [ ] **[Chat]** Decide whether to open the `homeostasis-env-support` PR this week or defer (see open decision below)

## Sunday (11-08)

- [ ] **[Chat]** D1 v0.1 draft (3–5 pages, under W07 `docs/`)
- [ ] **[Chat]** Draft candidate AHE accounting rules + ≥2 counterexamples where low effort ≠ helpful
- [ ] **[Chat]** Write the D2a/D2b protocol text (matched counterfactuals, controls, falsifiers) — protocol on paper even if not run
- [x] **[Claude]** Read-only audit only — no D2 execution without an approved spec
- [ ] **[Chat]** Prepare the timeline/GIF or an explicit *untested protocol* figure if measurement is not credible

## Monday (11-09)

- [x] *(not yet)* **[Chat]** Freeze claims with labels: VERIFIED / interpretation / hypothesis / not tested; assemble ~6 slides + backups
- [ ] **[Claude]** Verify artifact provenance (commit, config, seeds, output paths) for anything shown
- [ ] **[Both]** Write 3–5 crisp questions for Tom/Yixuan (real robot WHEN+WHERE; Shelf3D entry point; camera-only input)
- [ ] **[Both]** After the meeting: `/end` — rewrite STATE.md, append DECISIONS.md, update week README, commit + push

## Gaps found when re-reading Yixuan's Slack原文 (2026-11-07)

Compared against `meeting/Discussions_this_week_in_Slack.md:65-72`. plan.md §4 transcribes Yixuan's three steps accurately on intent, but three details were dropped. Do not silently patch plan.md (it is the approved working plan) — raise these as a proposed revision.

- [ ] **[Both] Gap 1 — "coding agents" step is missing.** Yixuan: *"if we find that the TAMP solver itself is the limitation, we can use **coding agents** to replace the current TAMP solver in KinDER or TipTop"*, with reference <https://agenticgentamp.github.io/>. plan.md §4 E0-C keeps the gate ("do not replace until it is the bottleneck") but drops *what to replace it with* and the reference. This is the only engineering direction demonstrable this week **without server access**.
- [ ] **[Both] Gap 2 — π rotation is a prerequisite, not an option.** Yixuan: *"you can **start by** having the robot rotate its base by π ... **Then**, use TipTop's perception tools to build a map."* plan.md folds π and TiPToP into one bullet as parallel options.
- [ ] **[Both] Gap 3 — evaluate TAMP in KinDER *and* TipTop.** Yixuan: *"evaluate how well the TAMP planners **in KinDER and TipTop** perform."* TipTop ships its own planner = a free comparison arm that separates "perception is the bottleneck" from "planner is the bottleneck". plan.md only names KinDER. Low-cost, high-value on Monday's slide 5/6.
- [ ] **[Chat]** Decide: propose a plan.md §4 revision for these three gaps, or carry them verbally into Monday?

## Truthfulness gate (check before showing anything)

- [ ] No claim that a rendering proves latent-preference learning
- [ ] No claim that oracle-state task success implies deployment readiness
- [ ] No Exp W numbers presented as measured human effort
- [ ] No latent intent / PARKED–RELEASED leakage into a deployable input
- [ ] If a tier is not reachable, downgrade the tier, not the honesty

## E0-A done — what it changes (2026-11-07)

Full report: `docs/2026-11-07_E0A_audit_results.md`. Headlines and their consequences:

- **[verified] Yixuan's step (a) connects.** Both `kinder/KinematicShelf3D-o1-v0` and `kinder/PrplLab3D-o1-v0` have bilevel planner models + env configs, and `tests/env_models/geom3d/test_shelf3d.py:225` runs a full `BilevelPlanningAgent`. My earlier 2D-only worry was wrong.
- **[verified] The search is NOT in `kinder-baselines`.** It is in the external `bilevel_planning>=0.1.4` ("Sesame") library, **not yet cloned**. Reading "how TAMP works" needs that second repo.
- **[verified] Step (b) is a void, not a gap.** Zero TiPToP / CLIP / DINO / SAM / segmentation / pose-estimation / point-cloud code. Planner input is only simulator-privileged `ObjectCentricState`. `kinematic3d` does not even implement `reset_with_images`/`step_with_images` (dynamic3d only).
- **[verified] No human / resident / preference model anywhere.** Only `human` hits are a physical limb in `pddlstream/limbrepositioning3d`. `homeostasis` appears nowhere.
- **[verified] WHERE is not a decision variable.** shelf3d place skill samples only `PLACE_X_OFFSET_BOUNDS=(-0.15,0.15)`, `PLACE_Y_OFFSET_BOUNDS=(-0.05,0.1)` on a fixture. **[hypothesis]** Our contribution may be exactly to make placement a decision inferred from public history — must be checked against the W06 A4 formulation before it is claimed.
- **[verified] Base rotation works at env level but skills cap it at ±45°.** "Rotate π" needs env-level actions, bypassing the skill layer. Bounded, concrete task.
- **[verified] Two stale-doc traps:** `docs/envs/Shelf3D.md` ids wrong; `README_TIDYBOT_SKILLS.md` describes classes that do not exist at 0c13d8b.
- **[verified] TAMP path is CPU-only, no GPU / server / paid API.** Local runnability is blocked only by our machine's missing sim stack.
- **[verified] Reusable harness:** `experiments/run_experiment.py` (Hydra, env-agnostic, already wired to 3D configs, writes `results.csv`). Evaluates plan success/time — **not** placement quality or preference.

**Consequences to decide:**

- [ ] **[Chat]** Monday slide 5 now has real content: "what runs", "what the baseline cheats with", "where partial-view sensing would enter". Confirm it is framed as a readiness report, not a capability demo — **nothing was executed.**
- [ ] **[Chat]** Does the "WHERE is not a decision variable" finding (§3.3) become a *claim* on Monday, or stays a labeled hypothesis? I recommend hypothesis until checked against W06 A4.
- [ ] **[Chat]** Consider whether `kinder-pddlstream-planning` and its `limbrepositioning3d` human model deserve a slide-6 mention as the only existing human-adjacent code in the ecosystem.

## Environment findings (2026-11-07, all verified by direct inspection)

- **pro6000 still unreachable** — `ssh prpl-pro6000` → `connect to host 10.249.9.193 port 22: Operation timed out`. Server-only artifacts (eb0709f, 64263de8) remain unavailable. Local-first is the only path this week.
- **Local Mac has no simulation stack.** System python is `/usr/bin/python3` = **3.9.6**; no conda; **no** kindergarden / pybullet / mujoco / torch installed.
- **Toolchain is `uv`** (`/opt/homebrew/bin/uv`), cpython **3.11.15** already present. at-home repo requires `>=3.11`.
- **[verified] Blocker — path mismatch breaks `uv sync`.** `homeostasis-at-home-backup/pyproject.toml` and `uv.lock:759,1021` declare `kindergarden = { path = "../kindergarden", editable = true }`, but the actual directory is `kindergarden-homeostasis-backup`. `../kindergarden` does not exist. Installing the `kinder` extra will fail as-is.
- **[verified] Third version divergence:** `uv.lock` pins kindergarden **0.2.4**; our upstream clone is **0.2.5**; our fork main is dated 2026-08-21. The lock file is now a fourth "version of KinDER" in the picture.
- **Consequence for "try perception locally":** running actual rendering / camera capture needs a real env build (pybullet-arm64 + mujoco on Apple Silicon). Reading code and designing the perception front-end needs nothing. Decide which one "local first" means.
- [ ] **[Claude]** Decide resolution for the `../kindergarden` path mismatch: symlink, rename the checkout, or edit `[tool.uv.sources]`. **Do not rename the repo** — STATE.md and multiple docs reference `kindergarden-homeostasis-backup`. Lightweight symlink is the reversible option; needs Ruby's call since it touches repo layout.
- [ ] **[Claude]** If env build is approved: create a uv venv and install `--extra kinder` to see whether pybullet/mujoco actually build on this machine. Report real errors, do not paper over them.

## KinDER version decision (settled 2026-11-07, Ruby)

Three different things were being called "KinDER"; they must not be conflated:

| What | Where | Version | Role |
| --- | --- | --- | --- |
| `kinder` env library (our fork) | `code/kindergarden-homeostasis-backup` | main @ **23001d4** (2026-08-21) | trains/holds the fork; **lagging upstream by ~2 months** |
| `homeostasis-env-support` branch | same repo, unmerged | **ba37c7f** (+393 lines in `prpl3d.py`, +155 test lines) | **required** for our `homeostasis` code to import |
| upstream `kinder` | `code/kinder-upstream` (new clone) | main @ **3f57bb6** (2026-10-21) | E0-A audit baseline; **contains no planner code** |
| `kinder-baselines` (bilevel planning) | `code/kinder-baselines` (cloned 2026-11-07) | main @ **0c13d8b** (2026-10-21) | advisor's step (a); **the actual planner** |
| at-home lock pin | `homeostasis-at-home-backup/uv.lock` | kindergarden **0.2.4** | fourth divergence point |

**[verified]** `kinder-upstream` @ 3f57bb6 contains **no TAMP / bilevel / PDDL / search-based planner code**. `find` for `*planner*`/`*bilevel*`/`*tamp*`/`*planning*` → zero matches; only prose citations in env docs. It IS the substrate though: object-centric states, settable/rotatable mobile base (`robot_base_home_pose: SE2Pose`, `action[:3]=(dx,dy,dtheta)`), and base+wrist camera render functions (`base_env.py:688,719`) — i.e. Yixuan's pi-rotation step is natively supported. PrplLab3D is the only household-ish scene (loads `PRPL_lab_full_collision.urdf`: cabinets, stove, `Countertop1_link`); Shelf3D is a bare tabletop + 4-layer shelf, no rooms.
**[verified] Doc/code mismatch trap:** `docs/envs/Shelf3D.md` advertises ids like `kinder/Shelf3D-o1-v0` but code registers `kinder/KinematicShelf3D-o{n}-v0` (n∈1,2,3,5,10 — no o4/o6/o8). **Treat `src/kinder/__init__.py` as ground truth.**
**[verified]** `household_asset_spec`, used by our `affordances.py`/`scene.py`, exists **only** on `homeostasis-env-support` — absent from local main AND from upstream. E0-A conclusions about upstream do **not** transfer to our integration code.

- **Decision:** E0-A audit baseline = upstream **3f57bb6** for the env library and **0c13d8b** for `kinder-baselines`; at-home `prpl3d` integration reads against **`homeostasis-env-support`**, not local main.
- **Provenance rule:** every audit claim must name the repo + SHA it depends on. Do not write "KinDER does X" — write which checkout.
- [ ] **OPEN DECISION:** open the `homeostasis-env-support` → upstream PR now, or defer past this week? (Ruby's read: PR will not land this week.) Rebase risk grows the longer the branch sits; note that it also carries `Add table and chair` / `add small cans and books` commits upstream may or may not want.

## Open decisions (need Ruby's call)

- [ ] Single interpretable cost metric vs 4-vector (SR_G, Mess, AccessFailures, Moves)?
- [ ] Primary scenario locked as Kitchen, or does Entryway make the WHEN/WHERE case better?
- [ ] Scope of Greg/Ridwan collaboration and non-home data (hospital / restaurant / warehouse)?
- [ ] `homeostasis-env-support` PR timing (see KinDER version decision above)
- [ ] **Yixuan's step (b) scope:** "remove the object-centric assumption" — confirm this means remove *privileged object-centric input*, not ban internal object-centric planning representations. Where exactly is the boundary drawn for a "legal" Homeostasis policy?

## Tier tracker

| Tier | What it needs | State |
| --- | --- | --- |
| Minimum | D1 writing + scenario + pre-specified D2 design + real E0-A audit | in progress |
| Good (target) | Minimum + validated counterfactual + real Shelf3D trace or documented blocker | not started |
| Strong | Good + reproducible comparison figure + manipulation rollout with logs | not started |
| Stretch | Partial-view reconstruction vs privileged-state TAMP | out of Monday scope |
