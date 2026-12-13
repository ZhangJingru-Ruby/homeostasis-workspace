
# 2026.12.09

Hi Jingru, thanks for sharing your slides! As promised, I spent some more time reflecting and also spoke with Yixuan to get his advice.

As I mentioned in the last meeting, I’ve been hoping that we would turn this project into a primarily engineering / systems contribution, but I recognize that is going to be very difficult if we continue to work remotely for an indefinite period. So let’s shift into science mode.

To make that concrete, and for the sake of focusing, I think we should pick a line of papers and make a very concrete claim about what we are doing that is better than what they have done so far. The claim can be either (1) we’re addressing the same problem setting that they do, but we have a better method for it; or (2) we’re considering a variation of their problem setting and we show that their method no longer works well in this variation, and we propose a better method for it. Either way, I think we should stay as close as possible to one or a few existing papers. This will be a really helpful way to keep us focused and grounded.

There are three lines of papers that I would like you to read carefully as a next step.

Line 1 — Patel and Chernova, proactive assistance learned from observing routines. This is the closest line to what you’ve been doing, especially the third one.

• Patel and Chernova, “Proactive Robot Assistance via Spatio-Temporal Object Modeling,” CoRL 2022. https://arxiv.org/abs/2211.15501.
• Patel, Prakash and Chernova, “Predicting Routine Object Usage for Proactive Robot Assistance,” CoRL 2023. https://arxiv.org/abs/2309.06252.
• Patel and Chernova, “Robots That Take Initiative: A Framework for Building and Evaluating Proactive Robots,” 2026. https://arxiv.org/abs/2609.28910.

Line 2 — Greg Stein’s group, anticipation as expected cost of future tasks.

• Dhakal, Talukder and Stein, “Anticipatory Planning: Improving Long-Lived Planning by Estimating Expected Cost of Future Tasks”.
• Dhakal, Nguyen, Silver, Xiao and Stein, “Anticipatory Task and Motion Planning,” RA-L. https://arxiv.org/abs/2407.13694 (I’m a co-author on this one).
• Talukder, Arnob and Stein, “Anticipatory Planning for Performant Long-Lived Robot in Large-Scale Home-Like Environments,” ICRA 2025. https://arxiv.org/abs/2411.12837.
• Talukder, Phillips and Stein, “Courteous Anticipation: Improving Long-Lived Task Planning in Persistent Shared Environments,” 2026. https://arxiv.org/abs/2607.20289.

Line 3 — three groups that formalized when-to-act during 2026.

• Zhang et al., “Assistance Without Interruption: A Benchmark and LLM-based Framework for Non-Intrusive Human-Robot Assistance.” https://arxiv.org/abs/2605.01368.
• Liu et al., “Proactive Robot Assistance via Event-Driven Reasoning over State Changes.” https://arxiv.org/abs/2610.08344.
• Lee et al., “An Agentic Framework for Proactive Robots with Procedural Assistance Memory,” CoRL 2026. https://arxiv.org/abs/2610.21211.

We have already talked to Greg (and we can again). I also know Maithili Patel and we can talk to her if it’s helpful. Also I was not aware until doing this search of her most recent work, which looks to overlap quite a bit with some of the things we’ve been thinking about. Her September paper in particular builds a closed-loop evaluation where the simulated human reacts to the robot, and measures the effect on user effort. Read it closely and carefully, since it covers a lot of ground we had been treating as open.

After reading the papers, let’s identify possible claims of type (1) or (2) based on what you have explored over the past few months. Some preliminary ideas that need to be expanded upon and scrutinized after reading those papers more closely:

a. Not all wrong placements cost the same (type 2, against Line 1). The Patel line treats a misplacement as one error. But putting the spice on the far counter and putting it in a closed cupboard are both “wrong” and are not remotely equally bad to recover from. If we make recovery cost an explicit, variable property of a placement, policies that look equivalent under a uniform cost should separate.

b. Optimize the user’s search, not the robot’s accuracy (type 1, against Line 1). Your resident model already searches in a specific way: the preferred place when starting something new, the place they last left it when resuming. If the robot’s objective is to minimize that expected search cost, then the “correct” placement stops being a fixed label and becomes whatever makes the next retrieval cheap. This would make principled sense of the behavior your LLM baseline discovered on its own, where it restored remembered placements instead of preferred ones, and which Greg thought might actually be right.

c. The other agent is a person, not another robot (type 2, against Line 2). The courteous anticipation paper coordinates several robots by giving each a learned estimator of its own future cost. A human is the case where you cannot train that estimator and have to infer it from passive observation instead. This is the most natural bridge between the two lines, and probably the most interesting one for a possible collaboration with Greg.

Two smaller ones also worth keeping on the list: prioritizing which object to put away by when it will next be needed, which is the book-versus-mug case from your presentation to Greg; and the question of whether the strict no-interruption constraint in Line 3 is really the right model, given the hotel case we discussed in September where the user wants everything reset regardless.

Don’t try to pursue all of these, and think about other options too as you read the papers. I’m giving those examples primarily to show the kind of thing we are looking for at this point — a concrete delta on one of these lines of work, where we can show the limitations of an existing method and then show our improvements over it.

Let me know what you think! And thanks as always for your perserverance and great work throughout this project 🙂 It’s been super fun and intellectually stimulating!

# 2026.12.10



These are fantastic and deep questions! And a good opportunity for me to be more precise when I say “science.” I would like to eventually write a blog post about this. In the meantime, here is the way that I see things.

At a very high level, there are three kinds of projects in robotics / AI: (1) science, (2) engineering, and (3) “engineering science”. Some projects do multiple at the same time. The direction that I am encouraging you to pursue right now is actually “engineering science” rather than “science”. To elaborate:

Science projects formulate and test hypotheses about the natural world. For example, suppose you want to understand when and where humans rearrange items in their homes. That’s the research question. Based on observing humans doing rearrangement, staring at data, and using what we already understand about humans from other studies and our own intuition, you might formulate a hypothesis like “humans prioritize rearranging items in proportion to their own predicted next-use time”. Then you could design and test that hypothesis with real humans.

Engineering projects (or “systems” projects) deliver some real software or physical artifact that is meant to solve a real problem and be useful in itself. For example, a robot that proactively rearranges items in real homes would provide real value to people. That’s all that there is to it — no need, necessarily, to even have a research question or hypothesis if you are able to make a thing that people want to use.

Engineering science projects formulate and test hypotheses about the artificial world. Imagine the space of all possible problems in the whole universe that some engineer may eventually want to solve. Imagine also the space of possible approaches towards addressing different subsets of the universal problem space. The ultimate goal of engineering science is to understand the relationship between these two things — problems and approaches. An individual engineering science project typically makes progress towards this larger goal by considering a certain class of problems and exploring possible approaches for that class. Sometimes we choose an established problem class and try to add a new interesting approach to the list; other times we consider a novel problem class and take a first step towards mapping out approaches. In engineering science, it is still useful to have a hypothesis about the essential aspects of an approach that make it well- or ill-suited for a problem class.

I didn’t answer all your questions completely, and I have to go now, but hopefully this helps a little!

# 2026.12.11



Many of you are brainstorming new projects right now. I have some guidance! TLDR; start in the real world.

A few ways to do that:

1. Talk to real people about the tasks they would want a robot to do. For example, there are plenty of older adults in the Princeton community. There are also people whose job is to provide medical / caregiving support — @Minseo Kwon has talked to some. If you want to be connected to some, let me know..
2. Prototype a hard task that we want a robot to do. Pick a real robot and try it. For example, @Robin is interested in robot-assisted dressing. The first thing he might do is take one of our robots and try to get it to put a t-shirt on another robot, perhaps by asking a coding agent to do all the reasoning. See what goes wrong. Other examples: a robot that can accept any food delivery and put it onto a plate; a robot that can fetch and stow any item in a house; a robot that can reposition a human body in a bed into any configuration..
3. Create a real-world dataset. For example, @Ruby has been working on proactively putting away items in a home, but we lack an understanding of when/where/how real humans prefer to put things away in their own homes. Collecting a real dense dataset of items moving around in homes over the course of several days would be extremely valuable..

Most projects will not be only in the real world — they will also involve simulation and theory. But now more than ever, it’s important to stay grounded in the real world. This will avoid wasted effort on “fake problems” and avoid projects that are obvious and easy for anyone with a computer and a Claude subscription to do. On a more positive note, now is a really exciting time to do real-world robotics work because things are beginning to be possible that were never possible before.

The other thing that I have been harping on recently is to make sure that a project has strong scientific and/or strong engineering contributions, ideally both. By the end of a great project, we will have a surprising finding, a clear hypothesis, experiments that directly support or refute that hypothesis, and an engineered system that builds on the scientific insights. DATAFARM was a good example of this pattern (with lots of credit to @Yixuan Huang on the framing):

• The surprising finding was that fine-tuning a VLA on planner-generated data does a lot worse than fine-tuning on the same amount of teleop data..
• The hypothesis was that the performance gap is due to a misalignment between the planner data distribution and the pretraining distribution..
• The experiments showed that these distributions were indeed misaligned and that aligning them leads to better fine-tuning performance..
• The engineered system was a real robot that generates cheap on-distribution for fine-tuning..

Checking all of these boxes is nontrivial and takes time. I don’t expect projects to have all the answers right away. But start in the real world and drive towards a formulation that has all of the above. This is how we will do work that has lasting impact!
