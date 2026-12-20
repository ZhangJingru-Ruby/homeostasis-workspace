# Idea 02 as the approach layer of Idea 01 · logic skeleton | W13 | 2026-12-20
Status: **APPROVED by Ruby (2026-12-20) as the logic skeleton of the W13 report and slides.** Scientific content remains PROPOSED / hypothesis; nothing below is experimentally verified.
Origin: Work session 2026-12-20 (fill-in-the-blank requested by Ruby). Fill-in text is kept verbatim; Ruby's follow-up decisions are appended in §3.
Inputs: W12 meeting transcript (Tom L135–138, Yixuan L144/L153), Tom's Slack 12-09/10/11, Idea 01 freeze (`2026-12-19_research_idea01-freeze.md`), Idea 01 slide spec v1, W12 source registers, W11 README.

## 0. Why Idea 02 is an approach, not a second claim
Idea 01 改的是 Patel 的"记分方式"：原来只给完成的任务记分，我们多记一项"家里的状态好不好"。如果 Idea 02 被说成"把状态扩展成状态加观测"，那就是第二次改 formulation，是第二个 Type 2 claim，不是 approach。

解法：**Idea 01 的新记分项里本来就藏着一个看不见的量。** 我们给"家里状态"记分时，要问的是"这本书现在算不算放错了"。答案取决于阅读是停了还是结束了。这个"停了还是结束了"在 Idea 01 的 formulation 里已经写进去了，就是那个 applicability。Patel 的 formulation 里也早就有一个看不见的人的状态，机器人只能看到场景和历史。所以**部分可观测不是 Idea 02 新加的，它是 Idea 01 的记分方式自己带进来的后果**。Idea 02 不改 formulation，它回答的是：既然新的记分方式依赖一个看不见的量，机器人该怎么决定。看、问、等，都是机器人的动作，Patel 的框架里机器人动作本来就可以有代价，不需要新概念。

## 1. Fill-in (verbatim, 2026-12-20)

**我们的 Idea 01 是：** 让机器人维护家的状态，而不只是帮完下一个任务。"Maintain the home, not just the next task."

**Idea 01 的存在是因为现有的工作只考虑到了：** 三种东西。Patel 一线的 proactive assistance，给人即将要做的任务提前把东西准备好，并且只给"完成了的任务"记分 [verified, Patel 2026 Eq. 2]。Stein 一线的 anticipation，让机器人在没有任务时也行动，但行动的理由是"降低未来任务的预期代价" [verified, Dhakal 2023 Eq. 3–4]。整理类工作的 preference learning，学这家人东西该放哪，但它是一次性的"收拾干净"，没有时间维度。

**而没有考虑到：** 家里的状态本身在两个任务之间也有价值，而且这个价值随时间累积、因家庭而异、因当下的活动而变。一本书在桌上摆七个小时和摆一个小时，不是同一件事；同一本书在正在阅读时摆在桌上根本不算错。

**这一点很重要是因为：** 书的例子。阅读结束了，近期不会再看，这家人自己也不打算收，机器人晚些时候要来摆餐桌。Patel 式的机器人会一直等，因为没有任何任务需要这本书。Stein 式的机器人可能把书挪到旁边的餐边柜，因为那样摆餐桌更省事。只有在乎状态的机器人会把书送回书架，因为这家人就想让它在书架上。三种机器人都"没做错"，但只有第三种做了住户真正想要的事。再加三个对照：取消摆餐桌的任务，维护仍然有意义；换一户人家，书该去的地方变了；阅读只是暂停，那就该等。

**因此我们希望设计一个：** 同时考虑"任务收益"和"家的状态"两种价值的决策方式，两种价值分开报告，不合成一个分数。

**因此我们这个 idea 是一个 type 2 的 claim，参照工作 Robots That Take Initiative 提出的 formulation 是：** 人按自己的目标行动，机器人观察场景和历史，选动作去改变环境；评价方式是和"没有机器人"的平行世界比，看机器人多帮人完成了多少有价值的目标，减去机器人给人添了多少额外动作 [verified, §II-A, §III-A3]。

**在我们这个新的 gap 面前，他的 formulation 没有考虑到：** 价值只在目标完成的那一刻结算，两次结算之间环境是什么样子不计分。所以一个东西放错了位置摆多久、在哪一户人家算放错、在什么活动期间不算放错，这三件事在他的记分里都不存在。

**因此我们对他的 formulation 进行扩展，做出了这样的关键调整：** 在原有的任务价值旁边加一项状态价值，按时间累积：每个时刻，看有多少物品处在"这家人不接受的位置"，而且只在"当前活动允许它归位"的时候才算。也就是 WHERE（这家人接受的摆放）乘以 WHEN（现在是否该归位）。两项价值并列报告。[PROPOSED，已冻结为汇报框架，未验证]

**因此，总结，我们的 claim 是：** 只盯着任务的 proactive assistance，哪怕任务预测完全准确，也会漏掉有价值的维护行为；显式地对家的状态推理，能在任务收益和状态维护出现分歧的场景里做出更好的取舍。[hypothesis]

---

**接下来是 approach 方面。目前已有的 approach 有：** Patel 的 GAP，从被动的历史日志里学 routine，预测下一个目标，生成候选动作，用学到的"接受度"和提前量打分，然后直接动手 [verified]。SLaTe-PRO，在预测之外允许向人提问，问什么由"哪个问题最能减少预测的不确定性"决定 [verified, 2309.06252 §5.2]。Stein 一线的 anticipatory planning，用预期的未来任务代价指导现在的动作 [verified]。

**但是他们都没有考虑到：** 新的记分方式让机器人的得失取决于一个从场景里看不出来的区分。书在桌上没人碰，"阅读暂停了"和"阅读结束了"在历史里长得一模一样，但一个该等，一个该收。Patel 的方法假设环境完全可见，人的意图靠 routine 预测，犯了错人会立刻纠正、记一次错 [verified, Fig. 1；§IV-A1]。SLaTe-PRO 的提问在减少"东西会去哪"的不确定性，可这本书永远去同一格书架，这个不确定性本来就是零，它不会问；而真正要紧的"读完了没有"，它不在意。所有这些方法都没有一个环节是"我现在该不该去确认一下"。

**因此很难解决我们 claim 提出的难题，例子：** 下午客厅桌上有一本书和一副老花镜。机器人对两件事都是一半一半：阅读结束了吗？老花镜这家人平时就放这张桌上，一会儿看电视还要戴，所以不管答案如何，它都该留在原地，问了白问。书不一样，结束了就该上架，没结束就该留着。按不确定性来选，两件事一样值得问；按对家的状态的影响来选，只有书值得花一次打断。再往前一步：机器人如果现在就把书收了，它就永远不知道这家人自己通常什么时候收书，明天还得猜。所以"收"同时也是"放弃学习"，"等"同时也是"在观察"。

**所以针对我们最新的 formulation，我们想提出一种 approach：** 把"等一等"、"去看一眼"、"问一句"、"动手收"放进同一个决策里。每个选项都用同一把尺子衡量：它预计能让任务收益和家的状态改善多少，减去它给人添的麻烦。信息的价值不是"减少了多少不确定性"，而是"知道了之后会不会改变我该不该动手，以及改变之后家的状态能好多少小时"。

**这个 approach 好在：** 它是 Idea 01 的直接延续，信息的价值是从状态价值里算出来的，不是另起炉灶。它包含最简单的版本作为特例：如果从不看、从不问，它就退化成"给 GAP 加上维护候选再用状态价值打分"，那正是第一步实验需要的 baseline。它把 Tom 的 stapling 质疑变成一个可以输的实验：如果"先感知后决策"的拼接方案一样好，这一层就不需要。

**预计已有的方法不如我们的，因为：** GAP 只会在有任务时动手，在无任务时间段无法产生维护动作，加上维护候选后它仍然分不清暂停和结束，只能靠一个固定的等待时间。SLaTe-PRO 式的提问盯错了变量，会把有限的打断次数花在不改变决定的问题上。定时器在活动时长差别大的家庭里会要么太早收、要么太晚收。[hypothesis，全部需要实验]

## 2. Supplements given with the fill-in (2026-12-20)
1. 部分可观测放在"问题"里还是"方法"里：上面的填法是放在问题里的隐含后果（记分依赖一个看不见的量），而把看、问、等放在方法里，claim 只有一个。
2. 待核对 [missing evidence]：Patel 2026 的 GAP 在部署期是否持续学习（source register: retrained every 5 days）、其接受度学习能否覆盖"暂停还是结束"。
3. W11 Phase IV 的观测/反馈小测试只能作为 notes 旁证，不能上幻灯片（EVIDENCE_READY，未 REVIEWED）。

## 3. Ruby's decisions (2026-12-20)
- D1. 上述填空是 W13 汇报与 slides 的逻辑骨架；汇报与 slides 按此展开。
- D2. **暂不考虑**观测/干预带来的学习代价（"收 = 放弃学习"一句降为 notes 或删去），**不考虑**部署期持续学习；假设 observation 与 assistance 分开。§2 第 2 条的核对可做可不做。
- D3. Approach 以 **active asking** 为主，active sensing 放次要位置或省略。论证线：相同熵的不确定性对下一步决策的重要性可能完全不同；人类活动本身随机；Idea 01 的扩展之后更需要主动询问（待论证）；因此盲目观测与推理效率低，需要一个以 asking 为主的 active information acquisition system。
