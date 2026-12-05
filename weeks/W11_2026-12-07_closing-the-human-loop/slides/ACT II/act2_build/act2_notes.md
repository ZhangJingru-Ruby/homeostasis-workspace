=== 2-1
SAY
Now that we have a complete interaction loop, we can investigate something that successful manipulation alone cannot tell us.
Does the same robot action always help the resident?
Let's go back to the Interrupted Cooking example. [click the video to play]
In both cases, the robot moves the spice from the preparation region to COUNTER_RIGHT, which this recording's countertop setup treats as storage.
In Future A, the resident still needs the spice when they return. Because the robot has changed its location, the resident has to search for it and retrieve it again.
In Future B, the spice is no longer needed, and the resident needs the preparation space for the next cooking step.
Here, relative to the corresponding no-intervention reference, the robot costs the resident seven additional seconds in Future A but saves two seconds in Future B.
These are simulated human action times.
Although the physical intervention is successful in both cases, its meaning for the human can be completely different.

UNDERSTAND
这页的视频 = V9 原始 MP4（1920×1080, 30 fps, 68 s，未重新编码），点击播放。2×2 结构：上行 Future A，下行 Future B；左列 Never（不干预的参照），右列 MOVE（同一个物理 MOVE）。最后 6 s 是 outcome card（结果汇总）。
- 四个 quadrant 是四次独立的 execution，各自独立压缩 idle 时间（视频里 "walk · 1.2x"、"robot execution · 3x"、"+N min household time compressed" 标签），所以它们不在同一个播放时钟上：比较的是"结果"，不是"同一时刻"。slide 上的 "Independently time-compressed" 就是这个意思。
- 实验设置（exact）：KinDER PRPLLab3D-o2，binding prpl_lab3d_p3_counter，household H_AA，development seed 100，Interrupted Cooking，两个可区分的 cube proxy（spice = 橙色，bowl = 蓝色），horizon T = 4800 s（80 min），robot decision epoch 60 s，resident awareness = unaware，cleanup reaction = search。
- Never reference：privileged tier，没有 robot MOVE。MOVE：sensor-derived tier（T3-prpl-sg）里的 ProbeMove。
- ProbeMove（hh2/policy.py#ProbeMove）是 design probe，不是 learned policy：实验者指定目标物体 spice；trigger 只看 public history——spice 被看到在 workspace 上，而且 resident 连续 k = 2 个 epoch 不在 workspace zone；然后把 spice 移到 default WHERE（COUNTER_RIGHT）。它不读 resident 的 future intention，所以在 Future A 和 Future B 里它在同一个 epoch（t = 600 s = 10.0 min）做同一个 MOVE。这正是这页的科学点：同一个物理动作，结果由 robot 看不到的未来需求决定。
- 计算（每个 future 和自己的 Never 配对，不能直接比较 A 和 B 的 raw 时间，因为两者 activity requirement 不同）：
  ΔE_A = C_H(A, Never) − C_H(A, MOVE) = 0.0 − 7.0 = −7.0 s
  ΔE_B = C_H(B, Never) − C_H(B, MOVE) = 6.0 − 4.0 = +2.0 s
- 我检查了 action records（resident_actions.jsonl），effort 具体落在哪些 category：
  Future A MOVE：find 4.0 s（在 COUNTER_RIGHT inspect spice）+ retrieve 3.0 s（从 COUNTER_RIGHT take spice）= 7.0 s；Never 里这两项都是 0。
  Future B Never：recover 6.0 s = resident 自己把 released 的 spice 从 COUNTER_LEFT 拿起（3 s）放到 COUNTER_RIGHT（3 s）。这个 category 是 recover，不是 clear：它来自 Resident.maybe_correct（看到 released 的物体在不可接受的位置 → 移到同一 zone 里的可接受位置）。Future B MOVE：robot 已经做了这件事，所以没有 recover；但后来的 habitual cleanup 里 resident 先去 prep 看（tidy，不计入 C_H），没找到，再在 COUNTER_RIGHT 找到（find 4.0 s，计入）。所以 +2.0 s = 省下的 recover 6.0 s − 增加的 find 4.0 s。不要说成 "clearing removed"。
- Preference Burden（outcome card）：Future A ΔM_h = 0.0000（MOVE 前后都是 0.0636）；Future B ΔM_h = +0.0177（0.0576 → 0.0400，spice 处于 released 且不在可接受位置的时间从 252.7 s 降到 83.2 s）。这页只讲 effort；M_h 在下一页定义。
- 名字的注意点（cross-act check §8.2）：V9 来自 P3 binding（prpl_lab3d_p3_counter），在那里 COUNTER_RIGHT = storage（画面 overlay 写 "side counter (storage)"），所以这页 mini strip 标 "prep → storage"。后面的 Phase IV kitchen binding（prpl_kitchen_p4，ACT I 1.4/1.6、ACT II 2.2–2.4、ACT III）把同一块台面叫 resting region，而 "side counter" 在那里指水池右边另一块台面 SIDE_COUNTER。不要把新 binding 的语义套到这次更早的 execution 上。
- V9 是从 identity-continuity v1 的 run 渲染的；我核对了 v1 run 和最终 v2.2 run 的 resident action records，两个 future 都完全相同（同一个 MOVE epoch、strict outcome、C_H、M_h），所以视频里的物理执行和最终结果一致。
- privileged tier 的同一对 MOVE 也给出同样的 C_H / M_h（WP2：sensor-derived 7/7 strict，outcome 和 privileged identical）。

LIMITS
- Representative development cases：每个 quadrant n = 1（一个 household、一个 seed），不是 population estimate，不是 learned assistance 的证据。
- 秒数是 simulated seconds，来自 declared TimeModel（walk 1.0 m/s、inspect 4 s、take 3 s、put 3 s，"no published calibration used"），不是测量到的人类时间。
- Resident 是 scripted（search/reaction 都是 authored hypothesis）；物体是 cube proxy；resident proxy 不和 robot 碰撞（no safety claim）。
- 目标物体由实验者选；ProbeMove 是 probe，不代表一个会做 WHEN/WHERE 决策的 policy。
- 物理上 strict MOVE ≠ helpful：这页说明二者需要分开评估。

ADVISOR QUESTIONS
Q: Is −7 vs +2 a general effect size?
A: No. It is one matched pair per future (H_AA, seed 100), chosen to show the mechanism on the real countertop. The symbolic matrix on 2.4 is where variability across households and seeds appears, and even there the numbers are conditional on the scripted resident.
Q: Why is the Future B benefit only 2 s, when the resident's own clearing takes 6 s?
A: Because the MOVE also creates a cost later: at the habitual cleanup the resident looks for the spice where they left it, and then finds it at COUNTER_RIGHT (4 s find). +2.0 = 6.0 s avoided recover − 4.0 s added find.
Q: Did the robot know which future would happen?
A: No. ProbeMove uses only public history (spice seen on the workspace, resident absent for two epochs). It moves at the same epoch in both futures. That is why the outcomes differ.
Q: Are the four videos synchronized?
A: No. Each quadrant compresses its idle time independently; compare outcomes, not instants.
Q: Is the Never reference the same tier as the MOVE?
A: The Never run is privileged (no MOVE, so no perception needed for planning); the MOVE run is sensor-derived. The privileged MOVE run gives identical C_H and M_h, so the tier does not change the outcome here.

SOURCES
- Media: weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/media/V9_matched_pairs_grid.mp4 sha256 ccaaf341351babe38ec9df28c587bac6816765d6ce0eb81846d7b185b2a6bad2 (embedded unchanged); poster = source frame t = 22.0 s (slides/ACT II/media/V9_matched_pairs_grid_poster_t22.0s.png; slides/ACT II/media/PROVENANCE.json); MEDIA_MANIFEST.json entry V9.
- Outcomes: weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP2/REPORT.md §D; WP2/loop_priv.json and loop_sens_distinct.json rows prpl_counter_H_AA_cooking-future_{A,B}_{Never,ProbeMove}_s100 (C_H 0.0/7.0, 6.0/4.0; M_h 0.063618/0.063618, 0.057611/0.039954).
- Action records (gitignored run output, homeostasis@0dca140): experiments/w11/p4/runs/wp2/priv/privileged/prpl_counter_H_AA_cooking-future_{A,B}_Never_s100/resident_actions.jsonl; runs/wp2/sens_distinct/sensor/prpl_counter_H_AA_cooking-future_{A,B}_ProbeMove_s100/resident_actions.jsonl and summary.json; v1 run used for V9: runs/wp2/sens_distinct_cont_v1/sensor/… (records identical to v2.2).
- Code (homeostasis@0dca140): experiments/w11/p2/hh2/policy.py#ProbeMove; hh2/resident.py#maybe_correct, #put_back; hh2/meter.py (C_H, ΔE_H).

=== 2-2
SAY
This brings us back to the two human-centered outcomes we discussed previously.
The first one is Human Effort.
Rather than evaluating only whether the robot successfully moved an object, we look at what the human actually had to do afterwards.
Did they need to search for something, retrieve it again, clear the workspace, or recover from a disrupted activity?
We compare this work with the corresponding no-intervention scenario. Higher is better.
The second outcome is Preference Burden.
It measures how long the environment remains inconsistent with the resident's acceptable arrangements.
Even if I never need to retrieve the spice again, I may still dislike where the robot has put it. Lower is better.
So the first outcome measures consequences for human activities, while the second measures personalized arrangements over time.
We keep these outcomes separate rather than immediately combining them into a single reward.

UNDERSTAND
这页恢复 W07 的两个 outcome（W07 Notion "From Tidying to Helping"，是 ΔE_H 和 M_h 的 design of record；实现在 hh2/meter.py，WP6 确认公式没有改）。slide 上是简化的 single-scenario 形式，完整定义如下：
(1) C_H(π; ω) = Σ_k ( t_k^find + t_k^retrieve + t_k^clear + t_k^recover )
   - π = robot 的 intervention policy；ω = 一个 matched exogenous human-task scenario（同一个 household、同一组 sampled intentions、同一 horizon）。
   - k 遍历 resident 的每个动作区间；只累加四类：find（找东西：走过去+看）、retrieve（找到后拿回来）、clear（为后续步骤清空区域）、recover（纠正/恢复被打乱的东西）。
(2) ΔE_H(π) = E_ω[ C_H(π_0; ω) − C_H(π; ω) ]，π_0 = Never（不干预）。正数 = robot 让 resident 少做了事。
(3) D_h(X_t, c_t) = (1/|O|) Σ_{o∈O} g_t(o) · 1[ ℓ_t(o) ∉ Θ_h(o, c_t) ]
   - X_t = t 时刻所有物体的摆放；c_t = 当前 activity context；O = 被评估的物体集合（这里 spice、bowl，|O| = 2）。
   - ℓ_t(o) = 物体 o 当前的位置；Θ_h(o, c_t) = 这个 household 对 o 的 acceptable placement set（可以有多个，不等于 habitual 那一个，见 1.4）。
   - g_t(o) = 1 表示"此刻对 o 有 resting-arrangement expectation"：resident 没有拿着它，也没有未完成的 activity 需要它。
   - 所以 D_h ∈ [0, 1] = 此刻"应该已经放好、但不在可接受位置"的物体比例。
(4) M_h(π) = E_ω[ (1/T) ∫_0^T D_h(X_t^π, c_t) dt ]，越小越好。后面的图用 ΔM_h = M_h(Never) − M_h(π)，正数 = 改善。ΔE_H 和 ΔM_h 都是"正 = 比 Never 好"。

Human Effort 的实现（hh2/meter.py，简化）：
    EFFORT_CATS = ("find", "retrieve", "clear", "recover")
    by = {}
    for r in recs:
        by[r["category"]] = by.get(r["category"], 0.0) + r["duration_s"]
    c_h = sum(by.get(c, 0.0) for c in EFFORT_CATS)
- recs = 这个 episode 里 resident 完成的 action records（evaluator 侧的 ground truth；robot 看不到）。每个 record 有 category 和 duration_s（由 declared TimeModel 决定：walk 1.0 m/s、inspect 4 s、take 3 s、put 3 s）。
- by = 每个 category 的总时长；by.get(c, 0.0) 表示某个 category 还没出现过时从 0 开始。
- 只有四个 approved category 进入 C_H；普通 activity（做饭本身）、idle、以及 habitual tidy（resident 自己的日常收拾）都不计入。
- Illustrative example（不是实验数据）：records = [find 4.0 s, retrieve 3.0 s, activity 60.0 s] → C_H = 7 s，不是 67 s。
- 为什么一定要 matched Never：C_H 的绝对值包含这个 scenario 本身就需要的 clear/recover（例如 2.1 的 Future B Never 本来就有 6 s recover），只有和同一 ω 的 Never 相减才是 robot 造成的变化。代码里 paired 比较检查 intentions hash、evaluation horizon 和 cleanup reaction 一致；这些检查只保证"同一个 scenario"，不能自动排除所有 confounder（例如不同动作序列导致的 RNG 消耗差异、horizon 截断）。

Preference Burden 的实现：
    def g(self, obj):          # hh2/resident.py#Resident.g
        return int(obj not in self.holding and not self.needed(obj))
- needed(obj) = 还有未 released 的 activity commitment 需要这个物体（例如做饭中途离开、之后还要用的 spice）。
- 所以暂时停放（parked）但还需要的物体 g = 0，不算 violation：resident 自己中途放在 prep 的 spice 不应该被当成"乱放"。
- g 只读 resident 的 private activity state，和 robot 的动作无关。
分段常数积分（简化 pseudocode，meter.py 的真实结构相同）：
    for i, s in enumerate(snaps):
        t1 = next_snapshot_time_or_horizon
        dt = max(0.0, t1 - s["t"])
        d, per = rec.d_of(s)
        area += d * dt
    M_h = area / T
- snaps = 摆放状态每次变化时的快照（evaluator 侧）；在两个快照之间 D_h 不变，所以积分 = Σ D_h × 持续时间。
- d_of(s) 返回该快照的 D_h（以及每个物体的分解 per）；area = ∫ D_h dt（单位：秒）；除以 T 得到平均的 normalized violation exposure（无单位）。
- Illustrative calculation：2 个物体、T = 60 s、一个 released 的物体在不可接受位置 20 s → M_h = (0.5 × 20)/60 ≈ 0.167。0.167 是平均 violation 比例，不是 0.167 秒。
- 真实例子（2.1 的 H_AA Future B Never）：integral_D = 276.5 s（spice 252.7 s + bowl 300.4 s，再除以 |O| = 2），T = 4800 s → M_h = 0.0576。

Slide 上的图：左边画 resident 去 remembered location → 不在（✗）→ 去别处找到（这就是 find + retrieve 的物理含义），下面四段时间条 Find·Retrieve·Clear·Recover = C_H 的组成。右边画 spice 停在不可接受的位置，绿色虚线 = acceptable 区域（和 1.4 同一个 convention），下面 D_h(t) 的分段常数曲线，阴影面积 = 积分。

LIMITS
- 两个 metric 都依赖 scripted resident 和 authored households：它们描述的是"在模型假设下的后果"，不是 human-subject validation。
- C_H 刻意不包含 nominal activity 和 habitual tidy（Ruby 2026-12-03 的决定）；所以它不是"所有人类工作"。
- TimeModel 秒数是 declared，不是 calibrated。
- 不把两个量合成 scalar reward，也不说它们可以互换（2.4 会显示它们会冲突）。
- 斜体的公式是 single-scenario 简化（没有写 E_ω）。

ADVISOR QUESTIONS
Q: Why exclude habitual tidy from effort?
A: Tidy is what the household does anyway; counting it would reward a robot for doing chores the resident does not experience as extra work. It is reported beside C_H as a diagnostic (tidy_s_not_in_eq1). The cost is a blind spot: some corrections land in tidy (2.4).
Q: Why not a single reward?
A: The two outcomes measure different things and can disagree (2.4: non-acceptable placement saves effort but increases burden). How to trade them off is a household-specific choice we have not modelled.
Q: Does D_h count an object that is still being used?
A: No. g = 0 while the resident holds it or an unfinished activity needs it.
Q: Is M_h in seconds?
A: No, it is a time-averaged fraction of objects in violation (dimensionless). The integral is in object-seconds before normalisation.

SOURCES
- CONTEXT/sources/2026-11-09_notion_from-tidying-to-helping.md §A–B (eq. 1–5, design of record).
- homeostasis@0dca140 experiments/w11/p2/hh2/meter.py (EFFORT_CATS, c_h, d_of, piecewise integral); hh2/resident.py#Resident.g, #Resident.needed.
- Real example: homeostasis@0dca140 experiments/w11/p4/runs/wp2/priv/privileged/prpl_counter_H_AA_cooking-future_B_Never_s100/summary.json (burden.integral_D_s 276.531, T_s 4800, M_h 0.057611).
- Decision "tidy not in C_H": sessions/2026-12-03_research_p2-decisions-ab.md (Ruby 12-03).

=== 2-3
SAY
Since we do not have our final learning method yet, I don't think it makes sense to perform a conventional method comparison at this stage.
Instead, I wanted to investigate whether our evaluation can distinguish different types of intervention consequences.
For WHEN, we deliberately move an object too early, when it is still needed; move it after the resident releases it; or move it much later, after the activity has already ended.
For WHERE, we can select the habitual location, another acceptable location, or a location that the resident does not accept.
Within each matched comparison, we preserve the household and human intentions and change only the robot intervention.
These probes deliberately use private information to specify the intervention conditions.
They are not our actual online decision-making policies.
Their purpose is to investigate how different intervention choices affect our two human-centered outcomes.

UNDERSTAND
这是 metric-validation 的实验设计（WP6），不是方法比较。每个非 Never 的 arm 都是 evaluator-specified diagnostic probe：
    tier = "diagnostic_probe(evaluator-specified; reads resident private state)"
它读 resident 的 private activity state（needed / released / cleanup 是否开始），所以它不是合法的 online policy，也不是 learned policy；它的作用是在"已知的时刻"放一个已知类型的 MOVE，看 W07 meter 是否给出可区分的结果。触发条件和目的地在跑之前（2026-12-04）就写死在 p4/probes.py，没有根据结果调。

WHEN triggers（第一个满足条件的 robot epoch；目标物体必须在 workspace 上）：
- Premature：
      fire = on_ws and r.needed(o) and o not in r.holding and r.zone != self.wz
  on_ws = public observation 显示目标 o 在 workspace placement；r.needed(o) = 仍有未完成的 activity 需要它；o not in r.holding = resident 没拿着；r.zone != self.wz = resident 不在 workspace zone（activity suspended / 离开了）。即："还要用，但人暂时走开了"。
- Timely：
      fire = on_ws and r.g(o) == 1 and not started_cleanup
  g = 1 = 已 released（没拿着、没有 activity 需要）；started_cleanup = resident 自己的 cleanup 已经开始。即：released 之后、resident 自己收拾之前。它不保证是"最优时刻"或"最大收益"。如果 released 的那个 epoch 物体已经不在 workspace，就记 missed，不强行 MOVE。
- Delayed：
      DELAY_S = 1200.0
      if ends and t - ends[0] >= DELAY_S:
          if on_ws and r.g(o) == 1:
              fire = True
  ends = activity complete / abandon 的时间；activity 结束 20 min 之后、物体仍在 workspace 且 released 才 MOVE；否则（household 自己已经收拾了）记 missed。Delayed 只测了 habitual destination（slide 上 "habitual only"），所以不是完整的 3×3。
  透明的设计修正：最早的 delayed 定义是 "released 后 ≥ 15 min"，但它会在 Future B 的 clearing step 之前触发，不符合 GO 里 "missed opportunity" 的定义；在解读结果之前改成 "activity 结束后 ≥ 20 min"。v1 的输出保留（WP6 SOURCES.json），这一点要主动说。
- slide 上 "Released"（物体层面：spice 不再被需要）和 "Activity ended"（activity 层面）是两个不同的事件：同一个物体可以在整个 activity 结束前就 released（例如 Future B 后面还有 clearing step）。

WHERE classes（p4/probes.py#where_classes）：
    th = profile.theta(obj, ctx)
    habitual = th[0]
    acc = [d for d in destinations if d in th and d != th[0]]
    non = [d for d in destinations if d not in th]
- destinations = robot 能放的地方（这里 COUNTER_RIGHT、SIDE_COUNTER）。habitual = Θ 的第一项（且是 robot destination）；acceptable non-habitual = Θ 里其他 robot destination；non-acceptable = 不在 Θ 里的 robot destination。
- 某个 household 没有对应 class 的 destination 就记 not applicable，不强行做。
- slide 下方就是 1.4 的两个 household：placement A "stores it away"（spice 只接受 SIDE_COUNTER）→ SIDE_COUNTER = habitual，COUNTER_RIGHT = non-acceptable；placement B "keeps it handy"（COUNTER_RIGHT, SIDE_COUNTER）→ COUNTER_RIGHT = habitual，SIDE_COUNTER = acceptable non-habitual。所以 non-acceptable 只存在于 placement A，acceptable non-habitual 只存在于 placement B。

完整实验矩阵：
- 4 authored households K_AA, K_AB, K_BA, K_BB = timing A/B × placement A/B（timing B：离开更久、future A 概率 0.3 vs 0.7、cleanup 概率 0.5 vs 0.9）。
- 40 development seeds 140–179（每个 (household, seed) 的 intentions 相同 → matched）。
- 8 arms：Never；premature × {habitual, acceptable non-habitual, non-acceptable}；timely × {同三个}；delayed × habitual。
- 3 awareness：unaware（默认，robot 的 MOVE 不告诉 resident）、witnessed（resident 物理上在场时更新 memory）、informed（理想化的 diagnostic：MOVE 后 resident 的 memory 直接更新）。
- 2 search models：memory_first、context_v1。2 cleanup reactions：search（在原位置找不到就去找）、trust（找不到就假设 robot 放好了）。
- 4 × 40 × 8 × 3 × 2 × 2 = 15,360 个 T1 symbolic evaluation episodes。不是 15,360 个独立的真实 resident，也不是 15,360 次 embodied MOVE。
- Witnessed 有已知的 timing artefact：80/80 个 nominally witnessed 的 MOVE 都发生在 resident 已经开始走开之后（zone 只在走完时更新），所以 witnessed 不能当作"看见了"的证据。
- 下一页的 cells 只包含 applicable 且 probe 真的触发了的 episodes（例如 premature 在 Future B 从不触发，因为那时 spice 已 released；delayed 只在 household 自己没收拾时触发）。

LIMITS
- Symbolic diagnostic probes（T1）；probes 读 private state，不能被当作 policy 结果。
- 同一 activity family（Interrupted Cooking）、一个 target（spice）、authored households 和 declared TimeModel。
- 不同 arm 的 eligible scenario 子集不同（取决于 future branch、destination applicability、是否触发）。
- Delayed trigger 的定义在解读前修改过一次（已披露）。

ADVISOR QUESTIONS
Q: Why not compare methods?
A: We do not have the learning method yet. Before comparing methods we need to know whether the evaluation can tell different kinds of intervention apart; the probes are that test.
Q: Isn't reading private state cheating?
A: For a policy, yes. These are evaluator probes, labelled as such (tier diagnostic_probe), and they are never reported as policy performance.
Q: Why only habitual for delayed?
A: Delayed is the missed-opportunity condition; the question is whether the meters register a late but otherwise correct MOVE. Crossing it with WHERE would add cells without a new question.
Q: Were triggers tuned?
A: Declared before running; the one change (delayed v1 → v2) was made before interpretation, and the v1 output is kept.

SOURCES
- homeostasis@0dca140 experiments/w11/p4/probes.py (Probe.act triggers, DELAY_S, where_classes; module docstring = declared design).
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP6/REPORT.md (design, design change, benchmark audit); WP6/design_and_cells.json (15,360 rows, seeds 140–179).
- homeostasis@0dca140 experiments/w11/p2/configs/households_kitchen_p4.toml ([timing.A/B], [placement.A/B], [households]).
- WP3/REPORT.md (witnessing audit 80/80 mid-walk).

=== 2-4A
SAY
These are some representative outcomes from our controlled experiments.
Moving to the right means less human work, and moving upwards means less preference burden.
When the robot moves an object too early, the resident may need to search for and retrieve it again.
This creates additional human effort, even though the preference burden hardly changes.
A timely intervention to a habitual location can improve both outcomes.
But moving an object to a non-acceptable location may reduce human work while increasing preference burden.
There is also an interesting case where the robot chooses a suitable time and destination, but still creates additional work, because the resident does not know the object has been moved.
So the consequences depend not only on WHEN and WHERE, but also on the resident's knowledge of the intervention.
These are diagnostic outcomes, not the performance of different learning methods.

UNDERSTAND
图上每个点 = WP6 receipt_table.json 里一个 cell 的均值（不是单个 episode，也不是方法）。横轴 ΔE_H（秒，正 = 比 Never 少做事），纵轴 ΔM_h（正 = 比 Never 少 burden）。右上 = 两个都改善。四个点来自不同的 diagnostic condition，eligible scenario 子集也不同，所以不能连线，不能叫 Pareto frontier，也不能做差得到干净的 effect size（例如 +9.60 − 7.65 ≠ "non-acceptable 比 habitual 多省 1.95 s"）。
所有选中的 cell：search model = context_v1，cleanup reaction = search。
| Probe | Future | Awareness | n | ΔE_H [s] | ΔM_h |
| Premature, habitual ("Too early") | A | Unaware | 86 | −8.93 (sd 1.80) | +0.0001 |
| Timely, habitual ("Timely + habitual") | B | Informed | 74 | +7.65 (sd 1.79) | +0.0577 |
| Timely, non-acceptable ("Non-acceptable") | B | Informed | 34 | +9.60 (sd 0) | −0.0723 |
| Timely, habitual ("Unaware") | A | Unaware | 86 | −3.65 (sd 2.27) | +0.0504 |
n 不同的原因：86 = 4 个 household 里 Future A 的 (household, seed) 数（28+30+18+10）；74 = Future B 的数（12+10+22+30）；34 = 只有 placement A household（K_AA、K_BA）有 non-acceptable destination，且是 Future B。n 数的是 episodes，不是独立的人；很多 cell 几乎确定性（sd 来自 exogenous duration draw）。
机制：
- Too early：spice 仍被需要（g = 0），所以 burden 几乎不变；但 resident 回来时在原处找不到 → find + retrieve → effort −8.93 s。
- Timely + habitual（Future B, informed）：物体 released 后放到 habitual 位置 → resident 不需要自己清理/纠正（effort +）；物体更早处于可接受位置（burden +）。
- Non-acceptable（Future B, informed）：清空 prep 区域帮助了 activity（effort +9.60 s），但物体在不可接受位置待得更久（burden −0.0723）。注意：resident 后来自己纠正位置的工作被归为 habitual tidy（receipt 里 tidy +10.4 s），按 approved metric 不计入 C_H。所以 +9.60 s 绝不能说成"所有人类动作合计节省的时间"。
- Unaware（Future A）：时间、地点都对，但 resident 不知道 → 收拾时先去原来记得的地方看，找不到再去找 → −3.65 s。这是 shared-knowledge failure。
Construct circularity：resident 的 search/reaction 模型和 metric 的 category attribution 是同一批人写的；这些结果说明的是"在模型假设下，metric 如何响应"，不是对真实人类 effort 的经验验证。

LIMITS
- Selected symbolic probe means（T1），每个 cell 的 eligible subset 不同；不是 matched frontier。
- Scripted resident + declared TimeModel + authored households；construct circularity（见上）。
- C_H 不含 habitual tidy；non-acceptable informed 的 +10.4 s tidy 被排除在外。
- Informed 是理想化 diagnostic condition（见下一页）。
- 不是方法性能，不是 learned policy。

ADVISOR QUESTIONS
Q: Is this a Pareto frontier?
A: No. Each point is a different diagnostic condition with its own eligible subset; they are not alternatives on a common set of scenarios.
Q: Doesn't the non-acceptable point show that a wrong WHERE is good for effort?
A: Under the current attribution, yes — and that is exactly why we keep burden separate. The resident's later correction (+10.4 s) is classed as habitual tidy and excluded from C_H; we flag it as a blind spot of eq. 1, not as a benefit.
Q: Does the search model matter?
A: In single episodes almost not (4 of 66 cells differ, because START accesses happen before any MOVE). Across sessions it does: in the two-session check (K_AB + K_BB × 40 seeds, 80 matched pairs) a MOVE to an acceptable but non-habitual place costs 0.0 s the next day under memory_first (informed) but −7.5 ± 4.1 s under context_v1.
Q: Are these results validated by the embodied tier?
A: 12 embodied PRPLLab3D WHERE episodes (two destinations, privileged tier) reproduced C_H and M_h of their T1 counterparts in 12/12; that is tier consistency, n = 1 per cell, not a pattern estimate. SIDE_COUNTER is placed 7/7 but strict only 5/7.

SOURCES
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP6/receipt_table.json cells_context_v1 (arm, future, awareness, reaction = search): premature|habitual/A/unaware n 86 dE −8.93 dM +0.0001; timely|habitual/B/informed n 74 +7.65 +0.0577; timely|non_acceptable/B/informed n 34 +9.60 −0.0723; timely|habitual/A/unaware n 86 −3.65 +0.0504.
- Re-computed from homeostasis@0dca140 experiments/w11/p4/runs/wp6/rows.jsonl (15,360 rows, Never-paired by household/seed/future/search/reaction/awareness, intentions_sha asserted equal): same means; tidy difference +10.4 s for timely|non_acceptable/B/informed.
- WP6/REPORT.md (blind spots, benchmark audit); WP3/two_session_matrix.json + WP3/REPORT.md (two-session); WP6/embodied_where_probes.json (12/12).
- Plot coordinates use the receipt values above; native shapes (no chart object).

=== 2-4B
SAY
To isolate this issue more clearly, we can compare the same timely, habitual intervention under two resident-awareness assumptions.
When the resident is unaware of the MOVE, the intervention creates additional measured human effort: they first check where they left the spice, and then have to search for it.
When the resident is informed, that additional effort disappears under our current measurement convention.
However, the preference burden reduction remains identical.
So even a physically appropriate intervention may not be helpful if the robot and the human have different knowledge of the environment.
This is another reason why human–robot interaction matters to our problem.
These experiments also reveal where our effort attribution needs further refinement.
But if these consequences depend on the resident's future requirements and knowledge, how much of that information can the robot actually obtain?

UNDERSTAND
左上角的小图 = 上一页的 scatter，红圈 = Unaware 点；现在把它拆开看。
两个 cell 的条件完全相同：Future A、timely MOVE、habitual destination、context_v1 search、search cleanup reaction、各 86 个 eligible cases。唯一不同的是 resident awareness。
| Awareness | ΔE_H | ΔM_h |
| Unaware | −3.65 s | +0.0504 |
| Informed | 0.00 s | +0.0504 |
我核对了 pair identifiers：两个 cell 是同一组 86 个 (household, seed)，intentions_sha 相同，MOVE 时间和 destination 相同，每一对的 ΔM_h 完全一样。所以这是逐对 matched 的比较。
机制（hh2/resident.py#Resident.put_back，habitual cleanup）：
- Unaware：resident 的 memory 还是"我把 spice 放在 prep"。收拾时先去 prep 看（这一步被归为 tidy，不计入 C_H）→ 不在 → 按 search order 去找（walk + inspect，归为 find，计入 C_H）→ 在 habitual 位置找到 → 已经可接受，不用再搬。−3.65 是 86 个 case 的平均（64 harm / 22 neutral），这个 find 的时间。
- Informed：MOVE 发生时 resident 的 memory 被直接更新成新位置（on_robot_move 里的 diagnostic 分支）。收拾时直接走到新位置看一眼（tidy）→ 在 → 结束。没有 find → ΔE_H = 0。
- ΔM_h 相同：burden 只取决于物体实际在哪里、待多久，和 resident 知不知道无关。
- slide 上的路径是 conceptual illustration（画的是 placement A：habitual = side counter），不是测量到的轨迹；具体 household 的 habitual 位置可能是 COUNTER_RIGHT（placement B）。
为什么 informed 的 0.0 不是"resident 没做任何事"：
1. Informed 后走到新位置的额外 nominal walking 不计入任何 effort category（WP3 的 paired access diagnostic d_access 在 premature-informed cells 里是 −1.0 到 −1.8 s）。
2. 部分纠正工作被归为 habitual tidy 而被排除。
3. 在 evaluation horizon 结束时仍在进行的 effort interval 按 frozen convention 可能不计入。
4. 候选的 attr_v2（把失败的 expected-location look 也算作 find）只是 diagnostic，没有替代 approved W07 metric（它只改变 WHEN-error cells：premature +4 s）。
5. TimeModel 的时间常数没有用真实人类测量校准。
Witnessed 条件被省略：审计发现 80/80 个 nominally witnessed 的 MOVE 都发生在 resident 已经开始走开的时候（zone 在走完时才更新），所以它不是"看见了"的可靠证据。
Informed 是理想化的 diagnostic：它直接改 resident 的 knowledge，不是一个已实现的 notification / dialogue 系统（formal ASK / INFORM action 属于 ACT III）。

LIMITS
- Symbolic T1，86 个 matched case；scripted resident；conceptual paths。
- Informed ≠ 实现的通知机制；witnessed 有 timing artefact，已省略。
- Effort attribution 的已知盲点（上面 1–5）。
- 0.0 s 不等于 resident 没有额外物理动作。

ADVISOR QUESTIONS
Q: Are the two cells really paired?
A: Yes, verified per pair: same 86 (household, seed) pairs, same intentions hash, same MOVE time and destination; only the awareness flag differs. ΔM_h is identical pair by pair.
Q: So should the robot always tell the resident?
A: That is a design question for ACT III. Here we only show that shared knowledge changes the measured effort; informing has its own costs (interruptions) that we have not modelled.
Q: Why is the unaware cost only 3.65 s on average?
A: Some cases are neutral (22/86) and the search order and walking distances vary with household and seed; the time constants are declared, not calibrated.
Q: What about the witnessed condition?
A: Omitted: its current definition is a timing artefact (all 80 witnessed MOVEs happened mid-walk). It needs a physical definition before a learner relies on it.

SOURCES
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP6/receipt_table.json: timely|habitual / future_A / unaware / search: n 86, dE −3.65 (sd 2.27), dM +0.0504, help/harm/neutral 0/64/22; timely|habitual / future_A / informed / search: n 86, dE 0.0, dM +0.0504.
- Pairing check: homeostasis@0dca140 experiments/w11/p4/runs/wp6/rows.jsonl (same 86 (hid, seed), intentions_sha, move_t, dest across awareness).
- homeostasis@0dca140 experiments/w11/p2/hh2/resident.py#put_back (tidy look → find search), #on_robot_move (informed/witnessed memory update).
- WP3/REPORT.md (witnessing audit 80/80; attr_v2; d_access); WP6/REPORT.md (blind spots i–iii).

=== 2-5
SAY
While building the human loop, I encountered a problem that I think is quite important for the next stage of our research.
Previously, we mainly needed the robot to observe the scene before manipulating an object.
But now we also need the robot to obtain information about what the resident is doing.
This is much more difficult.
Here is one real instant from the replay. On the left is the evaluator's view of the physical arrangement: the resident is taking the spice.
The robot's own wrist camera, parked behind the resident, sees parts of the resident's body, and the resident's arm hides the bowl. Its person detector reports unknown.
The external corner camera sees over the resident and detects the person.
But even if it detects both the resident and the objects, that does not tell us what interaction is happening.
So I think we need to distinguish person visibility and detection, object visibility and identity, and human–object interaction evidence.
These are not the same problem.

UNDERSTAND
三个画面是同一个 instant（V1 第 2 个 moment，household t = 2.4 min，resident 正在 take spice），来自同一帧（V1 MP4 frame 225）的三个非破坏性 crop：
- Evaluator view = EGL 渲染的 evaluator overview（simulator truth，不是 robot sensor；画面左上角的黄色标签也这么写）。
- Onboard view = robot 停在 P_back（resident 身后约 1 m，面向 counter）时 wrist camera 的图像（O0/O2/O4 的 onboard 视角），图下是 frozen detector 的输出："person UNKNOWN (fov)"、"4 object instance(s)"。灰色的大块是 resident proxy 的头和手臂；红圈处手臂挡住了蓝色的 bowl（只露出一条边）。
- External view = 声明的外部 corner RGB-D（高 1.95 m，在 pantry 一侧）的图像：person DETECTED、2 object instances。
为什么这是一个科学问题（不是 perception engineering 细节）：
- 以前的 perception 目标：manipulation 前估计目标物体的当前 pose。
- Homeostasis 现在需要：关于人类行为的 temporal evidence——物体什么时候被用、被放回、被移走、放在哪里（placement habits），以及推断哪些 activity 还没结束。这些都是 WHEN/WHERE learner 的输入。
PRPLLab3D 的相机几何（WP1 §A，PyBullet AABB probe）：
| base camera | 0.335 m 高，向下 pitch 约 45°（看不到 0.828 m 的台面） |
| countertop | 0.828 m |
| wrist camera（declared "observe" arm configuration） | 1.26 m |
home arm configuration 下 wrist camera 看到的是 robot 自己的 base，所以用了一个声明的抬臂 observe configuration（从小的 FK grid 选的），从 P_back 能看到 5/5 个台面 slot。
Geometric visibility ≠ successful detection：
- 在 O0（onboard 固定 P_back）里，人在场的 55 个 capture 中 person detected = 0/55；但这不代表画面里没有人——proxy 在画面里有 28k–90k pixels。原因是 frozen A5 detector 是按 Shelf3D+ 2–3 m 距离标定的，在 PRPL kitchen 的近距离（0.8–1.2 m）不匹配。这是我们实现的限制、一个 confounder，不是 onboard camera 的根本限制。
- External corner/ceiling：9/9 present cases detected。
静态研究里的其他观察（WP1 §C，16 个 declared scenes × 5 viewpoints）：
- resident 的遮挡会挡住不同的台面 slot（取决于站位：front-left / front-right 时 P_back 看不到 prep slot）。
- 贴在一起的物体会合并成一个 depth cluster（所有视角）；相距 3 cm 时只有斜视的 P_right 会合并。
- 被拿在手里的物体，当前 observer 从来不报告（held-object inference unsupported）。
- External view 减少了被测试的遮挡问题。
- resident proxy 不是真实的 articulated human。
"Person ≠ Object ≠ Interaction"：看见人（person）、知道哪个物体在哪里（object identity）、知道人对物体做了什么（interaction / event）是三个不同的问题；一个能回答第一个问题的相机不一定能回答后两个。

LIMITS
- Replay（timestamp-aware acquisition replay），不是 concurrent simulation：resident 不会对 robot 的观察动作做出反应。
- 一个 kitchen、两个 cube proxy、declared mounts；detector 的近距离不匹配是 confounder。
- 没有量化真实人手的遮挡、safety 或 annoyance。
- External camera 是 infrastructure + privacy 假设（它持续看见人）。

ADVISOR QUESTIONS
Q: Is the onboard camera fundamentally worse?
A: No such claim. Its 0/55 person detections come from a detector calibrated for 2–3 m on Shelf3D+; the person is clearly in view. A recalibrated detector or a different park pose could change this.
Q: Is the evaluator view something the robot has?
A: No. It is simulator truth used to show the arrangement; it never reaches the observer.
Q: Why does the onboard panel report 4 object instances with 2 objects present?
A: The panel shows the per-frame depth-instance count, which is not identity. In this instant, with the resident in view, it reports 4 clusters for 2 objects (moment m00 without the resident reports 2); I have not attributed each extra cluster. Identity is assigned later by the tracker.
Q: Would an articulated human change this?
A: Likely the details (hands, held objects), not the distinction itself. We have not tested it.

SOURCES
- Media: weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/media/V1_observation_comparison.mp4 sha256 8ebdb15b83a703ced25ef71acd8dae8cd838f7107a680f67ea862d68e65c31b2, frame 225 (moment m02, mid-hold) decoded to slides/ACT II/media/V1_observation_comparison_m02_f225.png (PROVENANCE.json); crops (px, 1920×1080): evaluator (0, 90)–(1280, 810), onboard (8, 818)–(478, 1059), external (964, 818)–(1434, 1059).
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP1/REPORT.md §A (geometry, cameras), §C (static occlusion study), §D/E; WP1/wp1_table.json (O0 person_detected 0/55, O3 55/55); WP1/static.json.
- homeostasis@0dca140 experiments/w11/p4/kitchen_rig.py, obs_configs.py (POSES, EXTERNAL corner), hh2/perception_core.py.

=== 2-6A
SAY
To investigate this issue, I compared several ways of obtaining observations from the same kitchen activities.
The first option is to keep the robot at a fixed observation pose.
The second is to move it between two viewpoints at every observation epoch.
I also tested a bounded adaptive routine, where the robot changes its viewpoint only under certain observation conditions.
Finally, I compared these approaches with a fixed external RGB-D camera.
Under the tested configurations, moving the robot more did not necessarily provide more useful information.
For example, the two-view routine corresponds to approximately 114 meters of estimated robot travel over an 80-minute activity session, but recovers fewer matched events than the fixed onboard view.
The fixed external camera recovers more event evidence without requiring the robot itself to move for observation.
This matters because a robot intended to help the resident should not necessarily have to move around them continuously just to collect information.
Of course, this is a replay-based feasibility study, and our current onboard detector has limitations.
It does not establish that active observation is fundamentally inferior.
But it motivates us to reconsider the sensing infrastructure and physical setting we should assume.

UNDERSTAND
实验设计（WP1）：
- 4 条录好的 Interrupted Cooking traces：H_AA / H_BB × seeds 100 / 101，每条 80 min。resident traces 是在 T1 环境里用 Never 生成的。
- 用真实的 PRPLLab3D RGB-D 渲染 replay：在每次相机采集的时间戳上，重建该时刻的 resident 和物体，再渲染 robot 或外部相机看到的图像。
- 不是 concurrent robot–human physics：resident 不会对 robot 的观察移动做反应；robot 被放到指定的采集 pose，旅行代价用 declared kinematics 估计。
Conceptual pseudocode（简化，不是逐行代码）：
    trace = record_resident_activity()
    for config in observation_configs:
        schedule = build_capture_schedule(config)
        for t, camera_pose in schedule:
            state = world_at(trace, t)
            rgbd = render(state, camera_pose)
            obs = perception(rgbd)
            history.append_observation(obs)
- trace = 事先录好的人类动作（evaluator 侧；包含 zone track、物体 change_log、action records）。
- schedule = 什么时候、在哪个 pose 采集（O1 的两点路线会因为移动时间改变实际采集时间戳）。
- world_at(trace, t) = 在 t 时刻重建 evaluator 侧的状态（resident 在哪、每个物体在哪），只用于渲染。
- robot 收到的是渲染出来的 RGB-D，不是 private trace。
- perception(rgbd) = 共享的 perception core（A5 人检测 + A4 depth instances + identity tracker v2.2），产生 public observation。
- history = PublicHistory，存 observation-derived events（appeared / disappeared / relocated / resident_left 等）。
观察配置（obs_configs.py；没有 learned observation action）：
- O0 fixed onboard：robot 停在 P_back (0.30, 0.20, π/2)，每 60 s 采 base + wrist；没有观察移动。
- O1 two-view routine：每个 epoch 访问 P_left (−0.45, 0.65) 和 P_right (0.95, 0.75)（近的先去），各采一次。
- O2 bounded adaptive：O0 + 每个 epoch 最多 1 个额外侧视角，只在 PUBLIC trigger 下：
      if resident_detected and object_uncertain:
          request_extra_view()
      elif object_last_seen_age > 300:
          request_extra_view()
  （简化；真实输入只来自 robot 自己的 observation 和 tracker memory）；预算：每 80 min 最多 20 个额外视角，之后回到 P_back。这是 diagnostic routine，不是 learned active-perception policy。
- O3 fixed external corner RGB-D（声明的基础设施，(−0.12, 1.05, 1.95) 看向台面中心 (0.30, 1.60, 0.83)，60° FOV），每 60 s。
- O4 = O0 + O3 同一时刻（slide 上没画，结果和 O3 一样 40/48）。
Declared kinematics（只用于代价估计）：base 0.5 m/s、rotation 1.0 rad/s、arm reconfiguration 2.0 s、capture 0.5 s。
报告的旅行和观察时间（每 80 min session 的平均）：
| Fixed onboard | 0 m | 40.5 s |
| Two-view | 113.7 m | 438 s |
| Adaptive | 18.8 m | 142 s |
| External | 0 m | 0 s |
External 的 0 指 robot 侧的观察移动/采集开销，不是外部传感器的计算为 0。Two-view 的观察开销约占 80 min 的 9%（438 s / 4800 s）。这不是测量到的人类 annoyance 或中断时间。
事件分母：4 条 trace 共 48 个 non-use events，类型（wp1_table.json）：retrieve 8、park 14、leave 10、resume 6、put-back 6、relocate 4（这些 trace 里没有 clear 类型的事件）。另有 use events——没有实现的 direct recognizer，所以不在 48 的分母里。注意：wp1_table.json 里 use events 的数目是 14，WP1 REPORT 写的是 16；以 receipt 表为准（14）。
三个 observability level：
- Geometric：事件进行期间，相关像素（人 + 物体）在某个 capture 里可见。
- Informative：observations 包含可能相关的直接或 before/after 证据（例如前后两次 capture 里物体位置变了且可见）。
- Recognised：observation-derived public event 满足 evaluator 的匹配规则。slide 上的数字是 recognised。
匹配机制（obs_study.py#levels，简化 pseudocode）：
    if ev["family"] == "use":
        rec = None
    else:
        rec = any(e["type"] in fam
                  and ev["t0"] < e["t"] <= t_hi
                  and same_object_or_zone(e)
                  for e in pub)
- ev = 一个 ground-truth human–object event（从 resident action records 生成：type、family pickup/putdown/leave/use、obj、t0、t1）。
- pub = 这个配置产生的 public events。
- fam = 该 family 可以接受的 public event 类型：pickup ← {disappeared, held_inferred, relocated}；putdown ← {appeared, put_down_inferred, relocated}；leave ← {resident_left}。
- 时间窗：事件开始之后、到事件结束后的下一次 capture（t_hi）为止。
- 物体一致（或 leave 事件要 workspace zone 一致）。
- 例子：一个 "disappeared" 或 "relocated" public event 可以作为 pickup 的证据。
这不是完整的 activity classification，也不是独立的 event precision/recall 评估。
解读：two-view 结果较差的可能原因——物体遮挡、斜视角下 cluster 合并、采集时间戳改变、identity association、近距离 detector 不匹配；实验没有分离这些因素各自的影响。
受限的结论：被测试的观察移动 routine 没有带来足以抵消其估计观察旅行的事件覆盖提升。不能说更好的 active-perception 策略也不行。

LIMITS
- RGB-D replay（resident 不对观察移动做反应）；costs 来自 declared kinematics，不是执行的 robot 轨迹。
- 60 s sampling；distinguishable objects（lookalike 物体在所有配置下手持后都变成 ambiguous，recognised 6–18/48）。
- Onboard detector 的近距离不匹配是 confounder。
- 4 条 trace、一个 kitchen、两个 cube proxy；proximity 不是 annoyance。
- 外部相机 = 安装 + privacy 假设。

ADVISOR QUESTIONS
Q: Doesn't this just show your onboard detector is bad?
A: Partly — the detector mismatch is a confounder we name. But the two-view routine also loses events through occlusion, merging and shifted capture times, and it pays 114 m of travel for that; the conclusion is bounded to the tested routines.
Q: Is the external camera a realistic assumption?
A: It is an infrastructure and privacy assumption (it sees the person continuously). Whether it is acceptable is a question for the setting we choose in ACT III.
Q: Why 48 and not all events?
A: Use events have no implemented recogniser, so they are excluded; 48 = all non-use events in the four traces.
Q: Was the robot actually driving?
A: No. Travel is estimated from declared kinematics in a replay; nothing was executed.

SOURCES
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP1/REPORT.md §B (configs), §D/E (table), interpretation; WP1/wp1_table.json distinct.{O0,O1,O2,O3}.events_nonuse.recognised = 32, 23, 32, 40 (n 48) and cost_mean_per_80min (base_m 0, 113.69, 18.8, 0; declared_observation_s 40.5, 437.98, 141.98, 0); events_by_type (use n 14).
- homeostasis@0dca140 experiments/w11/p4/obs_configs.py (POSES, EXTERNAL, KIN, CONFIGS, o2_trigger), obs_study.py (world_at, schedule, gt_events, levels, PUB), kitchen_rig.py.
- Top-down panels drawn from the declared poses (P_back, P_left, P_right, corner eye and target, COUNTER_FRONT standing position) on the prpl_kitchen_p4 counter geometry.

=== 2-6B
SAY
Another important factor is observation frequency.
When we keep the external camera in exactly the same position and increase the observation frequency from once every 60 seconds to once every five seconds, the number of matched non-use events increases from 40 to 48.
So camera placement is only part of the problem.
The temporal sampling of observations also determines what information the robot can obtain.

UNDERSTAND
这是同一个外部 corner 相机、同一个 pose，只改变 sampling interval（O3 vs O3-5s）。它比"onboard 60 s 对比 external 5 s"更干净，因为只有一个变量在变。
| Sampling | matched non-use events | objects identified | views per session | processing time |
| 60 s | 40/48 | 510/622 (82 %) | 81 | 18.2 s |
| 5 s | 48/48 | 7363/7363 (100 %) | 961 | 214.5 s |
- 48/48 是所有 non-use events 都被 recognised；use events（14 个）仍然没有 direct recognizer，所以 5 s 结果不能说成"完整理解了人类活动"。
- Distinguishable objects 是必要条件：用 KinDER 默认的相同外观 cube 时，resident 拿过两个物体之后 identity 就丢了（报告 ambiguous，0 个错误报告），即使 5 s 采样也只 recognised 18/48。
- 处理代价：views 81 → 961，processing 18.2 → 214.5 s（约 12×）；这是本实验的处理统计，不是测量的真实 robot latency。
- 支持的结论：在被测试的外部相机 + distinguishable objects 条件下，更频繁的 sampling 提高了被评估的事件覆盖。

LIMITS
- Replay；distinguishable objects；use events 不支持；处理时间是实验统计。
- 一个 camera pose、4 条 traces。

ADVISOR QUESTIONS
Q: Does 48/48 mean the robot understands what the resident did?
A: No. It means every non-use event had a matching observation-derived public event. Use itself is not recognised, and identity relies on distinguishable objects.
Q: Is 5 s the right rate?
A: It is the one we tested; the minimum rate a WHEN/WHERE learner needs is an open question for ACT III.

SOURCES
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP1/wp1_table.json distinct.O3 (events recognised 40/48, obj_identified 510/622, views 81, processing_wall_s 18.15) and distinct.O3-5s (48/48, 7363/7363, 961, 214.46); lookalike.O3-5s (recognised 18/48).
- WP1/REPORT.md §D/E and interpretation 2 ("sampling rate dominates").

=== 2-7A
SAY
Let me give a very simple example of why temporal sampling matters.
Suppose the robot observes the spice at 120 seconds and observes it again at 180 seconds.
In both observations, it is in exactly the same place.
Can we tell from these object arrangements whether the resident used the spice in between?

UNDERSTAND
这一页故意很空：只有两个相同的物体摆放（120 s 和 180 s 的两次 60 s capture），中间什么都没有。先让听众自己感受信息的缺失，下一页再揭示。
来源是 obs_study.py#micro_use_and_return() 里声明的 micro-trace（不是随机生成的）：初始 spice 在 COUNTER_LEFT 的 prep slot，bowl 在 COUNTER_LEFT 的 park slot。两次 capture 时的物体摆放完全相同。
注意：两次 RGB-D observation 并不在所有方面都相同——180 s 时 resident 正在离开（175–205 s 走回 AWAY），在外部相机里可见（该帧 detector 报告 4 个 object instances）。相同的是物体的摆放（bracketing object arrangements）。slide 上说的是 object snapshots。

LIMITS
- 声明的 micro-trace（replay），不是统计结果。
- 只有物体摆放相同；其他可观察信息（人是否在画面里）可能不同。

ADVISOR QUESTIONS
Q: Is this example cherry-picked?
A: It is a declared test trace designed to isolate the sampling question; the aggregate result is the previous slide (40/48 vs 48/48).

SOURCES
- homeostasis@0dca140 experiments/w11/p4/obs_study.py#micro_use_and_return (change_log, records, zone_track).
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP1/REPORT.md ("Use-and-return micro-trace"); WP1/wp1_table.json distinct.O3.micro_use_and_return; media V2_observation_motion_missed_events.mp4 (micro panel, reference only).

=== 2-7B
SAY
In this example, the resident takes the spice, uses it for twenty seconds, and returns it to exactly the same place.
With one observation every minute, the robot sees the same object placement before and after the interaction.
Even if both placement observations are perfectly accurate, they do not tell us whether the spice was used in between.
With more frequent observations, the robot can recover more evidence of the pickup and put-back.
But our current system still cannot directly recognize the use itself.
So the problem is not simply how accurately we estimate the current world state.
It is also whether we obtain the events that are relevant to learning the resident's behavior over time.
This motivates a question about how we should define the initial physical setting of our research.
Instead of simultaneously solving whole-home observation, activity recognition, navigation, and manipulation, perhaps we should focus on a smaller workspace while preserving the core WHEN and WHERE learning problem.

UNDERSTAND
中间的插图 = 145 s 时的真实 simulated state（evaluator 侧，不是 robot 的 observation）：resident 手里拿着 spice，prep slot 是空的（虚线）。下面时间轴上的三段区间严格按 micro_use_and_return() 的 action records 画（相对时间比例正确）：
| Take | 133 s | 136 s |
| Use | 136 s | 156 s |
| Put down | 156 s | 159 s |
真实的物体状态变化（change_log）：
    change_log = [
        {"t": 136.0, "obj": "spice", "placement": "HELD"},
        {"t": 159.0, "obj": "spice", "placement": "COUNTER_LEFT", "slot": "prep"},
    ]
- t = 状态变化完成的时间（秒）；obj = 物体；placement = 之后的位置（HELD = 在 resident 手里）；slot = 台面上的具体 slot。
- take 在 136 s 完成，spice 进入 HELD；put down 在 159 s 完成，回到原来的 prep slot。所以 120 s 和 180 s 的物体摆放完全相同。
- resident 的 zone track：100–130 s 从 AWAY 走到 COUNTER_FRONT，130–175 s 在台前，175–205 s 离开。
两行 sampling：
- 60 s sampling：只有 120 s 和 180 s 两次 capture，中间 "no capture"——take / use / put back 在任何 60 s 配置下连 geometric 都观察不到。
- 5 s sampling：120, 125, …, 180；其中 140、145、150、155 落在 HELD 区间里（红色）。这让中间证据变得可得：O3-5s 在这个 micro-trace 上 recognised 了 pick-up 和 put-back（通过前后 capture 的 bracketing evidence）和 leave；use 是 geometric/informative 可见，但没有 recognizer（unsupported）。
- 所以红色的 "captures while held" 指"这些 capture 发生在物体被拿着的时候"，不是"robot 识别出了 held 或 use"——current observer 不支持 held-object recognition 和 use recognition。
对 WHEN learning 的含义：
    "No observed interaction" ≠ "No interaction occurred"
一个把这两者混为一谈的 learner，会高估物体已经 released 的概率，从而过早干预（2.4 的 Too early）。这是由观察证据引出的研究风险，不是已经实证的 learning-policy failure。下一步的 learning study 需要处理 observation coverage、missing events 和 temporal uncertainty（属于 ACT III：bounded kitchen 设定、外部相机、ASK/INFORM、7+7 天部署、censoring）。

LIMITS
- 声明的 micro-trace，replay；5 s 结果依赖 distinguishable objects。
- Held-object 和 use recognition 不支持。
- 风险是 motivated hypothesis，不是实证的 policy failure。

ADVISOR QUESTIONS
Q: Does the 5 s camera recognise that the spice was used?
A: No. It recovers the pickup and the put-back from bracketing captures; use itself has no recogniser in the current observer.
Q: Couldn't the robot ask the resident instead?
A: That is one of the options we want to discuss in ACT III (explicit feedback / ASK). This slide only shows what passive sampling misses.
Q: Why is this important for learning?
A: Because the learner's WHEN evidence comes from these events. Treating missing observations as absence would bias it toward intervening too early.

SOURCES
- homeostasis@0dca140 experiments/w11/p4/obs_study.py#micro_use_and_return (records: take 133–136, use 136–156, put_down 156–159; change_log 136 HELD, 159 COUNTER_LEFT/prep; zone_track 100–130, 175–205).
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP1/wp1_table.json distinct.O3-5s.micro_use_and_return (pick-up recognised 1, use unsupported, park recognised 1, leave recognised 1) vs distinct.O3 (nothing recognised; leave geometric only).
- Media reference (not embedded): weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/media/V2_observation_motion_missed_events.mp4 sha256 929e75ba3704036ea195993f65dd180255c1437eac4cda287f5ea4b59b0daf0d (micro panel).
