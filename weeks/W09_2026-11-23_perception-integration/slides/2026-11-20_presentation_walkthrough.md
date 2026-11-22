# W08 + W09 meeting walkthrough (rehearsal script) · 2026-11-20

Meeting: Mon 2026-11-23 ASSUMED (not confirmed). Audience: Tom + Yixuan. Script for Ruby to rehearse and build the deck from.
Unless tagged otherwise, every number below is **[verified]** and comes from the W09 REPORTs (`experiments/*/REPORT.md`, `experiments/F/REPORT.md`). **[interpretation]** and **[hypothesis]** are tagged where they appear.

---

## Part A · Editing notes (for Ruby only, not for the slides)

### A1. What Tom and Yixuan need from this meeting

| They want to know                                                         | Where it is in the talk |
| ------------------------------------------------------------------------- | ----------------------- |
| Which part of our route we're on                                          | §0 Recap               |
| What the system looks like now (architecture)                             | §2                     |
| How far the pipeline goes, where it breaks                                | §3–§4                |
| What happened with the "two planners" question (Yixuan's step 2 / step 3) | §5                     |
| What's done and what isn't                                                | §6                     |
| Design decisions that affect future work, and what we want from them      | §7–§8                |

### A2. Story arc (results and amount of work, not a technical report)

```
Recap the route ──► one-line headline ──► what the system looks like
     │
     ▼
Walk the pipeline with visuals (scan → detect → 3D scene → plan + execute)  ← main visual section
     │
     ▼
"Where it breaks": a stricter ruler → shelf variation → depth noise → one fix (GDR)
     │
     ▼
Yixuan's step 2b / step 3: two planners on the same robot → "the solver is not the bottleneck"
     │
     ▼
Done / not done ──► decisions we need from you ──► next steps
```

Feel to aim for: "**It works, here's where it breaks, here's why, and we fixed one cause.**" Show every failure as a finding, not a mess-up.

### A3. Cut (do not tell; keep for Q&A or backup)

- P0 environment unblock; P2a "blind ring" diagnosis (the 80% figure was wrong); OWLv2 / gpt details beyond one line.
- Process incidents: P3 held-out pool crash and re-run; subagent policy violation; GDR step-cap bug; GIF label typo; log timestamp corrections; budget ledger confusion.
- E1 release-gap formula (`g0 + δz + 2δs + …`). Say "a ~4.5 mm window" in plain words; keep the formula for backup.
- S1 regression details. Say once: "one entry point; it reproduces earlier results byte for byte".
- Final-sprint dead ends: GDR5 → GDR3, pitched grasps, sphere-compensation anti-loop stop, OBB / standing-frame fixes. One line at most, in backup.
- Internal jargon: "Level 4", D1/D2/D3a/R2f/H-sym/P-model. Replace each with plain words (glossary at the end).

### A4. Time budget (~20 min + discussion)

§0 2 min · §1 1 min · §2 2 min · §3 5 min · §4 4 min · §5 4 min · §6–§8 3 min.

---

## Part B · The script

### §0 · Recap: where we are on the route  *(Slide: "Where we left off")*

**What to say:**

> 先快速对齐一下路线。两周前在 Slack 上，Tom 给了整个项目的 vision：做一个真的 robot system，在人希望的 *when* 和 *where* 把东西放好，when/where 一开始未知、要从观察和互动里学。下一阶段的重点从 science 转到 engineering：先在尽量接近真机的仿真里把系统做实。Yixuan 给了具体的三步路线，下面这张图就是我们现在的位置。

```
Tom (Slack):  goal = a REAL robot system that puts objects away WHEN/WHERE a human wants.
              Next phase = engineering, in simulation that is as close as possible to our real robot.

Yixuan's route                                                            status
────────────────────────────────────────────────────────────────────────  ─────────────────────────
Step 1  understand TAMP in KinDER (kinder-bilevel-planning)              ✅ W07: Shelf3D runs locally
Step 2  remove the object-centric assumption:                             ✅ W08–W09 (this talk)
        robot starts from partial wrist/base-camera views
        → rotates its base to gather views → TiPToP perception → map
        → evaluate KinDER's and TiPToP's TAMP planners on that map        ✅ both, same robot (§5)
Step 3  only if the TAMP solver turns out to be the bottleneck            ➜ on this task it isn't (§5)
        → replace it with an agent-generated solver
(also)  put Shelf3D into PrplLab3D for a realistic background             ⏳ not done yet
```

**W08 recap (that meeting was skipped):**

```
W08 (11-10 → 11-16, meeting skipped because the workstation was blocked)
  ✔ Robot-permission contract: the robot may use only RGB-D + its own joint state
    (10 whitelisted fields). No simulator object poses; a 28-field leakage test enforces this.
  ✔ The fixed cameras miss the target in 2/3 seeds → the robot must look around actively
    (a base-yaw sweep finds it in 3/3).
  ✘ Our own hand-crafted RGB detector: found the cube 2/3, error 35–44 mm → too poor for manipulation.
  ➜ Decision 11-13: stop building our own perception; go TiPToP-first (Yixuan's suggestion).
```

> W08 的教训是：自己手搓的 perception 精度只有几厘米，不够 manipulation 用。所以我们按 Yixuan 的建议转向 TiPToP。W09 做的就是把这条路完整打通。

---

### §1 · Headline  *(Slide: "This week in one sentence")*

> **The robot now does the Shelf3D task starting only from its own cameras (scan → perceive → plan → execute): 10/10 on held-out scenes, the same as with ground-truth state. We also ran both KinDER's planner and TiPToP's cuTAMP on the same Kinova arm, from the same perceived maps.**

Three numbers for the slide:

|                               |                                                                                |
| ----------------------------- | ------------------------------------------------------------------------------ |
| **10/10 = 10/10**       | perceived state vs ground-truth state, 10 held-out scenes                      |
| **2 planners, 1 robot** | KinDER bilevel and cuTAMP, same TidyBot + Kinova, same scenes, same evaluator  |
| **30/70 → 65/70**      | depth-noise robustness after one execution-layer fix (guarded-descent release) |

Amount of work (a small strip at the bottom of the slide):

```
3 days of execution (11-17 → 11-19) · 14 pre-registered specs · ~480 evaluation episodes on held-out / never-used seeds
(P3 50 · shelf variants 42 · depth noise 150 · GDR 140 · planner comparison 100) · code repo: 40 commits, +11.7k lines,
175 tests passing · PRPL / TiPToP repos untouched (runtime patches only) · API spend $5.67
```

Scope line, small font on the slide (it must travel with the headline):

> Simulation (KinDER), idealized depth, one static scene, one object, **one shelf configuration**.

---

### §2 · What the system looks like now  *(Slide: "Architecture")*

> 这是现在的系统。一个入口 `run_episode(config)` 跑完整个 episode。上半部分是机器人能看到的东西，下半部分是只有 evaluator 能看的 ground truth，中间那条线用测试强制隔离。

```
              ┌──────────── KinDER Shelf3D simulator (PRPL repo, pinned, NOT modified) ────────────┐
              │  TidyBot base + Kinova Gen3 arm · base + wrist RGB-D cameras · executes actions       │
              └──────┬───────────────────────────────────────────────────────────────▲──────────────┘
   RGB-D + robot's own joint state only                                               │ actions
                     ▼                                                                │
  ① SCAN      base sweeps 360° + wrist looks up → 48 RGB-D views                     [ours]
  ② DETECT    "put the book on the shelf" → Gemini-ER-2 boxes → SAM-2 masks          [external API + TiPToP tools]
  ③ SCENE     masks + depth → 3D map → book = fitted box; shelf = known model + ICP  [ours]
  ④ STATE     perceived scene → planner input (same format as ground-truth input)    [ours]
  ⑤ PLAN      ┌ KinDER bilevel TAMP (+ place height follows the perceived shelf)     [PRPL planner, runtime patch]
              └ cuTAMP (TiPToP) on our Kinova: arm only, navigation from KinDER      [TiPToP planner, 6-patch runtime shim]
  ⑥ EXECUTE   open loop in the simulator (+ optional guarded-descent release)        [ours]
 ═══════════════════ privilege boundary: everything above never reads simulator truth (tested) ═══════════════════
  ⑦ EVALUATE  strict manipulation check: grasp / carry / release / on target / no collision   [ours, evaluator only]
```

Design principles (one line each on the slide):

- **One entry point.** Each experiment is one config file; the runner reproduces earlier results byte for byte.
- **Upstream untouched.** KinDER, kinder-baselines, TiPToP/cuTAMP, cuRobo are pinned and clean; everything we change is a runtime patch in our repo.
- **No cheating by construction.** Estimator code is token-tested for oracle access; ground truth goes only to the evaluator.
- **Pre-registered.** Predictions and freezes are written before held-out runs; held-out seeds are used once.

> ⚠️ Deck TODO: the existing figure `experiments/S1/viz/V1_pipeline.png` predates the final sprint (it still shows cuTAMP as "Franka, plan-only?" and has no strict evaluator or GDR). Re-render it from the block above, or show the block itself. Don't present the old V1 as it is.

---

### §3 · Walking through the pipeline  *(main visual section, 5 slides)*

#### §3.1 Scan: the robot builds its own map  *(Slide: "Step 1: Look around")*

![V2c scan progress](../experiments/vizpack/V2c_seed10_D6r2_map_progress.gif)
*(Static fallback: `../experiments/vizpack/V2c_seed10_D6r2_map_progress_final.png`)*

**How to read this figure:**

- **Left column: what the robot sees right now.** Top is the base camera (last frame of the base sweep). Bottom is the wrist camera; the two grey blocks at the bottom edge are the gripper fingers.
- **Middle: top-down view of the map so far.** Black triangle = robot. Red triangle = the wrist camera's current field of view. Colored dots = observed floor and wall points. The cyan dashed box at the top right (around x = 2, y = 2.4) is the shelf's ground truth. **Dashed boxes are drawn for us only; the robot never sees them.**
- **Right: the fused 3D RGB-D map.** Walls, the shelf (the tall structure on the right) and the floor, built only from the robot's cameras and its own joint angles.
- **The notched ring around the robot** is a band the cameras barely see. We checked that it lies mostly outside the area where objects can spawn: after redesigning the scan, every feasible book position is seen at ≥ 200 px in ≥ 2 views.

**What to say:**

> 机器人进入场景时什么都不知道。它先原地转一圈（base sweep），再抬起手腕往上看（wrist look-up），一共 48 个视角。每个视角都是 RGB-D，加上它自己的关节角，就能把点云拼进同一个世界坐标系。这就是 Yixuan 说的 "rotate the base to gather information"。

On-slide takeaway: **"The robot starts blind and builds its own 3D map from 48 views (no simulator object poses)."**

---

#### §3.2 Detect: find the book and the shelf from the instruction  *(Slide: "Step 2: What is what")*

![V4 detector bake-off](../experiments/P2b/viz/V4_detections_grid.png)

**How to read this figure:**

- **Columns = the 4 detectors we compared:** Gemini-ER-2, gpt-5.5, OWLv2-large, OWLv2-base. Every detector got the same instruction: *"put the book on the shelf"*.
- **Rows = example camera views.** Red box = "book" class, blue box = "shelf" class. The filled red area is the SAM-2 mask inside a correct box. The title of each panel gives the IoU with the true book box and the true book size in pixels.
- **Rows 1–3:** the book is clearly visible. Gemini and OWLv2 box it tightly (IoU 0.93–0.99). gpt-5.5 often draws a box next to the book (IoU 0.11–0.40): **it sees the book but localizes it poorly.**
- **Row 4:** the book is tiny (219 px, at the image edge). Every detector struggles; this is Gemini's only miss.
- **Row 5:** the shelf. Every detector finds it.
- **Row 6:** empty floor. Gemini draws a spurious box here, an example of its rare false positives (1.8% of empty views). The 3D fusion step later filters these out.

| detector              | book recall    | false positives on empty views | decision                                    |
| --------------------- | -------------- | ------------------------------ | ------------------------------------------- |
| **Gemini-ER-2** | **0.98** | **1.8%**                 | **selected by the pre-declared rule** |
| OWLv2-large           | 0.81           | 3.7%                           | failed one gate                             |
| gpt-5.5               | 0.16           | 38%                            | poor localization                           |

**What to say:**

> 我们没有凭感觉选 detector，而是先写好选择规则，再跑 bake-off。Gemini-ER-2 是唯一全部过关的。它是付费 API，每个 episode 大约 $0.13。这一点后面会作为一个需要讨论的 design decision。

On-slide takeaway: **"Language-conditioned detection: Gemini-ER-2 + SAM-2, picked by a pre-declared bake-off (recall 0.98)."**

---

#### §3.3 3D scene: from masks to object poses  *(Slide: "Step 3: Where exactly")*

![V3 Rerun overview](../experiments/vizpack/V3_rerun_N_seed0_overview.png)

**How to read this figure (Rerun 3D viewer screenshot):**

- **Points = the robot's fused map, colored by height:** blue = low (floor), orange = high (walls).
- **Shelf: green box = ground truth (evaluator only), blue box = our estimate.** They almost coincide; the error is 3.7 mm.
- **"book v12" at the bottom:** the book hypothesis, first detected in view 12. Its small red box is our estimate.
- **The dark disk in the middle** is under the robot, which its own cameras can't see. **The dark notched ring** is the barely-seen band from §3.1.

![P2c top-down estimates](../experiments/P2c/viz/V3_topdown_estimates.png)

**How to read this figure:**

- **Top row: three development scenes, seen from above.** Normal (left); book placed at a far corner (middle); book placed right next to the robot (right). Black triangle = robot. Red = estimated book. Cyan at the top right = estimated shelf.
- **Bottom row: zoom on the book.** Red solid = our estimate; green dashed = ground truth. They overlap within about 2 mm (center error 2.1 mm, yaw error 0.0°).
- **Honest note:** the shelf error is exactly 3.7 mm in all three scenes because it is **the same shelf in every scene**. This test varies the book, not the shelf (§4.2 addresses this).

**What to say:**

> 书的位置我们直接从点云拟合一个 box，误差约 2 mm。书架这边，我们做了一个 design decision：**假设家具的尺寸已知**（类似有一个 CAD / furniture model），只从点云估计它的位置和朝向（ICP）。书架精度约 4 mm。这个假设是可以讨论的，它在 §4 会体现出代价。

On-slide takeaway: **"Book within ~2 mm, shelf within ~4 mm, 0 phantom objects (shelf = known model, pose estimated)."**

---

#### §3.4 Plan + execute: perceived vs ground truth, side by side  *(Slide: "Step 4: Do it")*

![V5 R1 over R2](../experiments/P3/heldout/viz/V5_seed10_R1_over_R2.gif)
*(Second example: `../experiments/P3/heldout/viz/V5_seed14_R1_over_R2.gif`)*

**How to read this figure:**

- **Two rows of strips.** Top strip = the robot planning from **ground-truth** state. Bottom strip = the robot planning from **its own perceived** state. Same held-out scene (seed 10).
- **Each strip has 3 panels:** an overview camera (left), the base camera (middle) and the wrist camera (right). The header shows the outcome and the step count: ground truth 180 steps, perceived 179 steps, both success.
- **What happens:** the robot drives to the book, grasps it (the book cover fills the wrist camera), carries it to the shelf and inserts it standing up into the middle, enclosed layer.
- **The two rows look almost identical.** That's the point: the planner behaves the same with perceived state as with ground truth.

#### §3.5 Result  *(Slide: "Closed loop: 10/10")*

![V6 results](../experiments/P3/heldout/viz/V6_results.png)

**How to read this figure:**

- **Left: success on 10 held-out scenes** (seeds 10–19, never used during development).
  - Grey bars = references (ground truth from reset; ground truth with an unpatched planner).
  - Green = ground truth after the scan, 10/10. **Red = perceived, 10/10.**
  - The last bar (0/10) is our pre-registered first version. See the lesson below.
- **Right: perception errors per scene.** Blue = book center error, 1.9–2.1 mm. Orange and green are flat lines (shelf position 3.7 mm, shelf height 3.2 mm) **because the shelf is the same in every scene**. Be ready for this question.

**The lesson we learned (one slide; Tom will probably like it):**

![V5b failure anatomy](../experiments/vizpack/V5b_failure_anatomy.png)

**How to read this figure:**

- **(a) Side view, to scale, in mm.** Grey box = the true shelf board (top at 559.75 mm). Red dashed = where we *believed* the board was: our first version estimated the shelf 3.1 mm too high.
  - The unmodified planner places the book at a fixed absolute height. Relative to the *believed* board, that height is 2.7 mm inside it (red line), so the planner thinks it would collide → **no plan**.
  - Our fix makes the place height follow the perceived shelf (blue line): +0.45 mm above the believed top, +3.6 mm above the true top. That is still inside KinDER's 5 mm release window (dotted line) → **success**.
- **(b) Top view.** A box-shaped shelf looks identical when rotated 180°, so the perception module had no reason to prefer "front" over "back". But the planner computes its approach relative to the shelf's front, so a 180° flip parks the robot **behind** the shelf (red). Fix: the front is the side facing the cameras (blue).
- Footer: we re-ran each factor alone. **Each one by itself is enough to cause "no plan".**

**What to say:**

> 这一页是这周最有意思的发现。我们第一版 perception 的所有 module metric 都过了（书架高度误差 3 mm，目标是 10 mm），但整个 closed loop 是 0/10。原因有两个：planner 对高度的容忍只有一两毫米；还有一个"几何上对称、语义上不对称"的 180° 翻转。两个都是 perception metric 看不出来的。**[interpretation]** 所以 perception 需要多准，是由下游 planner/executor 决定的，必须做 closed-loop evaluation。这正好支持 Yixuan 路线里"在 perceived map 上评估 planner"这一步。修复是在 held-out 之前、只看 dev 数据决定的。

On-slide takeaway: **"Perception that passes every module metric can still fail the loop: millimetre tolerances and semantic symmetries only show up closed-loop."**

---

### §4 · How far does it go? Where does it break?  *(4 slides)*

#### §4.1 A stricter ruler first  *(Slide: "How we score")*

![V9-0 MC-v1 contract](../experiments/F/viz/V9-0_contract.png)

**How to read this figure (schematic; every case is tied to a real run):**

- **Left: side view of the shelf.** Board 2 is the target (the middle, enclosed layer); board 3 is the open top. The green band is KinDER's release band: the gripper only opens when the book is within 0–5 mm of a surface.
- **Five cases:**
  1. **valid**: inside the band, centered on the board → PASS.
  2. **too high**: more than 5 mm above → KinDER refuses to open the gripper (official: fail).
  3. **path into board**: the planned motion goes into the board. The simulator silently undoes that step and then accepts the release → **official: SUCCESS**.
  4. **front face**: released within 5 mm of the board's *front face*, outside its footprint (we saw one 30 mm off the board) → **official: SUCCESS**.
  5. **wrong layer**: on the top board, which also passes the official height check → **official: SUCCESS**.
- **Right:** the checks of our strict evaluator ("MC-v1"). It runs on the evaluator side only and works for any planner.

**What to say (diplomatic):**

> KinDER 自带的 success check 是为 privileged planner 设计的，在 ground-truth state 下没有问题。但一旦有 perception 误差，或者换一个 planner，case 3–5 都会被算作成功。所以我们写了一个更严格的 evaluator。**从这里开始，所有数字都是 strict。**之前的 10/10 用 strict 重新打分，仍然是 10/10。

---

#### §4.2 Different shelves  *(Slide: "Shelf variation")*

![V8 shelf variation](../experiments/E2/viz/V8_shelf_variation.png)

**How to read this figure:**

- **(a) Grid.** Rows = 7 shelf configurations on 14 brand-new seeds: moved shelf (V1, V2), raised shelf (V7), different board spacing (V3, V4, V6), different board thickness (V5).
  - Columns: ground truth / **our perceived pipeline** / the old frozen first version (0/14, for reference only).
  - Each cell is 2 seeds. Dark = 2/2 success, light = 0/2. Letters per seed: ✓ clean, C = "success" that relied on a silently undone collision, R = release refused, P = no plan. Hatched cells = official success that isn't physical.
- **(b) Model check.** Before running, we predicted each episode's release height from the logged perception errors. x = predicted place-height error, y = measured release gap; the red line is the 5 mm release limit. **13/13 predictions matched.**
  - The blue dots (moved shelves) sit at 4–4.5 mm, **just under** the limit.

**Plain-language results:**

- **Moved or raised shelf → still works:** 6/6 clean. But the margin to the 5 mm limit is only 0.3–1.0 mm.
- **Different board spacing → fails:** 0/6 clean. We *told* the robot the shelf dimensions (the known-model assumption from §3.3), and here that prior is wrong.
- **Spacing 0.22 m:** even the ground-truth planner times out. That's a planner feasibility limit, not our pipeline.

On-slide takeaway: **"Generalizes to shelf pose; breaks when the known-furniture prior is wrong. That's a design decision (§7)."**

---

#### §4.3 Depth noise, and one fix  *(Slide: "Noise → diagnosis → fix")*

![V9-B1 GDR vs BASE](../experiments/F/viz/V9-B1_gdr_vs_base.png)

**How to read this figure:**

- **(a) Held-out scenes, perceived pipeline, with Gaussian noise added to every depth pixel** (σ = 0, 1, 2, 5 mm).
  - **Blue = the pipeline as is.** 10/10 → **11/20 at only 1 mm noise** → 4/20 → 5/20.
  - **Orange / green = with guarded-descent release (GDR):** 19–20/20 at 1–2 mm, 16/20 at 5 mm.
  - The remaining 4 failures at 5 mm happen earlier, in the pick phase (collisions). Not a release problem.
- **(b) Dev scenes with errors injected on purpose into what the planner believes** (x axis: −4 mm … +20 mm in place height).
  - Blue (as is) fails on every error except small upward ones.
  - **GDR0 (orange)** fixes every "too high" error, up to +20 mm.
  - **GDR3 (green)**: plan 3 mm higher, then descend. It also fixes "too low" errors down to −2 mm.
  - **81/81 outcomes matched the predictions written before the run.**

**What to say:**

> 加 1 mm 的深度噪声，成功率就掉到一半。诊断：书被放在了离板子 5 mm 以上的空中，KinDER 拒绝松手。根源是 box 拟合放大了书的尺寸，再加上书架高度有一个 +3 mm 的系统偏差，把本来就很薄的 margin 吃光了。
> 修复很简单，而且和真机的做法一致：**如果松手被拒，就往下降 4 mm 再试**，只用机器人自己的抓取状态。这在仿真里相当于真机上的 contact-triggered release（F/T 传感器碰到了再松手）。结果 30/70 → 65/70。

On-slide takeaway: **"1 mm of depth noise halves success. Releasing on contact instead of at a planned height restores it (30/70 → 65/70)."**
Caption: *GDR is a kinematic-simulation proxy for contact-triggered release, not force control.*

---

### §5 · Two planners on the same robot  *(Yixuan's step 2b / step 3, 4 slides)*

#### §5.1 Getting TiPToP's cuTAMP onto our Kinova  *(Slide: "cuTAMP on TidyBot + Kinova")*

> TiPToP 的 cuTAMP 原本只支持 Franka，没有 Kinova，也没有移动底盘。我们发现 cuRobo 自带的 Kinova Gen3 配置和 KinDER 里的手臂运动链完全一致，于是用一个 6 处 patch 的 runtime shim 把 cuTAMP 接到我们的机器人上，没有 fork 上游代码。先做到了 pick + carry（下图），之后又做到了往书架里放。

![S2 cuTAMP pick + carry](../experiments/S2/g3/seed0/overview.gif)

**How to read this GIF:** a cuTAMP plan for our Kinova, executed in KinDER (3 panels: overview, wrist camera, base camera). The wrist camera shows the gripper holding the book. Pick + carry succeeded 3/3 with 0 silently undone steps. This was the 11-18 milestone; placement came the next day.

How the hybrid works (be upfront about it):

```
           KinDER plan (only used for its base poses A and B)
                 │
   ┌─────────────▼──────────┐   ┌──────────────────────┐   ┌──────────────────────────────┐
   │ cuTAMP: pick the book   │──►│ KinDER navigation     │──►│ cuTAMP: place it on board 2   │
   │ (arm only, at base A)   │   │ (shared, drives A→B)  │   │ (arm only, at base B,         │
   └─────────────────────────┘   └──────────────────────┘   │  starting with book in hand)  │
                                                            └──────────────────────────────┘
   → cuTAMP plans the manipulation; navigation is NOT part of the comparison.
```

#### §5.2 Matched comparison  *(Slide: "Same robot, same scenes, same ruler")*

![V9-A planner comparison](../experiments/F/viz/V9-A_planner_comparison.png)

**How to read this figure:**

- **Top panel = ground-truth state; bottom = perceived state.** Each is 10 held-out scenes.
- **The x axis is a funnel, from left to right:** plan found → grasp → carry to layer 2 → release → on target layer → **STRICT clean** (shaded) → KinDER official (hatched).
- **Five colored arms:**
  - Blue = KinDER planner. Orange = KinDER + GDR.
  - Yellow = cuTAMP as is ("native margins"). Pink = the *same* cuTAMP plans + GDR.
  - Green = cuTAMP with its safety margin shrunk to fit KinDER's band.
- **Key reading:**
  - **Both planners find a plan and grasp the book 10/10 everywhere.** The search is not where they differ.
  - The drop happens at **release**: cuTAMP as is → 0/10.
  - The same cuTAMP plans + GDR → **9/10 (ground truth) and 10/10 (perceived).**
  - Shrinking cuTAMP's margin (green) trades release failures for collisions: 7/10 → 1/10 under perception.
- **Footer:** planning time KinDER 0.6 s vs cuTAMP 15–17 s (including cuTAMP's warm-up); execution 185 vs ~510 steps.

#### §5.3 Real execution, same scene  *(Slide: "See it": the centerpiece visual)*

![V9-B paired execution](../experiments/F/viz/V9-B_paired_execution_seed10_R2.gif)
*(MP4 masters for the deck: `../experiments/F/viz/V9-B_master_{K,Hnat,HnatGDR}_seed10_R2.mp4`)*

**How to read this GIF:**

- **Three real executions of the same held-out scene (seed 10), all from the robot's perceived state.** Close-up render of the target board.
  - **Left, KinDER planner:** the book goes into the enclosed layer and is released 4.14 mm above the board → **strict clean**, 179 steps.
  - **Middle, cuTAMP as is:** a correct-looking motion, but it stops 9.55 mm above the board. KinDER only opens the gripper within 5 mm → **release refused** and the book stays in hand.
  - **Right, the same cuTAMP plan + GDR:** after two 4 mm descents the gap is 1.54 mm → **strict clean**, 465 steps.
- These are re-executions of the frozen evaluation plans, not renders of a plan. The seed was chosen by a rule written down before we saw results.

#### §5.4 Why: placement semantics, not search  *(Slide: "Why they differ")*

![V9-C placement anatomy](../experiments/F/viz/V9-C_placement_anatomy.png)

**How to read this figure:**

- **y axis = how far above board 2 the book's bottom is when the robot first tries to release.** The green band 0–5 mm = where KinDER allows release. ● = strict clean, ▲ = release refused.
- **KinDER planner, ground truth:** all at 0.44 mm, its designed gap. **Perceived:** 2.6–4.4 mm, still inside the band but close to the edge (perception biases use up most of the margin).
- **cuTAMP as is:** 6–9 mm (ground truth), 9.5–11.4 mm (perceived), always above the band. **The ~5 mm offset comes from cuTAMP's collision spheres**, which pad the book by 5 mm. Perception then adds another ~3 mm.
- **cuTAMP with the margin shrunk:** inside the band with ground truth; pushed out again by perception bias.

**What to say:**

> 两个 planner 都总能找到 plan，真正把它们区分开的是"放置/松手的语义"：KinDER 的 skill 是手写的，按绝对高度放，信念准就非常准；cuTAMP 为了安全留了 5 mm 的 collision margin，而 KinDER 的松手规则只允许 5 mm 以内。把 margin 削掉又会撞。**[interpretation]** 正确的做法是把 planning margin 和 release tolerance 解耦，让执行层碰到了再松手，这对两个 planner 都有效。
> 回到 Yixuan 的 step 3：**[interpretation, at this scope]** 在这个任务上，TAMP solver 本身不是瓶颈，所以我们现在不建议去替换 solver。

On-slide takeaway: **"Both planners always found plans. What separates them is placement/release semantics: cuTAMP's 5 mm safety padding vs KinDER's 5 mm release rule. Contact-triggered release fixes both."**
Mandatory caption on §5.2–§5.4: *Hybrid (cuTAMP plans the arm; navigation and base poses come from KinDER) · one shelf configuration · 10 scenes per cell · idealized depth · cached detections.*

---

### §6 · Done / not done  *(Slide: "What the pipeline can do today")*

| Capability                                             | Status                                   | Evidence                             |
| ------------------------------------------------------ | ---------------------------------------- | ------------------------------------ |
| Build its own 3D map from cameras (no object poses)    | ✅                                       | 48-view scan, leakage tests          |
| Find book + shelf from a language instruction          | ✅                                       | Gemini-ER-2 recall 0.98              |
| 3D poses: book ~2 mm, shelf ~4 mm                      | ✅ (one shelf)                           | 11 dev + 10 held-out scenes          |
| Plan + execute from the perceived map (KinDER planner) | ✅ 10/10 held-out                        | P3, strict re-score 10/10            |
| A second planner (cuTAMP) on the same robot            | ✅ hybrid                                | comparison: 9/10 + 10/10 with GDR    |
| Strict, planner-agnostic evaluator                     | ✅                                       | 15 tests; reproduces known loopholes |
| Shelf moved or raised                                  | ✅, thin margin (0.3–1.0 mm)            | shelf variants 6/6                   |
| Shelf with different dimensions                        | ❌                                       | 0/6 (known-model prior is wrong)     |
| Depth noise                                            | ⚠️ 11/20 at 1 mm → 19–20/20 with GDR | depth-noise + GDR runs               |
| cuTAMP plans its own navigation                        | ❌                                       | uses KinDER's base poses             |
| PrplLab3D background / harder environments             | ❌                                       | not started                          |
| Multiple objects, moving scene, re-planning            | ❌                                       | static, one object, open loop        |
| Human in the loop (when/where)                         | ❌                                       | science paused since W07             |
| Real sensors / real robot                              | ❌                                       | idealized depth and proprioception   |

---

### §7 · Design decisions that shape what comes next  *(Slide: "Decisions we'd like your input on")*

| # | Decision (current choice)                                                    | Why it matters                                                                                                           | What we see                                             |
| - | ---------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------- |
| 1 | **Known furniture model**: shelf dimensions given, only pose estimated | Fine with CAD/known furniture, breaks otherwise                                                                          | Works for moved shelves; 0/6 with wrong dimensions      |
| 2 | **Release on contact** as the default execution layer (GDR)            | Decouples planner margins from release tolerance; maps to F/T sensing on the real Kinova                                 | 30/70 → 65/70 under noise; fixes cuTAMP's release      |
| 3 | **Which planner to carry forward**                                     | KinDER: fast (0.6 s), exact, but hand-written skills. cuTAMP: general, but 15–17 s and needs a shim + KinDER navigation | Same success with GDR; neither is "better" on this task |
| 4 | **Paid preview API detector** (Gemini-ER-2-preview, ~$0.13/episode)    | Cost and dependency on an undated preview model                                                                          | Only detector that passed all gates                     |
| 5 | **Runtime patches instead of upstream changes**                        | Keeps PRPL/TiPToP repos clean; found 2 cuTAMP issues worth reporting upstream                                            | 6-patch cuTAMP shim; one KinDER place-height patch      |

---

### §8 · Next steps + questions  *(Slide: "Next")*

**Proposed for W10 (Ruby decides; no approved direction yet):**

```
Cheap, high value ($0, cached data)
  1. Make contact-triggered release (GDR) the default for both planners.
  2. Re-run the two-planner comparison on the shelf variants + depth noise
     → more than one shelf before any "which planner is better" statement.
  3. Fix the systematic ~+3 mm perception bias (box extents, shelf height) → wider margins.

Bigger (needs your input)
  a. Harder / more realistic environment: Shelf3D in PrplLab3D, then harder KinDER tasks.
  b. Bring the human back: embodied human in the scene → reconnect to the when/where science.
  c. Estimate furniture geometry instead of assuming a known model.
  d. A full cuTAMP (own navigation, persistent pre-warmed solver).
```

**Questions for Tom and Yixuan (at most 3 on the slide):**

1. For the real-robot path, is it acceptable to assume **known furniture models** and estimate only their pose?
2. (Yixuan) Is a **full cuTAMP** (own navigation + persistent solver) worth W10 time, or do we keep KinDER as the main planner and cuTAMP as a comparison?
3. Next priority: **harder environment** (PrplLab3D) or **the human** (embodied human, when/where)?

FYI (Slack is fine): we'd like to report two cuTAMP issues upstream (rotated-surface AABB placement check; `get_world_cfg` modifies `env.movables` in place). OK to do so?

---

## Part C · Risks before the deck (for Ruby)

1. **Don't present V1 as it is.** It shows cuTAMP as "Franka, plan-only?" (see §2 TODO).
2. **Avoid "Level 4".** It is internal jargon. Say "a matched same-robot comparison, at this scope" and keep the hybrid / one-shelf caption on every V9 slide. (STATE lists this wording as an open decision; my recommendation is the weaker, plain wording.)
3. **"Perceived = ground truth"** holds for 10 scenes and one shelf. It is consistent with no perception penalty but does not prove equivalence. Say "on 10 held-out scenes".
4. **"The solver is not the bottleneck"** is an interpretation for a one-object, one-shelf placement. On longer-horizon tasks, search could matter. Keep "on this task".
5. **PrplLab3D**: Yixuan asked for it in Slack and it isn't done. Say so yourself before they ask. *(Ruby: please confirm the status; I inferred it from the W08 plan and the paused PR-F1.)*
6. **Be diplomatic about KinDER's official success.** It is their lab's code. Frame it as "designed for privileged planning; perception needs a stricter check".
7. **Flat lines in V6 (right panel)** expose that the shelf is the same in every scene (n_eff = 1). Have the answer ready.
8. **The meeting date is still unconfirmed.**

## Glossary (internal → slide wording)

| internal            | say instead                                      |
| ------------------- | ------------------------------------------------ |
| R1 / R2             | ground-truth state / perceived state             |
| D1 patch            | place height follows the perceived shelf         |
| D2 / front rule     | shelf front = side facing the cameras            |
| D3a                 | known furniture model (dimensions given)         |
| R2f / v1.0          | our pre-registered first version                 |
| MC-v1, strict_clean | strict evaluator, strict success                 |
| GDR0 / GDR3         | release on contact (plan unchanged / plan +3 mm) |
| H-nat / H-sym       | cuTAMP as is / cuTAMP with margin shrunk         |
| n_eff = 1           | one shelf configuration                          |

## Backup slides (only if asked)

- E1 tolerance map: `../experiments/E1/viz/V6b_tolerance_heatmap.png`, `V6c_dz_collapse.png` (the ~4.5 mm one-sided window).
- Depth-noise detail: `../experiments/E3/viz/V7_depth_noise.png`.
- Shelf close-up in Rerun: `../experiments/vizpack/V3_rerun_N_seed0_shelf_closeup.png`.
- Shelf-variant GIFs: `../experiments/E2/viz/V8_V{3,5,6}_seed*_R2.gif`.
- Detector table and perception error table: `experiments/P2b/REPORT.md`, `experiments/P2c/REPORT.md`.
- Final-sprint dead ends and fixes (OBB placement check, standing object frame, margin compensation stopped by the anti-loop rule): `experiments/F/REPORT.md` §E–F.
