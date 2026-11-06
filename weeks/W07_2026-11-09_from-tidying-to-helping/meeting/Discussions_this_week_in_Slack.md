Thanks again [@Ruby](https://prpl-space.slack.com/team/U0C07JPLVC4)! Let’s continue thinking and talking asynchronously on Slack this week. Here’s my thinking: we should imagine what the most compelling real user study would be. Then, we don’t need to actually do it, but we should think about what work we can do that would be most useful towards one day doing that study. I am pretty convinced that the most important thing for us to do now is make all of this “real.”

Yixuan Huang  [12:07 AM]
Thanks Jingru for the awesome presentation!

Yeah, I completely agree that making this “real” and even starting with one real-world example with real user feedback would make the project much more exciting.

Ruby  [12:22 AM]
Thank you both!! I really enjoyed the discussion, and it gave me so much to think about! I'll take some time to digest everything and share my thoughts here once I've organized them!

Yixuan Huang  [3:52 AM]
Hi Jingru, when you get a chance, could you share the slides you presented today, along with some of your recent writing for this project? We’d like to help ground the project in a more concrete idea so that we can establish a clearer focus

Ruby  [11:11 PM]
Yes! I really appreciate your help! Here's the slides I presented at the meeting. I've also got a simplified version of my problem formulation but it's not very mature yet so I guess the old one should still be the standard version. But I'll work out my thoughts and have some new writings as soon as possible.



# Tom Silver  [4:54 AM]

[@Ruby](https://prpl-space.slack.com/team/U0C07JPLVC4) Yixuan and I have been thinking more about where we should focus next. As part of that brainstorming, let me share a vision for this project overall:

---

Our goal is to build a real robot system that puts away objects *when* and *where* a human wants. The “when” and “where” are initially unknown, but rapidly learned by the robot through observations of and interactions with the human.

Such a robot in itself would be a valuable engineering contribution. And we will need to use what we understand about planning and mobile manipulation to make that engineered system.

On the science side, we will need to develop a theory that allows the robot to learn “when” and “where” objects belong from limited human observations and interactions.

---

So far, you’ve been focusing on the science side, and we now have a better understanding of the “when” and “where” thanks to your efforts. Now I think we should change our focus to the engineering side. We’re still in simulation, but perhaps we can start to move into more realistic simulation that is as close as possible to something we could actually run on our real robot when you get here? [@Yixuan Huang](https://prpl-space.slack.com/team/U08QGRP3F0W) can help nail this down too.

# Ruby  [7:21 PM]

I've been thinking more about our discussion with Greg and your suggestions, and I agree that moving toward a more concrete, robot-realistic system makes a lot of sense!

One idea I've been exploring is how we could define a more compelling user scenario and evaluate whether the robot is actually making everyday life easier.

Perhaps one promising direction is to measure  **the human effort reduced by the robot's interventions** , such as the number of times a person needs to retrieve, relocate, or search for objects, or the amount of movement required during everyday activities. Rather than evaluating solely against predefined preferred placements, we could look at the consequences of the robot's decisions for the human, while also accounting for unwanted interruptions.

I've been brainstorming a few scenarios from my own daily life:

* **At the entryway:** When someone comes home, some items should remain accessible for later (e.g., a coat they will wear again), while others should be put away (e.g., clothes into a laundry basket or shoes into storage). The appropriate timing and placement could vary across people and routines. This is also something I really would like a robot to do for me 
* **At the dining table or in the kitchen:** I often find myself going back and forth to retrieve things I need. It would be helpful if the robot could learn which objects should remain nearby, which can be put away, and perhaps even how to arrange objects to support upcoming activities (e.g., a cheese grinder placed near the cheese).

I think both illustrate that maybe we could evaluate household organization by how much human effort it saves, rather than only how closely the environment matches a predefined target state.

These are still very preliminary thoughts, but I feel that starting from a concrete user experience and working backward toward the robot's behavior and evaluation might help us find a clearer, more relatable demonstration.

On the engineering side, I'd also really appreciate Yixuan's input on which simulation environment and robot platform would give us the most realistic path toward deployment. My understanding is that our current KinDER setup doesn't directly model the human routines, so maybe it would be helpful to discuss what we could reuse and what would require additional work.

I'll continue developing these ideas into a short write-up over the next few days. I'd love to hear what you both think! :)


# Tom Silver  [7:48 PM]

This sounds fantastic to me! 

# Yixuan Huang  [12:21 AM]

That sounds great to me!

For the engineering side, let’s start with a simple task in shelf3d (https://prpl-group.com/kinder-site/environments/shelf3d/index.html) and put it in our prpllab3D environment for a more realistic background. Once we make initial progress, we can move to more difficult environments.

I would suggest the following steps:

* First, take a look at how TAMP works in KinDER: https://github.com/Princeton-Robot-Planning-and-Learning/kinder-baselines/tree/main/kinder-bilevel-planning
* Second, let’s remove the object-centric assumption in the KinDER baselines. Instead, when the robot encounters a new environment, it should start with only partial-view observations from its wrist and base cameras, then gradually gather information and build its own TAMP planning model for that environment.
  * A concrete starting point would be to build upon TipTop: https://tiptop-robot.github.io/. Since we’re currently working with a mobile robot, you can start by having the robot rotate its base by π to gather as much information about the environment as possible. Then, use TipTop’s perception tools to build a map. Based on the resulting map, evaluate how well the TAMP planners in KinDER and TipTop perform.
* Third, if we find that the TAMP solver itself is the limitation, we can use coding agents to replace the current TAMP solver in KinDER or TipTop. Reference: https://agenticgentamp.github.io/

Let me know if you have any further questions.
