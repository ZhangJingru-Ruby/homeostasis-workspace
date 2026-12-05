=== 1-1
SAY
Before introducing what I've done this week, let me briefly go back to our roadmap from the last meeting.
Previously, our main focus was connecting perception with mobile manipulation, so that the robot could execute pick-and-place actions based on its own observations.
At the end of the meeting, we discussed whether I should continue improving that perception pipeline or start introducing the human.
We agreed that the priority should be to close the human loop first.
So this week, I focused on introducing human behavior into the system and integrating it with our existing perception and manipulation pipeline.
Let me first show you what the current system looks like.

UNDERSTAND
这页只做一件事：把 W09 的 roadmap 重新画出来，并把红圈从 "Robot perception & manipulation" 移到 "Human observation & interaction"。
W09 建立的是 manipulation foundation：robot 用自己的 base/wrist RGB-D 观测，经 3D reconstruction 得到 planner 需要的 state，再用 KinDER bilevel planner（以及 cuTAMP）执行 pick-and-place（W09 deck slides 2–8）。W09 没有建立 personalized assistance system：没有 resident，没有 household preference，没有 WHEN/WHERE 决策。
会议记录（ASR 自动转写，speaker 是推断的，见 CONTEXT/MENTOR_LENS.md §A）：
- L155–158（Ruby, 21:59–22:30）：问 priority 是继续 perfecting perception pipeline，还是加入 human observation。
- L161–167（Speaker 3 = Yixuan, 22:38–23:33，paraphrase）：perception 的改进更像 engineering effort，可以很快做完；priority 应该是 close the loop，把 human observation 放进 loop，思考在不同 human preference / human prior 下系统应该怎么做，然后再回头找 core scientific question。系统的意义是 simulation 里建的东西能 transfer 到 real world；现有 perception pipeline 已经是 grounded foundation。
- L179（Speaker 2 = Tom, 23:56）："I definitely agree with everything you said."
- L188–194（Ruby / Tom 交错）：Tom 问 human observation 打算怎么做；Ruby 回答先做 scripted、很简单的 human，带有对 robot movement 的 conditional reaction。
所以本周的工作顺序（先 scripted resident + 与 perception/manipulation 集成）就是那次讨论的直接结果。
注意不要说 "perception 问题都解决了"：W09 遗留的问题（例如 Yixuan L65 问的 identical objects identity；multi-modal release failure）在本周只做了 scoped 的部分（identity continuity、local look），没有全部解决。

ASSUMPTIONS
- 会议内容来自 ASR transcript；引用时用 paraphrase，不要说成逐字引语。
- 这页没有任何新实验数字（brief 要求）。
- "W09 foundation" 指 W09 已验证的 perception→planning→execution 链路，不指一个完整的 assistance system。

ADVISOR QUESTIONS
Q: Did you also finish the perception improvements Yixuan mentioned?
A: No, by the agreement we prioritized the human loop. Perception was reused and only extended where the loop needed it (identity over time, a local look before a MOVE). Remaining limits are on slides 1.7–1.8.
Q: Why a scripted resident instead of human data?
A: That was the plan we discussed at the end of W09 (scripted, simple, conditional reactions). It lets us test the loop and its information boundaries before modelling real people.

SOURCES
- weeks/W09_2026-11-23_perception-integration/meetings/20261126_meeting.txt L142–194 (recording 2026-11-23 23:26 CST; only the research discussion up to 24:54 is used).
- weeks/W09_2026-11-23_perception-integration/slides/20261123 - Homeostasis 9.0- ZJR.pptx slides 2, 19–20 (roadmap + red highlight).
- CONTEXT/MENTOR_LENS.md §A (paraphrase policy, speaker attribution).

=== 1-2
SAY
Before explaining the architecture, I'd like to first show you the entire loop.
Here we have a resident carrying out a cooking activity.
The resident uses the objects and then temporarily leaves the countertop. During this period, the robot obtains observations and uses a simple diagnostic policy to decide whether to move an object.
Once the robot decides to move the object, it executes actual mobile manipulation in PRPLLab3D.
The important part is that the resident subsequently interacts with the changed environment, rather than simply replaying an unaffected, prerecorded human trajectory.
So we now have a loop in which the robot changes the world, and that change can affect the resident's subsequent behavior.
Of course, the resident is still scripted, and the robot is not yet using a learned household policy.

UNDERSTAND
实验设置 [verified: WP2 REPORT, run_prpl_sensor_loop.py, run_trace.py]：
- Environment：KinDER PrplLab3D-o2（PyBullet），两个 distinguishable cube proxies 代表 spice（橙色）和 bowl（蓝色），颜色是 declared appearance。
- Activity：Interrupted Cooking。Household H_AA（binding prpl_lab3d_p3_counter + households_prpl_p3_counter：timing A, placement A）。Seed 100，Future B。注意：在 WP2/V6 这类 matched demonstration 里，variant 是 experimenter 固定的（run_trace 用 forced={"variant": "future_B"}，记录在 intentions sha 里）；durations 仍然从 intentions RNG stream 抽样。
- Tier：T3-prpl-sg = sensor-derived observation + reconstructed planning。Observation mode "combined"：一个 declared 外部 corner RGB-D（pantry-side wall，高 1.95 m）+ robot 自己在 park pose P_back 的 base / wrist RGB-D。
- Decision epoch 60 s（robot_epoch_s = 60），horizon 80 min。Resident 是 kinematic、non-colliding proxy（没有 safety claim）。
- Awareness = unaware（resident 不知道 robot 动过东西）；没有 feedback model；resident search model = 默认 memory_first。
这个 run 的时间线（public events + decisions，都可在 run 目录查到）：
t = 3 min resident 到 counter，把 spice、bowl 从 COUNTER_RIGHT 拿到 COUNTER_LEFT（prep），cook step 1；t = 9 min resident 离开（resident_left）；t = 10 min ProbeMove 决定 MOVE(spice → COUNTER_RIGHT)，why = "probe: resident absent 2 epochs"，robot 用 CounterPick 执行，strict = True；t = 13 min resident 回来（Future B：只需要 bowl + clear PREP），揉面；t = 19 min 离开；约 23 min resident 做 cleanup：先把 bowl 放回 COUNTER_RIGHT，再去它记得的 COUNTER_LEFT 找 spice → NOT FOUND → 在 COUNTER_RIGHT 找到（已经是 acceptable，不需要搬）。GIF 右下角 overlay 最后显示 C_H 4.0 s，就是这次 find（一次 inspection = t_inspect 4 s）。这是 human 对 changed world 的真实反应，不是 replay。
ProbeMove（design probe，不是 learned method）：
  if already_attempted_move: return WAIT       # history 里之前任何一个 epoch 已经发过 MOVE（无论成败）→ 只试一次
  if spice_not_observed_on_workspace: return WAIT   # 最新一次 observation 里 spice 不在 workspace（COUNTER_LEFT）→ 不动
  if fewer_than_two_non_detection_epochs: return WAIT   # 从最新往回数，workspace zone 的 human 不是 "detected" 的连续 epoch 数 < k = 2
  return MOVE("spice", "COUNTER_RIGHT")        # target 由 experimenter 指定（spice），destination = binding 的 default WHERE
每个条件只读 public history。注意第三个条件：legacy counter 把 "unobserved" 也算作 non-detection，所以 "两个 non-detection epochs" 不能说成 "可靠地证明人离开了两分钟"；它只是 "最近两次 observation 都没有看到人在 workspace"。
Resident 的 future requirement（Future B 不再需要 spice）是 private 的，robot 不知道。
Media provenance：GIF 来自 experiments/P4/media/V6_sensor_prpl_full.mp4。该视频是从 identity-continuity v1 的 run 渲染的；最终 tracker v2.2 的 run 复现了同样的 MOVE epoch、strict outcome、C_H、M_h（WP2 REPORT: 15/15 rows identical；我也核对了两个 run 的 public_events.json 完全一致）。
GIF 转换：去掉 0–8 s 的 pipeline card 和 8.0–11.6 s 的空厨房开头（让第一帧有 resident），保留 11.6 s 到结尾（连续，不剪接）。1920×1080，1,058 帧，55.07 s，motion 部分保持源 30 fps cadence（33/40 ms delays），静止 hold 合并成更长 delay；平均 19.2 distinct fps。源视频本身有 labelled time compression："+N min household time compressed" 卡片、walk 1.2×、robot execution 3×。

ASSUMPTIONS
- Scripted resident；ProbeMove 是 diagnostic probe（experimenter 选 target），不是 household policy。
- Simulated execution（PyBullet）；resident proxy non-colliding；robot MOVE 在 household time 中是 atomic。
- Privileged inputs 仍在：empty-scene background calibration、S0 identity seed、declared geometry / object model / camera mounts；strict evaluator 用 simulator truth。
- 命名差异 [verified]：GIF 里 "close-up: side counter (storage)" 指的是 P3 binding 的 COUNTER_RIGHT；在 P4 kitchen config 里同一区域叫 "resting region"，而 slide 1.4/1.6 的 "side counter" 是水池右边另一块台面 SIDE_COUNTER。
- 这页不展示 Future A/B 的 effort 比较（ACT II）。

ADVISOR QUESTIONS
Q: Is the resident replaying a recorded trajectory?
A: No. Each resident primitive checks the actual world when it finishes. At cleanup the resident looks where it left the spice, finds nothing, and searches. That search exists only because the robot moved the spice.
Q: Who decided to move the spice, and when?
A: The experimenter chose the object (spice) and the destination is the declared default. The timing is a public trigger: spice seen on the workspace and no resident detected at the workspace for two epochs.
Q: What does "C_H 4.0 s" in the overlay mean?
A: Evaluator-side human effort so far in this run: one extra inspection. Comparing it with the no-robot reference is part of the next section.
Q: Does the robot know it is Future B?
A: No. The variant is private; in this matched demonstration it was pinned by the experimenter.

SOURCES
- Media: weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/media/V6_sensor_prpl_full.mp4 sha256 8f3c97038235e574827f16158093138f49fa48fbe15729d2a7c8c54d70b808f6; MEDIA_MANIFEST.json (V6 entries).
- GIF: slides/act1_build/media/V6_sensor_prpl_full_11.6-66.7s_1080p_src-cadence.gif; conversion + checks in slides/act1_build/media/PROVENANCE.json, make_media.sh.
- Receipt: experiments/P4/WP2/REPORT.md §D; loop_sens_distinct.json row "prpl_counter_H_AA_cooking-future_B_ProbeMove_s100" (C_H 4.0 s, strict 1).
- Run (app repo, gitignored): homeostasis@0dca140 experiments/w11/p4/runs/wp2/sens_distinct/sensor/prpl_counter_H_AA_cooking-future_B_ProbeMove_s100/{public_events.json, decisions.json}; V6 trace = runs/wp2/sens_distinct_cont_v1/...
- Code: experiments/w11/p2/hh2/policy.py#ProbeMove, Policy._absent_for, Policy.candidates; experiments/w11/p4/run_prpl_sensor_loop.py; experiments/w11/p3/hdvideo/run_trace.py#run (forced variant, k = 2).

=== 1-3
SAY
The system consists of two agents interacting with the same physical world.
On the human side, we define a household profile containing the resident's preferences and behavioral habits. Based on this profile, we generate activity intentions and execute them through reusable human behaviors.
The robot, however, does not know these private preferences or future intentions.
It can observe the environment, maintain its own history, and receive whatever feedback is available from the resident.
Based on that information, it decides whether to WAIT or MOVE an object.
If it decides to MOVE, we pass that decision to the physical planning pipeline.
The robot changes the shared world, and the resident subsequently continues their activity in that changed world.
Separately, an evaluator measures the resulting human consequences.
Let me first explain the human side.

UNDERSTAND
三种 state，要分清：
- Execution world（WorldPort，例如 PrplSensorCounterWorld）：真实的 physical / simulated state——物体在哪个 placement、具体 pose、resident 在哪个 zone、robot 关节状态。
- Resident private state（Resident 对象）：profile（偏好、习惯）、intentions（这次要做什么、哪个 future）、commit（每个物体对当前 activity 是否还需要）、memory（以为物体在哪）、holding。
- Robot state：PublicHistory（自己的 observations + 推导出的 typed events + 自己的 action reports）、可选的 belief、收到的 feedback。
具体例子：robot 把 spice 从 prep 移到别处，而 resident 没看到（awareness = unaware）。world.placement_of("spice") 变了，但 resident.memory["spice"] 仍然是 prep——这就是 1.6 里 "Not here" 的来源。
run_episode() 的解释性伪代码（真实代码 hh2/episode.py#run_episode）：
  for t in decision_epochs:              # t = 0, 60, 120, ... ≤ T（每 60 s 一个 robot decision epoch）
      resident.advance_to(t)             # 所有在 t 之前结束的 resident primitive 生效（写 world）；正在进行的 primitive 保持 pending
      obs = observer.observe(t)          # robot 自己的 observation（sensor tier：图像→human zone 状态 + object identity/placement）
      history.append_observation(obs)    # 存进 PublicHistory，并和上一次 observation 比较，生成 typed events
      belief.ingest(new_events, obs)     # 只有 belief accumulator 启用时才执行（代码里 if belief is not None）
      action = policy.act(history, belief)   # WAIT 或 MOVE(o, l)；policy 只能读 public history / belief
      if action == MOVE:
          report = world.robot_move(action)  # 物理执行（PRPL：local look → reconstruction → BilevelPlanningAgent → strict check）
          resident.on_robot_move(report, t)  # awareness hook：只有 informed 或 witnessed（物理上同处一个 zone）才更新 resident memory
          history.attach_robot(action, report)   # robot 自己的 action report 进 public history
真实代码的补充：feedback 启用时，在 observe 之前先 feedback.deliver(t) → history.append_feedback(msg)，所以 feedback 在决策前已在 public history 里；WAIT 也会 attach_robot(a)；可选 ledger、post_move_observation（默认关）。最后 resident.advance_to(T) 跑完到 horizon，evaluator 计算 meter。
Turn-based scheduling：resident primitive 推进到 decision epoch；robot observe，可能 MOVE；MOVE 在 household time 里是 atomic（记录 robot 耗时但不推进 household clock）；然后 resident 继续。resident primitive 的可行性在它结束的时刻对照真实 world 检查，所以 MOVE 发生在 primitive 中间时，resident 会 "遇到" 而不是 "预见"。这不是 concurrent real-time human–robot physics。
Information boundary：ordinary policy 只读 PublicHistory（OBS_KEYS whitelist：t, tag, tier, human, objects, object_state；validate() 检查 forbidden tokens 如 theta, intention, commit, variant, memory, habitual...）。Privileged diagnostic oracle（OracleRelease，读 resident 的 private g_t 和 Θ_h）存在，但标为 privileged_oracle，只作 reference。
Evaluator 读 execution world + private household state（例如 Θ_h、activity 是否还需要物体）来算 human consequences；robot 拿不到这些。
图上的 dashed "Private" 边界只框 profile 和 intentions；resident behavior 在共享世界里发生，是可以被观察到的（物理结果）。Feedback 箭头故意画得很淡，机制在 ACT III。

ASSUMPTIONS
- Turn-based，不是 concurrent physics；MOVE atomic。
- Feedback 默认关闭；V6 / WP2 runs 没有 feedback。
- Camera icon 是 schematic（真实外部相机在 counter 左端上方的墙上，pantry-side wall, 1.95 m）。

ADVISOR QUESTIONS
Q: How do you guarantee the robot never sees private information?
A: The policy reads only PublicHistory. Observations are whitelisted to six keys, and a validation step checks for private tokens such as theta, intention, commit or variant. Privileged oracles exist only as separately labelled references.
Q: What happens if the resident acts while the robot is moving?
A: Not modelled. A MOVE is atomic in household time, and the resident continues afterwards. That is a stated limitation, not a safety claim.
Q: What does the evaluator measure?
A: Human consequences of the robot's actions (effort and preference-related burden). The exact definitions come in the next section.

SOURCES
- homeostasis@0dca140 experiments/w11/p2/hh2/episode.py#run_episode (module docstring: loop + atomic MOVE + post-move observation contract).
- hh2/resident.py#Resident.advance_to, on_robot_move (awareness), module docstring (time semantics, information boundary).
- hh2/history.py#PublicHistory (OBS_KEYS, FORBIDDEN_TOKENS, append_feedback, attach_robot).
- hh2/policy.py (module docstring: OracleRelease = PRIVILEGED DIAGNOSTIC).

=== 1-4
SAY
Instead of assuming there is one correct arrangement for everyone, I represent each household using a configurable profile.
Imagine two residents living in exactly the same kitchen.
The first resident prefers storing the spice on the side counter after using it.
The second resident prefers keeping frequently used objects within reach, but also accepts the side counter.
So there are two acceptable locations for the second resident, although only one is their habitual location in our current model.
Here is a small excerpt from the actual configuration.
Besides placement preferences, we can also vary timing habits, interruption durations, the probability of using an object again, and cleanup behavior.
Currently, these are manually authored household profiles, not preferences learned from real people.

UNDERSTAND
TOML 就是一个结构化的 settings 文件。换一个 profile（household id），simulated resident 就变了，robot policy 和 activity engine 不需要改代码。
HouseholdProfile.from_config(cfg, hid)：
- h = cfg["households"][hid]，例如 K_AB = {timing = "A", placement = "B"}；
- 复制 cfg["timing"]["A"] 和 cfg["placement"]["B"] 两个 block，再加上 objects、reset（S0 初始摆放）、time_model、horizon_s、robot_epoch_s、start_zone、object_labels。
theta()：
  def theta(self, obj, context="default"):
      t = self.placement["theta"][obj]            # 取这个物体的 preference record，例如 {"default": ["COUNTER_RIGHT", "SIDE_COUNTER"]}
      return list(t.get(context, t["default"]))   # 有 context-specific 列表（例如 "cooking"）就用它，否则用 "default"
- 为什么用 default：大多数物体在大多数 context 下偏好一样，只为特殊 context 写例外。
- 为什么返回 list：acceptable placements 是一个集合（可能多个位置都可以），list(...) 还会复制一份，避免调用者改到 profile 本身。
数学上这是 acceptable set Θ_h(o, c)：household h、物体 o、context c 下可以接受的 placements。
List 的顺序还编码了一个 habitual-first convention：第一个元素被当作 habitual（例如 put_back / clear_region 把物体放到 theta[0]；context_v1 START 先找 theta 列表）。这不是学出来的完整 preference ranking。
Timing presets（households_kitchen_p4.toml）：
| Parameter | A | B |
| Cooking interruption (cook_away_min) | 3–8 min | 12–25 min |
| Probability of Future A (future_A_prob) | 0.7 | 0.3 |
| Cleanup probability (cleanup_prob) | 0.9 | 0.5 |
| Cleanup delay (cleanup_delay_min) | 2–6 min | 5–15 min |
- cook_away_min：做菜中途离开厨房多久（均匀抽样，分钟→秒）。
- future_A_prob：回来后还需要 spice（Future A）的概率；否则 Future B。
- cleanup_prob：activity 结束后自己收拾的概率。
- cleanup_delay_min：结束后过多久才收拾。
（另外还有 onset、cook1/cook2 durations、reading 参数、tea program 参数等。）
Four households：K_AA、K_AB、K_BA、K_BB = 2 timing × 2 placement。但每个 preset 同时改了好几个参数（timing 改 pause、resume、futures、cleanup；placement 还改 clear_to = theta / aside 和 correct_prob），所以不是 perfectly isolated causal factorial。
Evidence boundary [verified]：四物体（spice, bowl, mug, tin）的 Phase IV kitchen 配置主要在 symbolic T1 tier 验证；1.2 的 sensor-derived 动画用的是更早的两物体 PRPL countertop binding（prpl_lab3d_p3_counter）和 H_AA。它们共用 household engine（hh2），但不是一个完全整合的四物体 sensor-derived deployment。不要暗示 DRAWER 或每个 symbolic placement 都是已验证的 robot manipulation destination：COUNTER_LEFT/COUNTER_RIGHT 有 strict CounterPick 验证；SIDE_COUNTER 在 embodied tier 只是 geometry（robot destination 只在 symbolic tier）；DRAWER 只给 resident（没有 drawer skill）。
图的说明：两个俯视图用同一 geometry（prpl_kitchen_p4.toml 的 x 顺序和比例）；green dashed = acceptable；"habitual" 标在 spice 当前位置（habitual = list 第一个）。A 的 TOML 加了换行（只是排版，内容和真实文件一致）。

ASSUMPTIONS
- Authored profiles，不是从真实人学来的；"stores it away / keeps it handy" 是设计的两个 archetype。
- Memory 和 preference 都是 placement-level，不是 pose/slot-level。
- Θ 列表顺序 = habitual-first convention，不是完整 ranking。

ADVISOR QUESTIONS
Q: Does the robot know which household it is in?
A: No. Θ, habits and timing are private; the robot only sees public history (theta, habitual and acceptable are forbidden tokens in it).
Q: Are the four households a factorial experiment?
A: Not a clean one. Each preset changes several parameters together, so we use them as contrasting households, not to isolate causal factors.
Q: Can you add a household without code?
A: Yes, a new [households] entry or preset in TOML. A new activity needs a program function (slide 1.6 notes, Tea).

SOURCES
- homeostasis@0dca140 experiments/w11/p2/configs/households_kitchen_p4.toml (v1.1): [placement.A], [placement.B], [timing.A/B], [households].
- experiments/w11/p2/configs/prpl_kitchen_p4.toml (region geometry + region status comments).
- experiments/w11/p2/hh2/profile.py#HouseholdProfile.from_config, theta, acceptable.
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP3/REPORT.md §E (profiles authored; presets not independent).

=== 1-5A
SAY
Once we have a household profile, we can generate different activities for that resident.
Let me use Interrupted Cooking as an example.
The resident first retrieves the spice and the bowl, uses both objects, and then temporarily leaves the kitchen.
However, when they return, there are two possible futures.
In Future A, the resident still needs both objects.
In Future B, the spice is no longer needed, but the resident needs the bowl and a clear preparation region.
At the time when the robot might intervene, these different future requirements are not necessarily observable.
That is why an object being left on the countertop does not automatically mean that it is ready to be put away.

UNDERSTAND
四层结构：HouseholdProfile → draw_intentions() → ActivityProgram → Resident primitives。
1) Intentions（hh2/profile.py#draw_intentions）：
  fut = "A" if rng.random() < tm["future_A_prob"] else "B"
  params = {"variant": f"future_{fut}", "cook1_s": _u(rng, tm["cook1_min"]),
            "away_s": _u(rng, tm["cook_away_min"]), "cook2_s": _u(rng, tm["cook2_min"])}
- rng 是这个 (household, seed) 专用的 "intentions" stream（rng_streams 用 SeedSequence([seed, hash(household)]) 分出 intentions / resident_outcomes / observations / policy 四个独立 stream）。
- rng.random() 在 [0, 1) 均匀抽一个数；小于 future_A_prob（A 习惯 0.7，B 习惯 0.3）→ Future A，否则 Future B。
- _u(rng, [lo, hi]) = rng.uniform(lo, hi) × 60：在分钟范围里均匀抽样，再换成秒。
- 同一个函数还抽 activity onset、cleanup（do 与否、delay）。
示意（illustrative，不是某次真实 run）：
  intent = {"variant": "future_A", "cook1_s": 360, "away_s": 300, "cook2_s": 420}
真实结构多一层：{"household", "activities": [{"id", "program", "onset_s", "params": {...}, "cleanup": {...}}], "forced", "sha"}。sha 是整个 dict 的 hash：Never 和 MOVE 的 matched comparison 用同一个 sha，保证 exogenous intentions 完全一样，差别只来自 robot。Robot 拿不到这个 dict。在 matched demonstrations（如 1.2 的视频）里 variant 可以被 experimenter 固定（forced=True，会改变 sha 并被记录）。
2) Object-level commitments（suspension 时的 private 知识）：
  r._set_commit(act, "bowl", "parked_needed")
  r._set_commit(act, "spice", "parked_needed" if fut == "future_A" else "released")
- parked_needed：物体暂时放着，但这个 activity 之后还要用（不应该被收走）。
- released：这个 activity 不再需要它（可以收起来了）。
- 其他状态：held（resident 打算拿/拿着）、in_use（正在用）。
- 所以同一个 activity 里，bowl 还需要、spice 可能已经不需要——这是 object-level，不是 activity-level 的判断。
- 注意：commitment 里的 "held" 是 resident 的 private intention state，不等于 sensor 确认的物理抓取。
- 这些 commitment 决定 g_t（resting-arrangement expectation 是否适用），只给 evaluator 用。
图的说明：上排四个状态是同一个 counter（左 prep | 右 storage），物体一开始在右边（P3 binding 的 S0）；Suspend 用虚线人形表示 resident 不在；Future A 的黑框 = 两个物体都还需要；Future B 的粉色区域 = 需要空出来的 PREP region，淡化的 spice = 已 released（不再需要），不是被移除。

ASSUMPTIONS
- Variant 在 episode 开始就抽好（exogenous），但 robot 观察不到；只有 resident 之后的行为会间接透露。
- 两个 future 是 authored 的 activity 结构；durations 是模拟时间。

ADVISOR QUESTIONS
Q: Could the robot infer the future from observation?
A: Not at suspension time. Both futures look identical then (objects parked, resident away). Only later behavior reveals it, which is exactly the WHEN problem.
Q: Why does Future B need a clear region?
A: It is an authored requirement of the second cooking step (kneading in the PREP footprint), declared in activity.REQUIREMENTS.
Q: Are matched comparisons really matched?
A: Yes for exogenous intentions (same sha). Endogenous actions such as search and clearing follow from the world and can differ; that difference is the measured consequence.

SOURCES
- homeostasis@0dca140 experiments/w11/p2/hh2/profile.py#draw_intentions, _u, rng_streams.
- experiments/w11/p2/hh2/activity.py#cooking (suspension commitments), REQUIREMENTS.
- experiments/w11/p2/hh2/resident.py#_set_commit, needed, g.
- Timing values: experiments/w11/p2/configs/households_kitchen_p4.toml [timing.A/B].

=== 1-5B
SAY
The activity program itself is relatively simple.
We specify the activity structure and its requirements, and sample the particular intentions for this activity.
We then execute the program through shared resident primitives.
However, what happens inside each primitive depends on the actual execution world.
For example, if the robot has already moved the spice, acquiring it again may require searching and retrieving it.
So the activity structure is scripted, but we do not need to predefine a separate human outcome for every possible robot intervention.

UNDERSTAND
真实实现 cooking(r, act, v)（hh2/activity.py）：
- r：resident controller（Resident 对象，提供 primitives：acquire / go / put / use / wait / clear_region ...）。
- act：这个 activity instance 的唯一 id，例如 "cooking#1"（commitments、events 都按它记）。
- v：抽好的 intentions params（variant、cook1_s、away_s、cook2_s）。
- yield from：program 是一个 generator；每个 primitive 也是 generator，产出一个 Action（有 duration）。yield from 表示 "把控制权交给这个 primitive，等它执行完（household clock 走到它的结束时间），再拿着它的返回值继续"。这就是 program 能和 robot 的 decision epochs 交错执行的原因。
- acquire(act, obj)：通过真实的 walk + inspect + take 拿到物体；返回 "nominal"（在预期位置拿到）/ "searched"（找过才拿到）/ "not_found"。
- not_found → _abandon()：activity 放弃，手里的东西放下。
- use(act, dur, objs, label)：一个 modeled duration interval（例如 cook1_s 秒），不模拟真正的烹饪物理。
Slide 伪代码 ↔ 真实代码：
  acquire("spice", "bowl")            ↔ for o in ("spice", "bowl"): _set_commit(o, "held"); acquire(act, o)（逐个获取；任一 not_found → abandon）；go(WZ)；put bowl→slot park, spice→slot prep；commit in_use
  use("spice", "bowl")                ↔ use(act, v["cook1_s"], ["spice", "bowl"], "cook1")
  suspend(intent.away_s)              ↔ 设 commitments（见 1-5A）；event "suspend"；go(AW)；wait(v["away_s"])；event "resume"；go(WZ)
  if variant == "future_A": acquire(spice, bowl, ctx=RESUME) ↔ 逐个 acquire(..., ctx="RESUME")，找不到就 abandon；use(cook2_s)；放回 prep
  else: acquire("bowl", ctx=RESUME); clear_region("PREP") ↔ acquire bowl（RESUME）；clear_region(act, PR, keep_held=("bowl",))；put bowl 到 prep slot（失败 → abandon "PREP still occupied"）；use(cook2_s, ["bowl"])
伪代码省略了：显式 navigation（go）、put down、commitment 更新、failure handling、最后的 complete event（complete 会把剩下的 commitments 全部 released）。acquire("spice", "bowl") 是概念上的简写，真实代码逐个物体获取。ctx="RESUME" 在 legacy memory_first 搜索模型里不改变顺序，在 context_v1 里改变（见 1.6）。
clear_region()：
- 先走到 prep 所在 zone，做一次 inspect_region（t_inspect 4 s）：用 footprint test 检查哪些 resting objects 的 footprint 和 required region（COUNTER_PREP 矩形）重叠——不是简单判断 "台面上有没有东西"。
- 对每个 obstruction（bowl 除外）：take（category clear），然后按 profile 的 clear_to：aside → 放到同一 counter 上 region 外的空 slot；theta → 搬到 theta[0]（再走回来）。
- 如果最后还是放不下 bowl → abandon。
注意：不要声称每个看起来的 "clearing benefit" 都一定记在 clear category 里——实际 category attribution 取决于 trace（例如 WP2 的 Future B 例子里，Never 的额外成本记在 recover，不在 clear）。
"World-dependent behavior" 的例子：robot 已经把 spice 移走 → resident 之后 acquire spice 时，第一处 inspection 落空 → find（继续 inspect 其他 placements）+ retrieve（拿到后带回）。这个结果不是为每种 intervention 预写的，而是 primitive 对真实 world 的反应。

ASSUMPTIONS
- Programs 是 scripted；durations 是 exogenous；primitives 的耗时来自 declared TimeModel。
- Primitive 在结束时刻对照 world 检查可行性（feasibility），所以 robot 在 primitive 中途 MOVE 会被 "遇到"。

ADVISOR QUESTIONS
Q: Did you script the human reaction to each robot action?
A: No. The program only says "acquire the bowl". Whether that is one look or a search depends on where the bowl actually is when the resident looks.
Q: What if an object can't be found at all?
A: Search continues over the declared placements; if nothing is found the activity is abandoned, and that is recorded.

SOURCES
- homeostasis@0dca140 experiments/w11/p2/hh2/activity.py#cooking, _abandon, REQUIREMENTS.
- experiments/w11/p2/hh2/resident.py#acquire, clear_region, _region_look, put, use, wait, _event.
- experiments/P4/WP2/REPORT.md §D (future B outcome; category caution) — numbers belong to ACT II.

=== 1-6
SAY
One important part of the resident model is how the resident actually finds and acquires an object.
Suppose I previously used the spice and left it on the preparation counter. The robot then moves it to its habitual storage location.
If I am starting a new activity, I may first look at the habitual storage location.
But if I am resuming an unfinished activity, I may first look where I remember leaving the spice.
If the object is no longer there, I need to inspect another location and potentially spend additional time searching and retrieving it.
So we introduce a context-dependent search model while keeping the original memory-first behavior as another configurable hypothesis.
The same acquisition mechanism can be reused across different activities.
For example, the newly added Tea activity uses the same primitives for fetching objects, waiting, resuming, and retrieving objects again.
We do not need to implement a separate reaction system for every activity.

UNDERSTAND
Resident memory（private）：
  memory = {"spice": "COUNTER_LEFT", "bowl": "COUNTER_RIGHT"}   # illustrative
存的是 placement region，不是 exact pose 或 slot 坐标。memory 只会因 resident 自己的动作（own_action）、自己的 inspection、或 informed / witnessed 而更新（mem_log 记录来源）。
expected_order()（search_model = "context_v1"）：
  order = rem_l + hab if ctx == "RESUME" or rem_recent else hab + rem_l
- rem_l：有效的 remembered placement 列表（memory 里有值且不是 HELD → [placement]，否则 []）。
- hab：theta(obj, context()) = 有序的 acceptable placements（habitual 在前）。
- ctx：START（新开始一个 activity 的获取）或 RESUME（program 显式标注的 "回来继续" 的获取）。
- rem_recent：可选的 recency 优先（search_cfg["recent_s"]，默认 None = 关闭）；开启时，最近自己放下的记忆也排在前面。
- 最后去重（同一个 placement 只出现一次）。
所以 START 先找整个 acceptable 列表（不只是第一个），然后才是记忆；RESUME 先找记得的位置。
Fallback：expected 列表都落空后，按 fallback_order() 搜 household 已知的 declared placements：zone_order（默认，当前 zone 优先，再按名字，deterministic）或 seeded random（独立的 search_rng stream）。不会重复 inspect 同一个 placement；从不 query 物体的真实位置。
look() 的重要限制：
  present = self.w.placement_of(obj) == placement
resident 走到那个 placement 并 inspect 之后，得到准确的 local 信息（在 / 不在，以及那里还有哪些物体）。这是 modeled local inspection，不是真实的人类视觉感知。
take()：
  self.w.resident_take(obj, t)      # execution world：物体被 resident 拿起（world state 改变）
  self.holding.append(obj)          # resident 状态：手里拿着它
  self._mem(obj, HELD, "own_action")   # private memory：记为 HELD，来源 own_action
（take 前还会检查物体确实还在那个 placement 且 resident 在对应 zone，否则返回 not_there。）
Declared TimeModel：v_walk_mps = 1.0, t_inspect_s = 4.0, t_take_s = 3.0, t_put_s = 3.0。走路时间 = declared route length / 1.0 m/s；inspect / take / put 是固定时长。都是模拟假设，不是 human-subject measurement。
Total action time vs effort categories：所有动作都有时间，但 effort（W07 eq. 1）只算 find / retrieve / clear / recover。在 frozen convention 里，第一次去 expected location 的 walk + inspection 算 nominal activity；之后的搜索 inspection 算 find，搜到后 take 并带回算 retrieve。候选的 attr_v2 会把失败的 expected-location access 也算进 find，但还没有取代已批准的 metric。
CLEANUP 用单独的 put_back 行为（legacy）+ cleanup_reaction（search：找不到就 verification search；trust：认为已经被收好，memory := theta[0]）。
代码默认 search_model = "memory_first"（legacy：remembered → theta → 其他 placements，不分 START/RESUME）；context_v1 是 opt-in。1.2 视频用的是 memory_first。
图的说明：household A（spice 的 habitual = side counter）；记得的位置 = prep；robot 把 spice 移到 side counter。注意在这个 kitchen 里 SIDE_COUNTER 只是 symbolic tier 的 robot destination（embodied tier 没有 verified MOVE），这页讲的是 resident 机制（WP3，T1）。人从右边出发（AWAY 在 config 里位于右前方）是示意；真实 cooking program 在 RESUME 时先走回 workspace zone（nominal activity）再 acquire。
Activity extensibility —— Tea（解释性伪代码）：
  def tea(intent):
      make_room(2)                  # = scenarios.make_room(r, act, 2)：先把 worktop 上的遗留物清走（clear effort）
      acquire("mug")                # START access
      acquire("tin")                # START access
      use("mug", "tin")             # = use(act, v["scoop_s"], ["mug", "tin"], "scoop")（之前还有 go(WZ)、put mug/tin）
      release("tin")                # = _set_commit(act, "tin", "released")；同时 mug = parked_needed
      suspend(intent.steep_s)       # = event "suspend" + go(AW) + wait(v["steep_s"])
      if intent.variant == "forget":
          abandon()                 # = event "abandon"（茶忘了）
      else:
          acquire("mug", ctx="RESUME")   # RESUME access
          drink()                   # = use(act, v["drink_s"], ["mug"], "drink")；然后 put mug、complete
加 Tea 需要：一个局部的 program function（约 40 行）、registry（PROGRAMS）和 REQUIREMENTS entry、每个 timing preset 的 [timing.*.programs.tea] 参数块；draw_intentions 增加了一个 generic config-driven branch（legacy branches 不变）。这说明 resident behavior mechanisms 可复用，不是自动生成任意 human activities。

ASSUMPTIONS
- Context-dependent search 是 configurable behavioral hypothesis [hypothesis]，没有用人类数据验证。
- look() 是完美的 local inspection；memory 是 placement-level。
- TimeModel 是 declared simulated assumption。
- WP3 证据在 symbolic T1 tier。

ADVISOR QUESTIONS
Q: Which search model is right?
A: We don't know; that is why both are configurable. In WP3 (T1, dev seeds) the WHERE cost of an acceptable-but-not-habitual placement depended on it: day-1 ΔE_H 0.0 s under memory_first (informed) vs −7.5 ± 4.1 s under context_v1 (80 matched pairs per cell). So a learner either has to model it or measure it.
Q: Does the resident cheat by knowing where the object is?
A: No global query. It only learns whether the object is at the placement it physically inspects.
Q: Is Tea a new reaction system?
A: No. It reuses acquire, release, suspend and resume; only the program and its parameters are new.

SOURCES
- homeostasis@0dca140 experiments/w11/p2/hh2/resident.py#expected_order, fallback_order, acquire, _acquire_context, _acquire_memory_first, look, take, put_back, TimeModel.
- experiments/w11/p2/hh2/activity.py#tea, PROGRAMS; hh2/profile.py#draw_intentions (generic program branch).
- experiments/w11/p2/configs/households_kitchen_p4.toml [time_model], [timing.*.programs.tea].
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP3/REPORT.md §A–E.

=== 1-7
SAY
On the robot side, we continue using the perception-grounded approach from the previous meeting.
The robot receives RGB-D images. Using depth information and camera calibration, we can reconstruct three-dimensional points and detect individual object instances.
But detecting an object is not the same as knowing which household object it is.
For example, if the resident moves two similar objects while the robot is not observing them, their identities may become ambiguous.
We therefore maintain object correspondence over time using spatial continuity and appearance information.
We also record whether the resident is detected in the observation region and how object arrangements change between observations.
These observations are converted into a public history, which is available to the household-level policy.
However, the robot still does not directly know which activity the resident is performing or whether the resident has finished using an object.
This distinction will become important when we discuss the observation problem.

UNDERSTAND
RGB-D 基础：
- RGB = 每个像素的颜色；Depth = 每个像素到相机的距离 z。
- Intrinsics K（f_x, f_y, c_x, c_y）：相机内部的 focal length 和 principal point，决定像素和相机坐标的关系。
- Extrinsics T（相机在 world 里的 pose = 旋转 R + 平移 t）：外部相机来自 declared mount（EXT_CORNER：eye (-0.12, 1.05, 1.95) 看向 (0.30, 1.60, 0.83)，fov 60°，640×360）；robot 的 base / wrist 相机来自 forward kinematics（用 robot 自己的关节角，即 proprioception）。
Pinhole back-projection（illustrative）：x_c = (u − c_x) z / f_x，y_c = (v − c_y) z / f_y，z_c = z。(u, v) 是像素坐标，z 是该像素的 depth；得到相机坐标系里的点 (x_c, y_c, z_c)。再用 p_world = R p_cam + t 变到 world 坐标——没有 camera pose 就不知道这些点在厨房的哪里，也就没法和 placement regions 比较。
Detection：每个 view 有一张 declared empty-scene background depth（_calibrate：把所有 cube 移走、resident 设为 AWAY 时拍一次——这是 privileged calibration）。比 background 更近的 depth 像素 = foreground，聚成 cube 大小的 instance，得到 3D 位置；同一 capture instant 的多个 view（external corner + base + wrist）融合到同一个 world 坐标表示。物体是 declared model 的 cube proxies——不是通用的 semantic household-object recognition。
Detection vs identity：detection 只说 "这里有一个盒子"；identity 要回答 "它是 spice 还是 bowl"。TimedTracker：
- Declared initial identity seeds：在 declared S0 位置给每个物体一个 identity（privileged，public reset）。
- Position continuity：一个 track 上次被正面观测到的时间 ≤ cont_s（90 s）→ 认为被连续观察，按位置延续 identity。
- Appearance consistency：超过 90 s 没看到（例如被 resident 拿走）→ 按颜色 re-identify。
- Time-bounded continuity：90 s 是 declared window，不是 "90 s 内 identity 一定正确" 的假设；v2 加了 post-hoc appearance + competitor consistency 检查。
- Identity ambiguity：两个看起来一样的物体 → 报 ambiguous（ambiguity set），不猜。
- v2.2：不在支撑面上的 instance（在 resident 手里、在空中）不会占用 household identity——这是修复 lookalike 在手里互换导致错误 identity 的关键一步。
- 稀疏 snapshot 下，lookalike 在两次观测之间的互换本质上不可观测（declared risk）。
Human detector（A5）：对 declared zone volume（例如 COUNTER_FRONT）做 zone-level 检测，检测的是 calibrated proxy（高的亮色 blob 的 3D 点落在 zone 里）。输出 detected / not_detected_covered（zone 可见但没人）/ unobserved（zone 看不到）。不是 activity recognition。
Illustrative observation record：
  observation = {"t": 120,
                 "human": {"COUNTER_FRONT": "detected"},
                 "objects": {"spice": "COUNTER_LEFT", "bowl": None},
                 "object_state": {"spice": "detected", "bowl": "unobserved"}}
- t：capture 时间（household 秒）。
- human：每个 declared zone 的状态。
- objects：每个物体被识别到的 placement；None = 这次没有可靠地识别到它的位置——不代表 bowl 不存在了。
- object_state：detected（slide 上叫 identified，按 position/appearance 识别到）/ ambiguous / not_detected_covered（应该能看到但没检测到 = positive evidence of absence）/ unobserved。
真实 record 还有 tag、tier 两个字段（OBS_KEYS）。
PublicHistory._derive()：把这次 observation 和上次比较，生成 typed events：object_seen、resident_arrived / resident_left、relocated（如果和自己的 MOVE 报告一致 → actor robot_self；否则 not_robot，基于 single-resident 假设）、held_inferred、put_down_inferred、appeared、disappeared（actor unknown）、robot_move（来自自己的 report）、resident_feedback。这些 events 来自观测到的 state change，不是从 resident 的 private activity log 拿的。
Slide 下方的 timeline 是 1.2 那个 run 的真实 public events（H_AA, Future B, seed 100, sensor tier）：3 min resident_arrived + spice、bowl relocated right→left（not_robot, inferred）；9 min resident_left；10 min robot_move spice left→right；13 min resident_arrived；19 min resident_left；24 min spice、bowl disappeared（actor unknown）——cleanup 后两个物体相距约 1 cm，深度 cluster 合并，之后都报 unknown（不是 wrong）。
左上的相机画面：V1 是 REPLAY（H_AA s100 Future A、Never 的 T1 trace 在 PrplLab3D 里重放的真实 sensor renders）；只显示 external corner panel（srcRect crop）；绿框 = per-frame depth instance，白框 = person detection；V1 没有 tracking；10 个 moments × 3 s。
不支持：直接的 use recognition、可靠的 held-object state inference。

ASSUMPTIONS
- Privileged：empty-scene background calibration、S0 identity seed、declared geometry / object model / camera mounts。
- Distinguishable colours 是 declared；lookalike 情况下 fail closed（ambiguous）。
- Point clusters 是示意图，不是测量的 point cloud。
- V1 是 replay：resident 不会对观测动作作出反应。

ADVISOR QUESTIONS
Q: What happens with identical objects (W09 question)?
A: If identity cannot be resolved the tracker reports "ambiguous" instead of guessing, and the robot then does not act on that object (slide 1.8: 0/7 attempts).
Q: Why 90 s?
A: A declared window longer than one 60 s epoch, so an object seen at consecutive captures keeps its identity. It is not an unconditional guarantee, and swaps between snapshots remain unobservable.
Q: Can the robot tell what the resident is doing?
A: No. It sees zone-level presence and object arrangement changes, not activities or whether an object is still needed.

SOURCES
- homeostasis@0dca140 experiments/w11/p2/hh2/prpl_sensor.py (EXT_CORNER, P_BACK, PrplSensorObserver.observe, _calibrate, views).
- experiments/w11/p2/hh2/perception_core.py#PerceptionCore.observe, TimedTracker; experiments/w11/a4/cube_tracker.py; experiments/w11/a5/human_detector.py (VALUES).
- experiments/w11/p2/hh2/history.py#PublicHistory._derive, OBS_KEYS.
- Events: runs/wp2/sens_distinct/sensor/prpl_counter_H_AA_cooking-future_B_ProbeMove_s100/public_events.json (identical in sens_distinct_cont_v1).
- Camera view: experiments/P4/media/V1_observation_comparison.mp4 sha256 8ebdb15b83a703ced25ef71acd8dae8cd838f7107a680f67ea862d68e65c31b2 → slides/act1_build/media/V1_observation_comparison_m00-m09_1080p_3s.gif (PROVENANCE.json).
- Receipts: experiments/P4/WP2/REPORT.md §A, identity-continuity table; WP1 REPORT (observation configurations).

=== 1-8A
SAY
Once the household-level policy decides which object to move and where, we still need to translate that decision into an actual physical action.
For the household-level decision, knowing that the spice is on the left side of the countertop may already be sufficient.
But for manipulation, we need a much more accurate object pose.
So before executing a MOVE, the robot takes another local observation using its onboard cameras.
We reconstruct the physical state required by the planner using perceived object poses, robot proprioception, and declared scene geometry.
We then pass this reconstructed state to the existing KinDER bilevel planner.
Because we now need to retrieve objects from a countertop rather than only from the floor, I also added a CounterPick skill.
It allows the robot to approach, grasp, lift, and retreat from the countertop.
The resulting plan is then executed in the actual simulation environment.

UNDERSTAND
为什么 region 信息不够：policy 只需要 "spice 在 COUNTER_LEFT"，但抓取需要几毫米精度的 position + yaw。外部 corner 相机对远处物体的 pose fit 误差可达 29–32 mm / 90°（WP2 REPORT §B），而 onboard P_back 只有 1.0–1.7 mm。
PrplSensorObserver.local_look(target)：
1. 取出当前 identified 的 target 位置（last observation 里的 identified[target]；没有 → refuse "target_not_identified"）。
2. 如果 robot 不在 declared park pose P_back，先回去（park("local_look")）。
3. 用 onboard base + wrist 相机拍一次。
4. 检测 candidate object instances（depth background → instances → fuse）。
5. 找到离 sensed 位置最近、距离 < GATE_M（0.15 m）的 instance。
6. Nearest-neighbor margin test：最近的必须 < NEAR_M（0.06 m），而且第二近的要至少远 MARGIN_M（0.05 m）。（Repair 1：两个物体相距 0.13 m 时都落在 0.15 m gate 里，原来的规则会 refuse。）
7. 不能唯一关联 → refuse（"local_look_target_not_unique"），不执行。
这是一个 fixed local-observation protocol，不是 general active-viewpoint planner。
Reconstructed planning world：KinDER 的 planner 需要 structured physical state（一个固定格式的数值向量），不是 raw images。
  out = np.full(space.shape, np.nan)
NaN = "这个字段还没有被赋予合法的值"。最后如果还有 NaN → refuse "unfilled_fields"。两物体的 PrplLab3D-o2 planning state 有 50 个字段（robot 19 + 每个 cube 12 + kitchen pose 7，我在 env 里实测），是 structured physical state，不是 learned embedding。
概念伪代码（真实：hh2/prpl_sensor.py#build_prpl_planning_obs）：
  out[robot_fields]  = proprioception       # robot 自己的关节 / 底座 / gripper 字段，从 observation vector 里只读 robot 字段（proprioception analogue）
  out[fixture_fields] = known_geometry      # kitchen fixture pose = env config 的 declared lab_pose
  out[target_pose]   = local_look_fit       # target：local look 的 masks → fit_cube 得到 pose
  out[other_poses]   = perceived_estimates  # 其他物体：这次 perceived 的 pose；看不到的 → 按 occupancy mode 处理
另外每个 cube 的 model 字段（object_type、half extents、grasp_active = 0）来自 declared object model。其他物体的真实 state 字段绝不能 copy 进来。
fit_cube()（W09 homeostasis.perception.scene）：从 instance masks 取 3D 点，去掉支撑面以下 / 附近的点（declared support height z_top），用 declared cube geometry 拟合出 position + yaw；点太少（< 10）→ fit 失败 → refuse。
Per-field provenance ledger：每个字段写明来源，例如 "robot proprioception + gripper state"、"declared fixture prior"、"LOCAL LOOK fit (n pts)"、"perceived now"、"NOT PERCEIVED → excluded"；每个 MOVE report 都带这个 ledger。
Truth-perturbation test：把所有 non-robot 的真实字段随机扰动（σ 0.5）→ 重建出的 planning vector bit-identical。它证明：被测试的 reconstruction 输出不读这些被禁止的 truth fields。它不证明整个系统没有任何 privileged assumption（calibration、S0 seed、declared geometry 仍然是 privileged）。
Unknown occupancy（两个模式）：
- exclude（legacy，WP2 loop 用的）：看不到的物体从 planning scene 里移除（放到 off-scene pose），unknown-as-absent。
- conservative：最近（≤ 600 s）的 last-known pose 保留为障碍；如果一个 unknown 物体最后被看到的位置就是 destination → refuse。
Unknown obstacle handling 仍不完整；conservative 不是 general safety guarantee（control N4：exclude 模式下 "碰巧" strict 成功，没有 safety claim）。
Bilevel planning：
- 离散层：PickCounterLeft(spice) → PlaceRight(spice)（symbolic operators）。
- 连续层：base position、approach parameters、arm configuration、grasp、motion feasibility、collision checking（在它自己根据 reconstructed state 建的 kitchen 副本里检查）。
- Planner 从估计的 state 重建一个物理环境，在里面搜索可执行的 plan；然后在原环境里执行。执行是 open-loop：plan 一次（reset 时），执行反馈不回到 plan。执行前的 local look 不是 continuous visual feedback，也不 replan。
CounterPick（application-side skill，experiments/w11/p3/counter_skill.py）：
- 为什么需要：upstream PrplLab3D Pick 是 floor skill——base pose 会落在 counter 里面，pre-grasp / descent 路径不检查 arm-vs-counter 碰撞。
- 阶段：navigate（base 到 counter 前，collision-checked）→ approach（到前方 pre-grasp，再直线滑到 grasp pose）→ close（gripper 闭合；env 只在恰好一个物体在 EE zone 时 grasp）→ lift（6 cm）→ retreat（向后 15 cm）→ retract（collision-checked 回 HOME）。Place 复用 upstream Place。
- 依赖 declared countertop geometry（台面高度、开放的一侧）和测试过的 approach ranges（top 模式 base distance 0.53–0.62 m，lateral ±0.10 m）。不是任意 countertop manipulation 的保证。
图的说明：左 = execution world（实线），robot 抬臂用 wrist camera 做 local look（蓝色 FOV）；右 = reconstructed planning world（灰色虚线），三段虚线 = pick → carry/place → retreat；两个箭头 = reconstruction（左→右）和 execute plan（右→左）。

ASSUMPTIONS
- Declared geometry、object model、camera mounts、background calibration、S0 seed 是 privileged inputs。
- Open-loop execution；fixed local-look protocol；只测了 COUNTER_LEFT → COUNTER_RIGHT 一个 transition。
- 两物体；resident proxy non-colliding。

ADVISOR QUESTIONS
Q: Is the planner using simulator truth?
A: Only the robot's own fields (a proprioception analogue). Object poses come from the local look or current perception, and fixtures from the declared configuration. Perturbing every non-robot truth field leaves the planning vector bit-identical.
Q: How does verification in the planner's model relate to real success?
A: The planner checks feasibility in its reconstructed copy. Success is judged separately, in the execution world, by the strict evaluator on simulator truth (next slide).
Q: What if the target is next to another object?
A: The nearest-neighbour margin test separates objects about 0.13 m apart: the controls with the other object adjacent (P1–P3) were 3/3 strict. If the nearest candidate is not clearly unique, the robot refuses; with the resident standing in front of the target during the local look (N2), it refused.

SOURCES
- homeostasis@0dca140 experiments/w11/p2/hh2/prpl_sensor.py#PrplSensorObserver.local_look (GATE_M, NEAR_M, MARGIN_M), build_prpl_planning_obs, _fit, PrplSensorCounterWorld.robot_move.
- experiments/w11/p2/hh2/prpl_env.py#PrplWorld.robot_move (BilevelPlanningAgent, open-loop note).
- experiments/w11/p3/counter_skill.py (module docstring, PHASES, PARAM_RANGE, counter_models).
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP2/REPORT.md §B, §C, §E; docs/2026-12-04_pipeline_explainer.md steps 6–9.
- Planning-vector size: measured gym.make("kinder/PrplLab3D-o2-v0").observation_space.shape = (50,) on prpl-ws-0, 2026-12-05.

=== 1-8B
SAY
In the current sensor-derived PRPLLab3D experiments, all seven attempted MOVEs with distinguishable objects satisfied our strict execution criteria.
The corresponding human outcomes were also identical to the matched privileged reference.
However, when the objects had identical appearances and their identities became unresolved, the robot did not execute any MOVEs.
So we now have a working perception-to-action loop in PRPLLab3D under these scoped conditions.
Object identity and unknown occupancy remain important limitations.
Now that we can physically execute interventions and generate human responses, the next question is: does a successful MOVE actually help the human?

UNDERSTAND
Strict MOVE contract（evaluator，在 simulator truth 上判定）：
- 抓到的是 intended object，而且只有它（grasped_sequence == [target]）。
- 最终在正确的 destination region（final_placement == dest）。
- 整个 trajectory 中任何 non-target 物体的最大位移 < 5 mm（PrplCounterWorld 在每个 env.step 记录 max displacement）。
- 没有 collision-reverted steps（动作非零但 robot 没动 = 被碰撞回退）。
- 结束时 gripper 为空。
- Plan 完整执行（plan_completed，包括 retreat / retract）。
Strict evaluator 用 simulator truth；ordinary policy 只拿到允许的 observation 和 action report（target、dest、source、completion、placed、robot_time_s）。
Exact validation conditions（experiments/P4/WP2/REPORT.md）：
- KinDER PrplLab3D-o2；spice、bowl 两个 cube proxies；Interrupted Cooking。
- ProbeMove，target 由 experimenter 选（spice），k = 2，public trigger。
- Development seeds 100–102（复用 P3 seeds，不是 fresh holdout），组合成 7 个 cases：H_AA Future B s100、Future A s100、Future B s101、Future A s101、H_AB Future B s100、Future A s100、H_AA Future B s102。
- 60 s decision epochs；combined external corner + onboard sensing；reconstructed planning（occupancy = exclude）；matched privileged reference（同样 cases，truth observation + truth planning）。
Distinguishable objects [verified, loop_sens_distinct.json]：7 attempted、7 executed、7 strict；matched Human Effort（C_H）和 Preference Burden（M_h）在 7/7 cases 与 privileged reference 完全相同（同一个 intentions sha、同一个 MOVE epoch）。0 wrong placement reports / 1,138；resident 在 counter 的每个 epoch 都被检测到，0 false positive；planning-pose error ≤ 1.9 mm / 0.2°。
Lookalike objects [verified, loop_sens_lookalike.json]：7 cases，0 MOVE attempts——resident 手持搬运后 identity ambiguous（150–158/162 object-epochs），所以 robot 一直 WAIT，结果等于 Never。这是对 uncertainty 的 conservative handling，不是成功的 re-identification。不要写 "0/7 success"：根本没有 physical MOVE 被尝试。
Controls（wp2_controls.json）：P1–P3 不同 source 3/3 strict；N1 lookalike 在没被观察时互换 → refuse as ambiguous（修复之前：robot 搬错了 bowl，non-target 位移 1,502 mm，被 strict contract 抓到——这是发现的 defect 之一）；N2 resident 挡在 target 前 → refuse；N3 stale belief → refuse；N4 destination 有 unknown occupancy：conservative refuse，exclude 碰巧 strict。
这些是 scoped development cases，不是 held-out generalization experiments。Physical environment、resident model、observation assumptions、manipulation capabilities 都有限。

ASSUMPTIONS
- Dev seeds 100–102（reused），只有 7 个 cases；两个物体；一个 transition（COUNTER_LEFT → COUNTER_RIGHT）。
- Identity：distinct colours declared；lookalike fail closed。Unknown occupancy：WP2 loop 用 exclude（unknown-as-absent）。
- Strict 判定用 simulator truth（evaluator only）。
- V6 视频来自 tracker v1 run；所有报告的数字用 v2.2（15/15 rows identical）。

ADVISOR QUESTIONS
Q: Is 7/7 a generalization result?
A: No. It is 7 development cases on reused seeds with two objects and one transition. It shows that the loop works end to end under these conditions.
Q: Why not re-identify the lookalikes?
A: With sparse snapshots, a swap in the resident's hand is unobservable; refusing is the correct behavior. Resolving it needs more observation or interaction (later sections).
Q: Does a strict MOVE help the human?
A: That is the next question. Physical success does not imply human benefit; see the next section.

SOURCES
- weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/WP2/REPORT.md §D (loop table), §E (controls), identity-continuity table.
- experiments/P4/WP2/loop_sens_distinct.json, loop_sens_lookalike.json, loop_priv.json, wp2_controls.json (7/7 strict, 0/7 attempts and matched C_H/M_h re-checked from these files on 2026-12-05).
- homeostasis@0dca140 experiments/w11/p2/hh2/prpl_env.py#PrplWorld.robot_move (full_move_strict), PrplCounterWorld.robot_move (trajectory-max displacement).
- experiments/w11/p4/run_prpl_sensor_loop.py (tiers, appearance, occupancy).
