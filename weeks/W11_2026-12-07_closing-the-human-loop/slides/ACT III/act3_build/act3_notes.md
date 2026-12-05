=== 3-1
SAY
Based on the observation experiments, I've been reconsidering the physical scope of our research.
Originally, we were thinking about a robot operating throughout the entire household.
But in order to study household-specific WHEN and WHERE decisions, do we really need to solve whole-home navigation, human tracking, arbitrary activity recognition, and all kinds of manipulation at the same time?
I think we may not.
My current preference is to start with a kitchen workspace and nearby places where objects can be stored.
Within this smaller workspace, we can still have multiple objects, different activities, temporary interruptions, personalized placements, and meaningful consequences of robot interventions.
For observation, one candidate setup is a fixed external RGB-D camera for monitoring object interactions, together with the robot's onboard local observation before manipulation.
This allows us to reduce some of the perception and navigation complexity without removing the fundamental Homeostasis problem.
I'd like to discuss whether this would be a reasonable initial research setting.

UNDERSTAND
这页的核心：缩小的是 physical setting，不是 problem formulation。保留不变的科学要素：personalization（每个家庭的 Θ_h 不同）、temporal uncertainty（WHEN：物体还会不会被用）、partial observability、intervention trade-off（ΔE_H 与 M_h 可能冲突）、limited observations and interactions、household-specific learning、sparse feedback。
状态：Ruby 在 2026-12-04 Phase IV GO 的 D1 已批准 "kitchen workspace + nearby storage" 作为当前主要的 embodied research setting（general formulation 保持不变，见 DECISIONS.md）。具体布局（wall-run vs island）、外部传感假设、identity 假设仍是讨论点。
右边放大的厨房 = 真实的 Phase IV kitchen binding（prpl_kitchen_p4，PRPLLab3D AABB 几何，俯视）：
| Region | Role | Current evidence |
| COUNTER_LEFT | preparation region（resident 的 workspace） | 现有 countertop manipulation（CounterPick；P3 30/30，P4 sensor 7/7 strict） |
| COUNTER_RIGHT | resting region | 现有 countertop manipulation（同上） |
| SIDE_COUNTER | nearby open storage（水池右边第二块台面） | placed 7/7，strict 只有 5/7（两次各有一个 collision-reverted step），不能说成 fully reliable |
| DRAWER | closed storage | symbolic only（没有开关抽屉的 skill；只给 resident 用） |
注意 binding 区别：ACT I 的 V6 和 ACT II 的 V9 来自更早的 P3 binding，那里 COUNTER_RIGHT 是 storage；这里（P4 kitchen binding）COUNTER_RIGHT 是 resting region。
图上元素：spice（粉）+ bowl（蓝）在 prep；resident 站在 COUNTER_FRONT (0.15, 1.02)；外部 RGB-D 在 pantry 一侧高 1.95 m 的 corner mount (−0.12, 1.05)，朝台面中心 (0.30, 1.60)，60° FOV（图上 icon 画在 eye point 左边，避免和 resident 重叠；FOV 的顶点是真实位置）；robot 的 "candidate park pose" 是远离 resident 站位的一个候选停放位置（示意，不是已测试的 declared pose）；虚线 = robot 在 MOVE 前去台前做 onboard local look（WP2 用的就是 wrist camera 的 local look + 外部相机）。
Wall-run vs island（WP1 §C，只是 visibility probe）：
- island = render-only 几何，约 0.9 × 0.6 m；
- ceiling camera 在 resident 站在另一侧时能看到两个物体；
- 现有为 wall counter 调的 onboard observe configuration 最多只看到一个物体；island 需要自己的 onboard observe configuration；
- island 没有任何 manipulation 或 collision feasibility 验证。
所以 island 是 plausible alternative，不是实验证明更好的布局；推荐 wall-run kitchen 是因为它已有 manipulation 和 sensor-derived execution 证据。
外部传感的候选配置（PROPOSED，不是已批准的假设）：
    Elevated external RGB-D
    Sampling interval: approximately 5 s
    Onboard local look before manipulation
    Distinguishable objects
    Idle robot away from the workspace
为什么 replay 证据支持它：同一外部相机 5 s 采样 matched 48/48 non-use events、100% object identification（distinct objects）、robot 不需要为了观察而移动；onboard 两视角 routine 估计每 80 min 行驶 114 m 却只 matched 23/48。
反对意见（要主动说）：安装成本；privacy（它持续看到人）；仍有遮挡风险；处理开销（views 81 → 961，processing 18 → 214 s）；lookalike identity 未解决；direct use recognition 不支持；没有 concurrent observation-motion study（全是 replay）。另外 5 s 外部观察 replay 还没有和 sensor-derived manipulation loop 在一个完整的 longitudinal deployment 里整合过。不能说外部传感"解决了观察问题"。

LIMITS
- 场景缩小是 Ruby 批准的 scope 决定（D1）；外部相机、park pose、distinguishable objects 都是 proposed，尚未批准。
- 图中厨房没有作为一个完整的 sensor-derived longitudinal deployment 被验证过（WP2 sensor loop 是两物体 P3 binding；WP5 7+7 是 symbolic；embodied continuity 只有 3 sessions、privileged planning）。
- 不显示 robot 操作抽屉/柜子（不支持）。

ADVISOR QUESTIONS
Q: Does restricting the kitchen simplify away the scientific problem?
A: [recommendation] I don't think so: WHEN (temporal uncertainty about unfinished activities), WHERE (household-specific acceptable sets), partial observability and the effort/burden trade-off all remain inside one kitchen with multiple objects and activities. What we drop is whole-home navigation and tracking, which are not the Homeostasis question.
Q: Is a fixed external RGB-D camera an acceptable deployment assumption?
A: [open] It is the configuration our replay evidence favours, but it has privacy and installation costs. That is exactly one of the decisions I'd like your view on.
Q: Why not an island layout?
A: [verified + recommendation] We only have a visibility probe for it (render-only); manipulation and collision feasibility are unknown, while the wall-run kitchen already has strict countertop MOVEs.

SOURCES
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP1/REPORT.md §A (geometry, region table), §C (island visibility), recommendation + counterarguments; WP1/wp1_table.json (O3 vs O3-5s, O1 cost).
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP2/REPORT.md (sensor-derived loop, local look).
- weeks/W11_2026-12-07_closing-the-human-loop/docs/2026-12-04_phase4_evidence_dossier.md §3, §8.
- CONTEXT/DECISIONS.md 2026-12-04 (Ruby GO Phase IV, D1 kitchen workspace + nearby storage; general formulation kept).
- homeostasis@0dca140 experiments/w11/p2/configs/prpl_kitchen_p4.toml (regions); experiments/w11/p4/obs_configs.py (EXTERNAL corner).
- experiments/P4/media/V3_kitchen_scope.png inspected as reference only (not inserted).

=== 3-2
SAY
Once we have a more focused physical setting, the next question is what information the robot should actually learn from.
I think there are three complementary sources of information.
The first is passive observation.
The robot can observe how the resident normally uses objects, leaves them on the workspace, and puts them away.
The second is implicit interaction evidence.
After the robot moves an object, the resident may retrieve it again or move it somewhere else.
But this behavior does not necessarily tell the robot why the resident did it.
The third is explicit sparse feedback.
For example, the resident may occasionally tell the robot, "I was still using it," or "Please put it here instead."
These channels provide different kinds of information.
I think an interesting learning problem is how to combine them efficiently, rather than assuming that we can directly observe the resident's preferences.

UNDERSTAND
三个通道用同一个厨房画：区别只在信息来源。
(1) Passive observation（natural behavior）：外部相机看 resident 自己把 spice 放到 side counter。Illustrative example（不是实验数据）：
    Day 1: Spice → SIDE_COUNTER
    Day 2: Spice → SIDE_COUNTER
    Day 3: Spice → COUNTER_RIGHT
观察到的放置频率是关于 habitual behavior 的证据，但不能给出完整的 acceptable set（COUNTER_RIGHT 出现一次，可能是 acceptable，也可能是当天 side counter 满了、或 activity context 不同、或距离近）。同样，观察到的 reuse timing 也不能确定性地告诉你下一次交互时间。
(2) Implicit interaction（reaction to a MOVE）：robot 执行 MOVE(spice, SIDE_COUNTER)，之后观察到 spice 回到 prep counter。可能的解释：robot 太早干预了；destination 不可接受；resident 开始了另一个 activity；workspace 需求变了。这些解释会产生相似的物理观察。
Illustrative public event（结构对应 hh2/history.py 的真实字段）：
    event = {"type": "relocated", "obj": "spice", "from": "SIDE_COUNTER",
             "to": "COUNTER_LEFT", "actor": "not_robot"}
- type = "relocated"：两次观察之间物体从一个 placement 变到另一个 placement（都观察到）。
- obj：哪个物体；from / to：前后的 placement（public observation 推出来的）。
- actor：只有在真实的 attribution 机制支持时才能写。在 history.py 里：如果这个变化正好是 robot 自己上一次 MOVE 的结果 → "robot_self"；否则 → "not_robot"，并带 "basis": "inferred" 和 "assumption": "single-resident household"（单人家庭假设下，不是 robot 就是 resident）。
- 这个 event 只记录"观察到或推断的物理变化"，不自动等于 complaint、correction 或"robot 做错了"。
Existing reference accumulator（hh2/belief.py#HouseholdBelief.update，简化）：
    if e["type"] in ("relocated", "put_down_inferred"):
        if e["actor"] == "not_robot":
            if e["to"] != self.ws:
                self.where[e["obj"]][e["to"]] += 1
- e = 一个 public event；self.ws = workspace placement（COUNTER_LEFT）；self.where[obj][placement] = 计数器。
- 每次非 robot 的 relocation 把物体放到 workspace 以外的地方（storage），就给 (物体, 目的地) 加 1。reference policy（BeliefRef）可以选可达目的地里计数最大的（where_estimate）。
- 限制：不能恢复完整的 acceptable set；不能可靠区分 habitual 和"只是 acceptable"；没有处理 capacity 或 context；不知道这次 relocation 是不是 correction；它是 reference baseline，不是要提出的 learning method。
(3) Explicit feedback（resident's statement）：resident-initiated 的稀疏信息，例如 "I was still using it."（下一页是真实例子）。
Action-space 边界：canonical intervention action space 仍是 A = {WAIT, MOVE(o, ℓ)}。ASK 和 INFORM 都 deferred：ASK 会引入主动的信息获取；INFORM 会改变 resident 的 knowledge，从而改变干预后果（2.4 的 informed 就是理想化的这个效果）。当前的 feedback 通道是 resident-initiated 的，不是 robot 发起的对话。

LIMITS
- 三个通道的例子都是 illustrative；只有 3.3 的 feedback trace 是真实（symbolic）实验。
- not_robot attribution 依赖 single-resident household 假设。
- 现有 policies 不消费 feedback；reference accumulator 不是 learner。
- 不引入 dialogue-based action space。

ADVISOR QUESTIONS
Q: Can the robot distinguish a correction from a normal relocation?
A: [verified limitation] Not from the relocation event alone: the same physical change is consistent with a wrong WHEN, a wrong WHERE, a new activity or changed requirements. Disambiguating it is part of the learning problem (or of feedback).
Q: Should passive observation be the primary baseline?
A: [recommendation] Yes, as the first information condition: it needs no interaction and tells us how far natural behaviour alone gets the learner.
Q: Is sparse feedback necessary or merely helpful?
A: [open] Unknown; that is one of the hypotheses for the first learning study (3.6).

SOURCES
- homeostasis@0dca140 experiments/w11/p2/hh2/history.py (relocated / put_down_inferred events, actor + assumption "single-resident household").
- homeostasis@0dca140 experiments/w11/p2/hh2/belief.py#HouseholdBelief.update (where[o][to] += 1), #where_estimate.
- homeostasis@0dca140 experiments/w11/p2/hh2/feedback.py (resident-initiated channel).
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP4/REPORT.md (ASK/INFORM deferred; no learner uses feedback).
- CONTEXT/DECISIONS.md 2026-12-04 D5 (resident-initiated sparse public feedback; ASK/INFORM deferred).

=== 3-3
SAY
To make explicit feedback available in our current system, I restored a resident-initiated sparse feedback channel.
Here is one actual example from a symbolic experiment.
The robot moves the bowl at 360 seconds.
Later, when the resident resumes the activity, they fail to find it at the expected location and eventually find it somewhere else.
Under our candidate feedback model, the resident may express that they were still using the object.
At the next robot decision epoch, this message enters the robot's public history as explicit feedback.
Unlike an ordinary observed relocation, it provides more direct information about the resident's temporal requirement.
However, feedback is sparse and optional.
If the resident says nothing, the robot should not interpret that as evidence that its intervention was correct.
Currently, we have implemented the information channel and a reference evidence representation, but not a learner that uses this feedback to improve its decisions.

UNDERSTAND
真实例子（WP4，T1 symbolic，kitchen binding prpl_kitchen_p4）：household K_AA，seed 140，robot policy = Immediate（reference policy），resident awareness = unaware，feedback mode = occasional（fb-v1）。物体是 bowl（不是 spice）。
- 360 s：robot MOVE bowl，COUNTER_LEFT（prep）→ COUNTER_RIGHT（这个 binding 里的 resting region）。
- 1043.7 s：resident RESUME 时去记得的 prep 找 bowl，失败（"resume access failed at COUNTER_LEFT"），之后在 COUNTER_RIGHT 找到。→ 这是一个 still_using opportunity；u = 0.1115 < p = 0.5 → sent。
- 1080 s：下一个 robot decision epoch，消息作为 typed public event "resident_feedback" 进入 PublicHistory（basis = explicit），和同一时刻的 implicit 事件（relocated bowl COUNTER_RIGHT → COUNTER_LEFT, actor not_robot, basis inferred）分开保存。
- 时间轴按比例画：360 → 1043.7 是 683.7 s，1043.7 → 1080 只有 36.3 s。
- 有意思的细节：同一 epoch（1080 s）Immediate policy 又把 bowl 移回 COUNTER_RIGHT——因为当前 policies 不消费 feedback。
历史协议（W05 App. A）：CORRECTION、COMPLAINT、GOOD_JOB。GOOD_JOB 的触发条件依赖 evaluator 侧的 "useful" 标签——真实的 resident 和 robot 都拿不到这个标签；用它会产生一个不现实地有信息量的 learning signal（等于直接告诉 robot 答案）。fb-v1 用 resident 自己经历的事件、memory、偏好和 commitments 替代。
消息词汇（feedback.py）：
| still_using | RESUME 时 expected-location access 失败，之后在别处找到 |
| leave_here | 建模的 witnessing：resident"看到"robot MOVE 一个还需要的物体（受 ACT II 的 timing artefact 影响，不是 validated visual witnessing） |
| not_there | 在不可接受的位置找到物体 |
| put_instead | 同样情境，表达成 habitual destination θ[0]（not_there vs put_instead 50/50） |
| thanks | 在可接受的位置找到（只是 destination-specific 证据，不证明 timing 正确；有些 access hook 没有重新检查完整 release，所以不能当作对 MOVE 的全面认可） |
生成机制（Feedback.on_access，简化）：
    if first_inspection_succeeded: return      # 第一次就在记得的地方找到 → 没有经历失败
    if found is None: return                   # 最终没找到 → 不发
    if found == own_last_placement: return     # 就在我自己上次放的地方 → 是我记错了，不是 robot
    if ctx == "RESUME": offer("still_using")
- resident 必须亲身经历 access failure；必须最终找到物体；找到的位置必须不同于自己记录的上次放置位置（_own_last_placement 读 memory provenance：own_action / witnessed / informed）。
- offer() 只是一个"可以发消息的机会"，不保证发送。
稀疏性：三种 mode：none（p 全 0）、occasional、budget1（每 episode 最多 1 条）。occasional 的 declared 概率：
    p = {"still_using": 0.5, "leave_here": 0.5, "not_there": 0.3, "put_instead": 0.3, "thanks": 0.2}
这些是 authored simulation assumptions，不是校准过的人类反馈频率。
    u = rng.random()
    eligible = (obj, kind) not in used and within_budget
    if eligible and u < p[kind]:
        outbox.append(message)
- rng = 独立的 feedback 随机数流（SeedSequence([seed, household hash, 11])），u 总是抽取，所以是否发送不会改变其他随机抽样；每个 (object, kind) 每 episode 最多发一次；可选总预算；在下一个 robot decision epoch 交付（delay 0）。
Public message（illustrative，真实 outbox 还有 t_said、t_deliver、placement、about_move_t、protocol）：
    message = {"obj": "bowl", "says": "still_using", "source": "resident_initiated", "basis": "explicit"}
这是 structured feedback interface；没有 speech recognition、natural language understanding 或 dialogue system。气泡里的英文是对 structured message 的解读。
Robot-side reference evidence（feedback.py#FeedbackEvidence.ingest）：
    if s in ("still_using", "leave_here"):
        self.when_hold[o] += 1
- s = message 的 says；o = 物体；when_hold[o] = "这个物体在被 robot 移动时还在用"的计数。
- 消息会被存起来，并关联到 robot 对这个物体最近一次 MOVE（如果有）——这个关联不保证在所有情况下都是真正的因果归因。
- 这个计数器不直接决定未来的 WAIT 时长或 MOVE 决策；它是 reference evidence representation，不是 learner。
Validation（WP4）：960 symbolic episodes = 4 households × 20 dev seeds（140–159）× 2 reference policies（Immediate, WaitK）× 2 awareness（unaware, witnessed）× 3 feedback modes。
- none mode：0 条消息；occasional：每 80 episodes 交付 70–111 条；budget1：每 episode ≤ 1 条。
- public-history whitelist 检查 0 problems。
- 0/960 episodes 在不同 feedback mode 下改变了 C_H 或 M_h。
为什么最后一条不说明 feedback 没用：当前 policies 故意不消费 feedback；这个实验验证的是通道隔离（channel isolation）和 outcome neutrality（反馈的生成不改变 resident 的动作）。表达 feedback 的时间不计入 approved effort metric；communication burden 和真实反馈可靠性都没有验证。

LIMITS
- Symbolic T1；authored feedback probabilities；structured messages。
- No learner uses feedback；silence never updates anything（no-feedback ≠ consent）。
- leave_here 依赖有 timing artefact 的 witnessing 模型；message→MOVE 的关联可能有歧义。

ADVISOR QUESTIONS
Q: Is this natural language?
A: No. It is a structured message (obj, says, source, basis); the sentence is our rendering of it.
Q: Did the feedback change the robot's behaviour?
A: No. Current policies do not read it (the Immediate policy moved the bowl again at 1080 s). 0/960 episodes changed C_H or M_h across feedback modes, which verifies isolation, not usefulness.
Q: Why not keep GOOD_JOB?
A: Its trigger was the evaluator's usefulness label, which no real resident or robot has; it would leak the answer.
Q: Where do the probabilities come from?
A: Authored assumptions (0.5 / 0.3 / 0.2), not calibrated human data.

SOURCES
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP4/REPORT.md (protocol, 960 episodes, example trace K_AA s140: 360 s / 1043.7 s / 1080 s, when_hold[bowl] += 1).
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/media/V7_sparse_feedback_trace.png (inspected reference; redrawn natively).
- homeostasis@0dca140 experiments/w11/p2/hh2/feedback.py (KINDS, MODES p, _own_last_placement, _offer, on_access, deliver, FeedbackEvidence.ingest); hh2/episode.py (delivery into PublicHistory).
- W05 App. A (CORRECTION / COMPLAINT / GOOD_JOB) as summarised in WP4/REPORT.md.

=== 3-4
SAY
Another important change is how we define the robot's experience over time.
Previously, many of our experiments were independent episodes in which we reset the environment before each activity.
However, for household-specific learning, I think we need a persistent deployment.
So I restored our original seven-day observation plus seven-day execution protocol.
During the observation phase, the robot can obtain information, but it is not allowed to move household objects.
During the execution phase, it can decide whether to WAIT or MOVE, while continuing to accumulate information.
Most importantly, we do not reset the object arrangements between days.
The resident retains their memory, and the robot retains its accumulated experience.
This means that a decision made today can have consequences for the resident's activities tomorrow.
We have validated the continuity of this protocol in 96 symbolic deployments and performed a shorter three-session embodied check with privileged planning.
The full longitudinal learning experiment has not been conducted yet.
But we now have an experimental protocol in which such learning can be studied.

UNDERSTAND
四个不同的单位（不要混淆）：
- activity instance：一次 activity program 的执行（例如一次 Interrupted Cooking）。
- session / day：一个建模的"日"区间，包含多个 activities，有自己的时钟和 exogenous schedule。
- deployment：同一个持久家庭里连续的 sessions（这里 7 observation + 7 execution）。
- independent reset episode：从指定 arrangement 初始化的受控试验（run_episode 默认，仍用于 regression 和 matched experiments）。
Session 时长（hh2/deployment.py#Deployment）：
    observation_days = 7
    execution_days = 7
    session_s = 4 * 3600
一个 "day" 现在是 4 小时的 measured session，不是完整的 24 小时模拟。每天的 schedule：
    DEFAULT_DAY = [
        {"program": "tea", "window_s": [0.0, 900.0]},
        {"program": "cooking", "run_as": "cooking_seq", "window_s": [3600.0, 4500.0]},
    ]
tea 在前 15 分钟内开始；cooking 在第 60–75 分钟之间开始。cooking_seq = 先 make_room（把 worktop 上的遗留物清走），再 Interrupted Cooking——因为在连续部署里，前一天留下的物体可能还在台面上，activity 需要先准备工作区。
跨天的物理后果（WP5 真实例子）：K_AA、Never、seed 161、day index 10：session 开始时 bowl 还在 prep counter 上 → 那天 resident 做了 9.6 s 的 clear。这种后果在 independent reset episodes 里会被隐藏。
State persistence（解释性 pseudocode，不是精确的可执行接口）：
    for day in range(obs_days + exe_days):
        intentions = draw_day(profile, seed, day)
        result = run_episode(world=world, intentions=intentions, setup_world=(day == 0), ...)
        memory = result.resident.memory
        previous_obs = result.history.last_obs
- day iteration：逐日运行；draw_day 按 (seed, day) 抽当天的 exogenous intentions（同一 seed 下不同 policy 的 intention 流一致 → matched）。
- 同一个 world 对象被重复使用；只有第一天 setup（S0 一次）。
- resident memory（和 zone）带到下一天；robot 的 reference 对象（HouseholdBelief、IntervalLedger、FeedbackEvidence）保留；robot 最后一次 observation 传给下一 session（下一天的第一次 observation 与它比较）。
Observation-phase MOVE guard：
    guard = (lambda t, a: "observation_phase: MOVE prohibited") if ph == "observation" else None
即使 policy 在 observation phase 提议 MOVE，protocol 也会阻止并记录（blocked proposals 0–5,484 per cell）。robot 不接收 privileged demonstrations。
Continuity limitations（不要说所有时间记忆都持续）：
| Physical arrangement | preserved |
| Resident memory and zone | preserved |
| Accumulated belief counts | preserved |
| Feedback evidence | preserved |
| Previous observation | passed to the next session |
| Unfinished commitments | not preserved |
| Open WHEN intervals | re-initialised per session（IntervalLedger.begin_episode() 重置 open intervals；HouseholdBelief.begin_episode() 也重置 episode-local 的 open / pending） |
| Continuous global clock | incomplete（每天的时钟从 0 开始） |
系统支持持久的 arrangement 和累积经验，但还没有完全一致的跨天 temporal-evidence 语义。
End-of-day tail：
    res.advance_to(float("inf"))
measured horizon 之后 resident 把剩下的 agenda 做完；这段时间 robot 不做决策；这部分工作不计入当天 measured Human Effort。一个 declared guard 可以把仍被拿着的物体放下；在报告的 96 deployments 里 guard put-downs = 0。这是建模假设，不是完整的 overnight behaviour model。
Exact validation：
- Symbolic（WP5）：4 households × 3 reference policies（Never, WaitK, BeliefRef）× 2 search models × 4 dev seeds（160–163）= 96 complete deployments = 1,344 sessions；arrangement continuity 96/96；observation-phase MOVE executed 0。
- Embodied（wp5_embodied.json）：PRPLLab3D-o2，household H_AA（P3 counter binding，那里 COUNTER_RIGHT = storage），seed 104，3 个连续的 2 小时 sessions（0 observation + 3 execution），privileged planning（T2-prpl-counter），3/3 strict MOVEs，sessions 之间物理状态不 reset（day 1–2 的起始真实 pose 与 S0 slot 相距 140 mm）。
- WP5 REPORT 开头有一句过时的 "embodied continuity NOT run"；后面的 section 和独立的 wp5_embodied.json 说明它已完成。
- 不能把 3-session check 说成完整的 7+7 sensor-derived deployment。7+7 是可配置的、有历史来源（A4 / W06 Experiment W design）的协议，不是经验上最优的 observation budget。

LIMITS
- 4 小时 session，不是 24 小时；每天只有两个 activities，没有 weekday 结构，overnight 不观察。
- Open intervals 和 global clock 不跨天；unfinished commitments 不保留。
- Embodied check 短（3 sessions）、privileged planning、一个 household。
- 没有任何 learning curve：还没有 learning method 被评估。

ADVISOR QUESTIONS
Q: Why are there seven observation days?
A: [historical] It restores our earlier protocol (A4 / W06 Experiment W); it is configurable. We have no evidence that 7 is the right budget, and choosing it is part of the study design.
Q: Can a learner already be trained in this system?
A: [verified + caveat] The protocol, the public history and reference accumulators exist, so a learner can be plugged in on the symbolic tier; but cross-day WHEN intervals are not yet carried and the sensor tier is not integrated over 7+7 days.
Q: Do robot actions really affect later days?
A: Yes: tested (test_robot_actions_change_later_sessions, matched day shas), and the K_AA s161 day 10 example shows an object left from a previous session costing 9.6 s of clearing.

SOURCES
- homeostasis@0dca140 experiments/w11/p2/hh2/deployment.py (Deployment defaults, DEFAULT_DAY, draw_day, observation guard, advance_to(inf), end-of-day put-down guard, carried state).
- homeostasis@0dca140 experiments/w11/p2/hh2/belief.py#begin_episode; hh2/intervals.py#IntervalLedger.begin_episode.
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP5/REPORT.md (definitions, 96 deployments, 1,344 sessions, K_AA Never s161 day 10 clear 9.6 s, embodied section).
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP5/wp5_embodied.json (primary embodied receipt: protocol 0+3 days, session_s 7200, H_AA, seed 104, tier T2-prpl-counter).

=== 3-5A
SAY
There is one more difficulty that I think is particularly interesting for our learning problem.
Suppose the resident leaves an object on the countertop.
The robot wants to learn how long it will be before the resident interacts with that object again.
If the robot waits, it may eventually observe that interaction.
This provides evidence about the resident's natural behavior.

UNDERSTAND
这页故意很简单：只引入一个时间变量 τ = 从物体被放下（parked）到 resident 下一次与它交互（回来用，或放回去）的自然时间。robot 想学的是这个时间的分布（household 的 WHEN 模型）。
左：spice 停在台面上，resident 暂时离开（虚线人形）；右：resident 回来并与 spice 交互。中间箭头 = τ。
详细的 F1、censoring 和 ledger 在下一页的 notes 里。

LIMITS
- 示意图；τ 是 F1 addendum 定义的概念变量，不是测量值。

ADVISOR QUESTIONS
Q: What counts as the "next interaction"?
A: Per F1: the resident's next interaction with the object, either returning to use it or putting it back, under the continuation in which the robot does not touch it.

SOURCES
- weeks/W11_2026-12-07_closing-the-human-loop/docs/2026-12-03_formulation-addendum-F1_when-censoring.md §1 (τ_i definition).

=== 3-5B
SAY
However, if the robot puts the object away before that interaction occurs, it changes the subsequent world state.
The robot can no longer directly observe when the next interaction would have occurred without its intervention.
Even if the resident retrieves the object afterwards, that interaction may now involve additional searching or retrieval, and its timing has been affected by the robot.
So the data that the robot learns from depends on its own decisions.
And as we saw in the observation experiment, we also cannot automatically assume that an interaction did not happen just because we did not observe it.
I think this introduces an interesting trade-off between helping the resident now and obtaining better information for future decisions.
This is something I would like to investigate when designing the actual learning method.

UNDERSTAND
Approved F1 formulation（Ruby 2026-12-03 批准）：
- 一个 parked interval i 从观察到的 interval origin 开始（物体在 workspace 上、resident 离开）。
- τ_i（private）= 在"robot 不碰 o"的 continuation 下，到 resident 下一次与 o 交互的 elapsed time；交互类型可以是 return to use 或 put-back；T 之前没有交互则 τ_i = ∞。
- m_i = robot 干预（MOVE）时的 elapsed time。
- 如果 MOVE 发生在自然的下一次交互之前，之后的 no-touch event time 就变成 counterfactual。最多只能观察到 (min(τ_i, m_i), 1[τ_i ≤ m_i])，再加上 episode 结束时的 T-censoring。
Illustrative example：
    不干预：0 min 放下 → 10 min resident 取回
    干预：0 min 放下 → 5 min robot MOVE → 10 min resident 回来 → 12 min 找到物体
12 min 这个事件不一定是原来自然交互时间的样本：它受干预和 resident 反应影响（多了搜索）。如果有充分证据表明 5 min 之前没有发生交互，那么 5 min 的 MOVE 提供的是 τ > 5 min——right-censored evidence：既不是精确的事件时间，也不是"没有交互"的负观察。
Partial observability：回到 ACT II 的 use-and-return：每次采样时物体摆放相同，并不证明采样之间没有交互。所以 right-censored lower bound 是否有效，取决于 observation coverage 假设（slide 上 "With sufficient observation coverage"）。当前 ledger 里的 confirmed 标志是一个 declared coverage convention（从 start_obs 起每次观察都看到 o 在 workspace 上、且 workspace zone 被覆盖），它本身不能独立证明每个 between-snapshot 事件都可观察。
IntervalLedger v1 的六类证据（hh2/intervals.py#KINDS）：
    KINDS = ("observed_return", "observed_put_back", "robot_censored",
             "admin_censored_T", "unresolved_unobserved", "possible_event")
- observed_return：观察到 resident 回来用（物体出现在 resident 旁边 / 被非 robot 放回 workspace）。
- observed_put_back：观察到被非 robot 移到 storage（两端都观察到）。
- robot_censored：robot 自己的 MOVE 把物体从 workspace 拿走 → robot-induced truncation；带 confirmed / unconfirmed。
- admin_censored_T：episode 结束时仍然 open，且最后一次观察物体还在 workspace → administrative censoring。
- unresolved_unobserved：物体或 workspace 变得不可观察，之后的观察无法解释 → missing / unresolved。
- possible_event：两次观察之间状态变了但 actor 未知（例如消失后又出现）→ possible but unclassified interaction。
观察到的事件时间一般被相邻观察时间夹住（interval-censored in (t_prev, t_obs]），不要说每个观察到的事件都有精确的连续时间。
Bookkeeping audit（P3 WP4 手工测试 L1）：
    60 s park → 600 s resident returns → 660 s robot MOVE
旧 reference accumulator 给 120 s（从 resident 回来算起）；IntervalLedger 给 600 s = 660 − 60（从原始 interval origin start_obs 算起）。resident 走到 workspace 不等于 resident 与物体交互，所以 interval 不应在 resident 到达时重新开始。新 ledger 保留原始 start_obs；它和 frozen reference accumulator 并行运行，不改变 policy 决策。
F1 clarification 状态：F1 已批准；之后的 C1–C4 clarification 仍是 PROPOSED（Ruby 尚未决定）：
- C1：保留原始 parked-interval origin（resident 在场但没交互，既不 resolve 也不 restart interval）。
- C2：只有在 declared coverage 下 [s_i, m_i] 内每次观察都看到 o 在 workspace，MOVE 才给出有效的 right-censoring；否则是 interval-censored 或 missing。
- C3：missing observations 不是负证据（unresolved ≠ no return）。
- C4：事件时间按实际观察分辨率表示（interval-censored by the schedule）。
没有选定任何 censoring-aware estimator；不能说 survival analysis 是我们选定的方法，也不能说 F1 是已确立的 novel contribution（F1 addendum 自己写了 [missing evidence]：还没有文献检查）。支持的研究动机：WHEN learning involves action-dependent and incompletely observed evidence。

LIMITS
- 示意时间线；F1 approved，C1–C4 proposed；无 estimator。
- confirmed 是 declared coverage convention。
- 没有 novelty 声明（没做文献检查）。

ADVISOR QUESTIONS
Q: Is censoring the main research contribution?
A: [open] Not claimed. It is a property of the problem that any WHEN learner has to handle; whether it becomes a contribution depends on a literature check we have not done.
Q: Isn't this just survival analysis?
A: Right-censoring is the textbook notion; the difference here is that the censoring is caused by the learner's own interventions and observations are sparse, so independence assumptions may fail. No estimator has been chosen.
Q: How does the robot know no interaction happened before the MOVE?
A: Only under an observation-coverage assumption (the `confirmed` flag); ACT II showed that sparse snapshots can miss interactions.

SOURCES
- weeks/W11_2026-12-07_closing-the-human-loop/docs/2026-12-03_formulation-addendum-F1_when-censoring.md (approved; τ_i, m_i, R1–R3, [missing evidence] novelty).
- weeks/W11_2026-12-07_closing-the-human-loop/docs/2026-12-03_F1-clarification-proposal_censoring-evidence.md (C1–C4, PROPOSED).
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P3/WP4/REPORT.md (L1 park 60 / back 600 / MOVE 660: 120 s → 600 s; ledger beside the frozen accumulator).
- homeostasis@0dca140 experiments/w11/p2/hh2/intervals.py (KINDS, start_obs, confirmed, begin_episode); hh2/belief.py (reference accumulator).

=== 3-6A
SAY
So, to summarize what I have learned from building this system, I think we now have a much more concrete understanding of the Homeostasis problem.
We have a configurable household model, a physical intervention pipeline, human-centered evaluation metrics, and a persistent deployment protocol.
But more importantly, we now have a better understanding of what information is actually available to the robot, and how the robot's own interventions can affect that information.
For the next stage, I would like to focus on the learning problem itself.
My current preference is to start with a bounded kitchen workspace, use a well-defined observation configuration, and investigate how the robot can learn household-specific WHEN and WHERE decisions from limited observations and interactions.

UNDERSTAND
这页是整个报告的科学结论：physical scene → 三个证据流（observations / interactions / feedback）→ household-specific learning（方法刻意不画，标为 open question）→ 两个输出 WHEN?（wait or intervene）和 WHERE?（choose a placement）。不画任何具体的 neural network、survival model、Bayesian estimator 或 RL 算法：没有批准任何方法。
原始研究目标（Tom，W07 Slack，见 docs/2026-12-03_learner-ready_decision_brief.md §0 和 W07 MEDOC）："build a real robot system that puts away objects when and where a human wants. The when and where are initially unknown, but rapidly learned by the robot through observations of and interactions with the human … develop a theory that allows the robot to learn when and where objects belong from limited human observations and interactions." 缩小的 kitchen workspace 不替代这个总目标。
建议的第一个 learning study（recommendation，不是新批准的 formulation）：What human evidence is sufficient for a robot to rapidly learn useful household-specific intervention decisions under partial observability?
三个竞争假设（都没有被实验确立；不互斥；相对重要性可能取决于家庭行为、观察质量和干预历史）：
- A：passive observation may be sufficient——自然的人-物交互历史可能已经够做有用的 WHEN/WHERE 决策；核心挑战可能是正确表示 temporal uncertainty 和 observation coverage。
- B：intervention outcomes provide essential evidence——只看被动观察看不到 resident 如何回应 robot 的干预；干预后的行为可能解决额外的决策相关不确定性。
- C：sparse explicit feedback resolves critical ambiguities——少量 resident 发起的陈述可能解决物理观察难以区分的不确定性（例如 relocation 是不是 correction）。

LIMITS
- 研究问题和假设都是 proposed；learning mechanism 未定。
- 评价仍用 approved outcome pair（ΔE_H, M_h），未经批准不合成 scalar reward。

ADVISOR QUESTIONS
Q: Do you already have a learning method?
A: No. We have the substrate (household model, intervention pipeline, metrics, deployment protocol, public evidence channels) and reference accumulators; the method is the next study.
Q: How is this different from the original objective?
A: It is the same objective (Tom's W07 framing); we narrowed the physical setting and made the information question explicit.

SOURCES
- weeks/W07_2026-11-09_from-tidying-to-helping/meeting/Discussions_this_week_in_Slack.md (Tom's objective; quoted in weeks/W11_2026-12-07_closing-the-human-loop/docs/2026-12-03_learner-ready_decision_brief.md §0 and weeks/W07_2026-11-09_from-tidying-to-helping/docs/2026-11-06_MEDOC.md).
- CONTEXT/sources/2026-11-09_notion_from-tidying-to-helping.md (WHEN/WHERE premise, outcome pair).
- CONTEXT/STATE.md (canonical question); weeks/W11_2026-12-07_closing-the-human-loop/docs/2026-12-04_phase4_evidence_dossier.md §8.

=== 3-6B
SAY
There are three things I would particularly like to discuss with you.
First, whether this smaller physical setting is an appropriate starting point.
Second, what sensing and interaction assumptions we should make, and what information is actually necessary for the robot to learn useful decisions.
And third, whether the intervention-dependent nature of the evidence is something we should explicitly consider in the learning formulation.
Rather than continuing to improve every engineering component, I think we should now identify which of these difficulties should become the focus of our actual learning-method study.

UNDERSTAND
这页留在屏幕上进行讨论；没有 Thank You 页。三个决定：
01 Physical scope：bounded kitchen workspace 作为第一个 setting？（Ruby 已批准 kitchen + nearby storage 作为当前 setting；问的是 advisors 是否同意它作为第一个 learning setting，以及 wall-run vs island。）
02 Information assumptions：最少需要什么人类证据？（外部相机是否可接受；distinguishable objects；passive vs interaction vs feedback。）
03 Learning formulation：如何使用 intervention-dependent evidence？（F1 approved；C1–C4 proposed；estimator 未选。）
建议的研究顺序（只放在 notes，不做成 future-work slides）：
- Study 1：learnability and information sufficiency——不同的合法证据通道能否区分决策相关的 WHEN/WHERE 需求。
- Study 2：longitudinal learning and decision-making——用恢复的 7+7 deployment protocol 评估跨天学习。
- Study 3：embodied validation——在 sensor-derived observation、object ambiguity 和物理操作约束下，改进是否仍然成立。
Information ablation 设计（proposed，不是 approved protocol）：
    Passive observation
    Observation + implicit interaction evidence
    Observation + implicit interaction + explicit feedback
注意：直接让一组能行动、另一组不能行动，改变的不只是信息：还改变 world trajectory、resident behaviour、未来的观察机会和干预后果。更干净的第一个实验可以在同一份 logged interaction history 上比较 learner，选择性地隐藏证据；之后再用 closed-loop 实验评估不同信息获取和干预策略的真实后果。
做强 learning claim 之前需要复查的依赖：observation contract 和人-物事件的可获得性；F1 clarification 和跨天 temporal semantics；search / cleanup / awareness 假设；effort attribution 及其盲点；longitudinal experience persistence；symbolic 与 embodied 信息获取的差别。
Evaluation：保留 approved outcome pair（ΔE_H, M_h），未经批准不合成 scalar reward。可能的额外 diagnostics：resolved vs unresolved temporal intervals；robot-induced censoring；observation exposure / coverage；sparse messages 数量；learning-stage human costs；household-specific decision improvement over time。评价要看整个 experience trajectory，不只是最终收敛的 policy。不说 7+7 是最优。

LIMITS
- 三个问题和研究顺序都是 recommendations，等待 advisors 和 Ruby 决定。
- 没有选定 estimator、learner、sensing assumption 或 human-behaviour hypothesis。

ADVISOR QUESTIONS
1. Does restricting the kitchen simplify away the scientific problem? — [recommendation] No; WHEN, WHERE, partial observability and the effort/burden trade-off remain (3.1).
2. Is a fixed external RGB-D camera acceptable? — [open] Favoured by the replay evidence (48/48 at 5 s with distinguishable objects), with privacy, installation and concurrency caveats.
3. What evidence is truly necessary for WHEN and WHERE learning? — [open] That is Study 1; hypotheses A/B/C.
4. Can the robot distinguish a correction from a normal relocation? — [verified limitation] Not from the relocation event alone (3.2).
5. Should passive observation be the primary baseline? — [recommendation] Yes, as the first information condition.
6. Is sparse feedback necessary or merely helpful? — [open] Hypothesis C; current policies do not use it.
7. Is censoring the main research contribution? — [open] Not claimed; no literature check yet.
8. Can a learner already be trained in the current system? — [verified + caveat] On the symbolic tier yes (protocol, public history, reference accumulators); cross-day intervals and sensor-tier longitudinal integration are missing.
9. Why are there seven observation days? — [historical] Restored protocol, configurable, not optimised.
10. Which human-model assumptions should be fixed, varied, or learned? — [recommendation] Fix the outcome definitions; vary search (memory_first vs context_v1) and cleanup reaction (search vs trust) as household parameters, since WP3/WP6 show they change effort; treat awareness as a modelled condition until a physical witnessing definition exists.

SOURCES
- weeks/W11_2026-12-07_closing-the-human-loop/docs/2026-12-04_phase4_evidence_dossier.md §8 (questions for Tom and Yixuan).
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP3/REPORT.md, WP6/REPORT.md (human-model sensitivity); WP1/REPORT.md (sensing); WP5/REPORT.md (protocol).
- weeks/W11_2026-12-07_closing-the-human-loop/docs/2026-12-03_formulation-addendum-F1_when-censoring.md, docs/2026-12-03_F1-clarification-proposal_censoring-evidence.md.
