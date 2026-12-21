# Idea 02 as the approach layer of Idea 01 · logic skeleton | W13 | 2026-12-20 (v2.1)
Status: **APPROVED by Ruby (2026-12-20) as the logic skeleton of the W13 report and slides.** Scientific content remains PROPOSED / hypothesis; nothing below is experimentally verified.
Origin: Work session 2026-12-20. v1 = fill-in requested by Ruby; v2 = question part unchanged, approach part rebuilt on the four-step argument and the opponent table (Ruby: "我认可这条论证线"). Ruby's decisions in §3.
Inputs: W12 meeting transcript (Tom L135–138, Yixuan L144/L153), Tom's Slack 12-09/10/11, Idea 01 freeze (`2026-12-19_research_idea01-freeze.md`), Idea 01 slide spec v1, W12 source registers, W11 README.

## 0. Why Idea 02 is an approach, not a second claim
Idea 01 改的是 Patel 的"记分方式"：原来只给完成的任务记分，我们多记一项"家里的状态好不好"。如果 Idea 02 被说成"把状态扩展成状态加观测"，那就是第二次改 formulation，是第二个 Type 2 claim，不是 approach。

解法：**Idea 01 的新记分项里本来就藏着一个看不见的量。** 我们给"家里状态"记分时，要问的是"这本书现在算不算放错了"。答案取决于阅读是停了还是结束了。这个"停了还是结束了"在 Idea 01 的 formulation 里已经写进去了，就是那个 applicability。Patel 的 formulation 里也早就有一个看不见的人的状态，机器人只能看到场景和历史。所以**部分可观测不是 Idea 02 新加的，它是 Idea 01 的记分方式自己带进来的后果**。Idea 02 不改 formulation，它回答的是：既然新的记分方式依赖一个看不见的量，机器人该怎么决定。问、看、等，都是机器人的动作，Patel 的框架里机器人动作本来就可以有代价，不需要新概念。

一句话版本：**Idea 01 的扩展，把机器人需要知道的东西从"场景里的事实"变成了"人脑子里的事实"。场景里的事实可以看，人脑子里的事实只能问。**

## 1. Fill-in (v2)

### 1a. Question part (unchanged from v1, 2026-12-20)

**我们的 Idea 01 是：** 让机器人维护家的状态，而不只是帮完下一个任务。"Maintain the home, not just the next task."

**Idea 01 的存在是因为现有的工作只考虑到了：** 三种东西。Patel 一线的 proactive assistance，给人即将要做的任务提前把东西准备好，并且只给"完成了的任务"记分 [verified, Patel 2026 Eq. 2]。Stein 一线的 anticipation，让机器人在没有任务时也行动，但行动的理由是"降低未来任务的预期代价" [verified, Dhakal 2023 Eq. 3–4]。整理类工作的 preference learning，学这家人东西该放哪，但它是一次性的"收拾干净"，没有时间维度。

**而没有考虑到：** 家里的状态本身在两个任务之间也有价值，而且这个价值随时间累积、因家庭而异、因当下的活动而变。一本书在桌上摆七个小时和摆一个小时，不是同一件事；同一本书在正在阅读时摆在桌上根本不算错。

**这一点很重要是因为：** 书的例子。阅读结束了，近期不会再看，这家人自己也不打算收，机器人晚些时候要来摆餐桌。Patel 式的机器人会一直等，因为没有任何任务需要这本书。Stein 式的机器人可能把书挪到旁边的餐边柜，因为那样摆餐桌更省事。只有在乎状态的机器人会把书送回书架，因为这家人就想让它在书架上。三种机器人都"没做错"，但只有第三种做了住户真正想要的事。再加三个对照：取消摆餐桌的任务，维护仍然有意义；换一户人家，书该去的地方变了；阅读只是暂停，那就该等。

**因此我们希望设计一个：** 同时考虑"任务收益"和"家的状态"两种价值的决策方式，两种价值分开报告，不合成一个分数。

**因此我们这个 idea 是一个 type 2 的 claim，参照工作 Robots That Take Initiative 提出的 formulation 是：** 人按自己的目标行动，机器人观察场景和历史，选动作去改变环境；评价方式是和"没有机器人"的平行世界比，看机器人多帮人完成了多少有价值的目标，减去机器人给人添了多少额外动作 [verified, §II-A, §III-A3]。

> $$
> V_{\mathrm{goal}}(\xi) = \sum_{g_t \in G_c} v(g_t,s_t,h_t)
> $$
>
> 只对**已完成的目标** $$G_c$$ 求和。
>
> $$
> \pi_r = \operatorname*{arg\,max}_{\pi_r} \mathbb{E}[\Delta V_{\mathrm{goal}} - \Delta C]
> $$
>
> $$
> \Delta = \text{有机器人} - \text{没有机器人}
> $$
>
> $$\xi$$ 一段家庭轨迹 · $$s_t$$ 场景 · $$h_t$$ 人的隐藏状态 · $$\Delta C$$ 机器人给人添的额外动作

**在我们这个新的 gap 面前，他的 formulation 没有考虑到：** 价值只在目标完成的那一刻结算，两次结算之间环境是什么样子不计分：在两次完成之间，$$V_{\mathrm{goal}}$$ 是一个常数。所以一个东西放错了位置摆多久、在哪一户人家算放错、在什么活动期间不算放错，这三件事在他的记分里都不存在。

**因此我们对他的 formulation 进行扩展，做出了这样的关键调整：** 在原有的任务价值旁边加一项状态价值，按时间累积：每个时刻，看有多少物品处在"这家人不接受的位置"，而且只在"当前活动允许它归位"的时候才算。也就是 WHERE（这家人接受的摆放）乘以 WHEN（现在是否该归位）。两项价值并列报告。[PROPOSED，已冻结为汇报框架，未验证]

> $$
> V_{\mathrm{state}}(\xi;\theta) = -\frac{1}{T}\int_0^T D_\theta(s_t,z_t)\,\mathrm{d}t
> $$
>
> 按**时间**累积，不按完成次数。
>
> $$
> D_\theta(s_t,z_t) = \frac{1}{\lvert O\rvert}\sum_{o \in O}\underbrace{q_t(o)}_{\text{WHEN}}\cdot\underbrace{\mathbf{1}\!\left[\ell_t(o)\notin\Theta_\theta(o)\right]}_{\text{WHERE}}
> $$
>
> $$\theta$$ 这家人的偏好 · $$z_t$$ 隐藏的活动状态（暂停 / 结束）· $$q_t(o)$$ 物品 $$o$$ 现在是否该归位 · $$\ell_t(o)$$ 物品现在的位置 · $$\Theta_\theta(o)$$ 这家人接受的位置
>
> 报告一对结果，不合成一个分数。
>
> $$
> \left(\mathbb{E}[\Delta V_{\mathrm{goal}} - \Delta C],\,\mathbb{E}[\Delta V_{\mathrm{state}}]\right)
> $$

改动只在价值项：人的模型、机器人的动作、与"没有机器人"比较的方式，全部沿用 Patel。

**因此，总结，我们的 claim 是：** 只盯着任务的 proactive assistance，哪怕任务预测完全准确，也会漏掉有价值的维护行为；显式地对家的状态推理，能在任务收益和状态维护出现分歧的场景里做出更好的取舍。[hypothesis]

---

### 1b. Approach part (rebuilt, v2)

**目前已有的 approach 有：** Patel 的 GAP，从被动的历史日志里学 routine，预测下一个目标，生成候选动作，用学到的"接受度"和提前量打分，然后直接动手 [verified]。SLaTe-PRO，在预测之外允许向人提问（activity query 与 object query），问什么由"哪个问题最能减少预测的不确定性"决定 [verified, 2309.06252 §5.2]。Stein 一线的 anticipatory planning，用预期的未来任务代价指导现在的动作 [verified]。Line 3 的 when-to-act 工作把"不打断人"当作硬约束 [verified, 2605.01368]。

**但是他们都没有考虑到：** 两件事。

第一，**相同的不确定性，对下一步决策的价值可能完全不同。** 现有的提问方法按熵选问题：哪个问题最能减少预测的不确定性，就问哪个。但一个比特的不确定性，有的会翻转机器人该不该动手，有的不管答案如何机器人都做同一件事。熵看不见这个区别。

第二，**我们的扩展引入的隐藏量，全部在人脑子里，而不在场景里。** 对比两边各自需要知道什么：

| | 需要知道什么 | 它在哪里 | 怎么获得 |
|---|---|---|---|
| Patel 需要的（$$g_{t+1},\,\ell_t$$） | 接下来会用什么、大概几点、东西现在在哪 | 场景里、routine 统计里 | 看，加上从日志里学 |
| 我们额外需要的 WHEN（$$z_t \to q_t$$） | 阅读是暂停还是结束 | 人的意图里 | 看不出来；等要按小时付费；问一句就知道 |
| 我们额外需要的 WHERE（$$\Theta_\theta$$） | 这家人接受的摆放位置 | 人的偏好里 | 被动学要等人自己挪，很多东西几个月才挪一次；学会之前每天按"放错"计费 |
| 我们额外需要的"在不在乎"（$$\theta$$ 的强度） | 这家人是否在意书在桌上 | 偏好的强度里 | 物体轨迹里完全没有痕迹；问住户是唯一独立来源 |

所以 Idea 01 的扩展不是"多了一点不确定性"，而是**换了一种不确定性**：从可以观察的，换成了只能询问的。现有方法的摄像头和推理都对着场景使劲，而答案不在场景里。

**因此很难解决我们 claim 提出的难题，例子：** 两层。

先说随机性为什么变贵了。Patel 式的机器人靠 routine 预测，routine 能告诉你"这家人通常几点读书"，告诉不了你"今天这一次读多久"。在 Patel 的记分里这不太要紧：猜错了，人立刻纠正，记一次错，结束。在我们的记分里就要紧了，因为错误按小时计费，而且两个方向都罚：收早了，人要找书，还打断了阅读；收晚了，书在桌上多摆几个小时，状态价值一直在流失。同样的随机性，在我们的目标下代价被放大了，而且不再是"等人来纠正"就能收场。

再说现有方法为什么使不上劲。下午客厅桌上有一本书和一副老花镜，机器人对两件事都是一半一半：阅读结束了吗？老花镜这家人平时就放这张桌上，一会儿看电视还要戴，所以不管答案如何它都该留在原地，问了白问。书不一样，结束了就该上架，没结束就该留着。按熵来选，两件事一样值得问；按对家的状态的影响来选，只有书值得花一次打断。

> $$
> H(\text{眼镜}) = H(\text{书}) = 1\,\mathrm{bit},\qquad \operatorname{VOI}(\text{眼镜}) = 0,\quad \operatorname{VOI}(\text{书}) > 0
> $$

而且就算机器人决定盯着书看，看一千遍也看不出阅读是暂停还是结束，因为这是人的意图，不是书的状态。盲目观测和推理在这里效率很低，答案在住户那里，一句话的事。但问有代价：Line 3 的工作说明打断本身就是伤害。所以需要的不是"一个会问的机器人"，而是一个知道该问什么、为什么问的提问策略。

**所以针对我们最新的 formulation，我们想提出一种 approach：** 按决策价值提问（decision-value asking）。决策规则一句话：**一个问题值得问，当且仅当它的答案可能翻转"等还是收"，并且翻转所牵涉的状态小时数或找东西的代价，超过打断一次的代价。** 信息的价值不是"减少了多少不确定性"，而是"知道了之后会不会改变我该不该动手，以及改变之后家的状态能好多少小时"。两种准则并排看：

> SLaTe-PRO：减少的是"东西会去哪"（$$\ell$$）的不确定性。
>
> $$
> q^* = \operatorname*{arg\,max}_{q}\left\{H[P(\ell)] - \mathbb{E}_{\mathrm{answer}}\!\left[H[P(\ell\mid\mathrm{answer})]\right]\right\}
> $$
>
> 我们：问的是 $$z_t$$ 或 $$\theta$$，动作满足 $$a^* \in \{\mathrm{WAIT},\mathrm{MOVE}\}$$。
>
> $$
> \mathrm{ASK}\ q \iff \mathbb{E}_{\mathrm{answer}}\!\left[J(a^*(\mathrm{answer}))\right] - J(a^*) > c_{\mathrm{ask}}
> $$
>
> $$J$$ 是 Idea 01 的目标，即那一对 $$\left(\mathbb{E}[\Delta V_{\mathrm{goal}} - \Delta C],\,\mathbb{E}[\Delta V_{\mathrm{state}}]\right)$$；$$c_{\mathrm{ask}}$$ 是打断一次的代价。
>
> 这一对如何比较是 Idea 01 推迟的 policy rule，这里不引入标量。[PROPOSED]

三类问题的经济学不一样：

- **一次性投资型**（WHERE、在不在乎）：问一次，管几个月。早问早省，几乎总是划算，不该留给被动学习。
- **反复型**（WHEN）：每次活动都会重新出现，是打断的主要来源，必须严格配给。只在赌注大时问：书要摆到明天早上、这家人很在意、机器人马上有任务会路过这张桌子。
- **时机**：在人本来就在切换活动时问，不在人专注时问。（notes 层级）

在同一把尺子下，"去看一眼"也是一个候选动作，用来解决"东西现在在哪"这类物理事实；它不是主线，留一句即可。

**这个 approach 好在：**

- 它是 Idea 01 的直接延续：问题的价值是从状态价值和找东西的代价里算出来的，不是另起炉灶。
- 它包含最简单的版本作为特例：从不问，就退化成"给 GAP 加维护候选、用状态价值打分"，那正是第一步实验需要的 baseline。
- 它顺带回答了 Idea 01 的 circularity 风险：偏好和偏好强度由住户回答，不由机器人自己的模型评价。
- 它把 Tom 的 stapling 质疑变成一个可以输的实验：如果"先感知推理、再按现成方法决策"的拼接方案一样好，这一层就不需要。
- 诚实边界：SLaTe-PRO 已经会问 activity 和 object，所以我们的 delta 不是"会问"，而是问的对象（applicability 与 preference）和选问题的尺子（状态价值与打断代价，而非熵）；"按决策价值选信息"的原理是 VOI（Howard 1966），我们的贡献是在这个问题里决策价值由什么构成、以及它为什么让熵准则选错方向。

**预计已有的方法不如我们的，因为：**

| 方法 | 做法 | 预计表现 |
|---|---|---|
| 从不问 | GAP 加维护候选，纯被动 | 分不清暂停和结束，WHERE 学得慢，收早收晚都按小时计费 |
| 按熵问 | SLaTe-PRO 式 | 把打断花在不改变决定的问题上，而且盯的是"东西去哪"而非"读完没有" |
| 总是问 | 每个不确定都问 | 打断代价爆炸 |
| 定时器 | 最后一次碰过之后等 $$N$$ 分钟再收 | 活动时长差别大的家庭里要么太早要么太晚 |
| **我们：按决策价值问** | 只问会翻转动作、且赌注超过打断代价的问题；WHERE 与强度问一次，WHEN 严格配给 | 同样或更少的提问次数下，状态价值更高、找东西代价更低 |

以上全部是 hypothesis，需要实验。

## 2. Boundaries and notes
- 部分可观测放在"问题"里是 Idea 01 记分方式的隐含后果；问、看、等放在"方法"里。claim 只有一个。
- 用词：deck 正文用 "decision-value asking"；"information acquisition system" 留给愿景页（对 Tom 而言 "system" 意味着 engineering）。
- W11 Phase IV 的观测/反馈小测试只能作为 notes 旁证（EVIDENCE_READY，未 REVIEWED）。
- 待核对（可选）[missing evidence]：Patel 2026 GAP 的接受度学习能否覆盖"暂停还是结束"；source register 记其每 5 天重训。

## 3. Ruby's decisions (2026-12-20)
- D1. 本填空是 W13 汇报与 slides 的逻辑骨架；汇报与 slides 按此展开。
- D2. 暂不考虑观测/干预带来的学习代价，不考虑部署期持续学习；假设 observation 与 assistance 分开。
- D3. Approach 以 active asking 为主，active sensing 次要或省略。
- D4. 四步论证线（同熵不同值 → 随机性变贵 → 隐藏量在人脑子里 → 问有代价需配给）与含我们方法的对手列表获认可，并入填空 v2。
- D5 (v2.1). 公式克制加入：formulation 三处（Patel 的 $$V_{\mathrm{goal}}$$ 与目标；"两次完成之间 $$V_{\mathrm{goal}}$$ 为常数"一句；$$V_{\mathrm{state}}$$ 与 $$D_\theta$$ 的 $$\text{WHEN}\times\text{WHERE}$$ 分解，加结果对），approach 两处（熵准则 vs 决策价值准则并排；例子里 $$H$$ 相同 / $$\operatorname{VOI}$$ 不同一行）。记号与 Idea 01 deck 一致。**待 Ruby 拍板：** 决策价值准则的 VOI 写法隐含对结果对 $$J$$ 的比较；文中标注为推迟的 policy rule，不引入标量。
