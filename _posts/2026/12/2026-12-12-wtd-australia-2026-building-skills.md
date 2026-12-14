---
title: "Building SKILLs to help automate internal authoring workflows — Write the Docs Australia 2026 recording"
permalink: /blog/wtd-australia-2026-building-skills
date: 2026-12-12
categories:
- ai
- technical-writing
- video
- writing
- podcasts
keywords: agent skills, Write the Docs Australia, authoring workflows, documentation automation, subskills, subagents, self-improving workflows, AI, technical writing
rebrandly: https://idbwrtng.com/wtd-australia-2026-building-skills
description: "This post provides the recording, slides, presentation description, and transcript from my Write the Docs Australia 2026 talk: Building SKILLs to help automate internal authoring workflows. The talk covers skill design best practices, including skill and subskill structure, self-improving workflows, and workflows involving multiple subagents."
podcast_link: https://dts.podtrac.com/redirect.mp3/s3.us-west-1.wasabisys.com/idbwmedia.com/podcasts/building_skills_wtd_australia_2026.mp3
podcast_file_size: 28.8
podcast_duration: "00:32:35"
podcast_length: 27973868
image: wtdauyoutubethumb.jpg
linkedin: https://lnkd.in/p/gbZx-jxb
---

The recording of my presentation at [Write the Docs Australia 2026](https://www.writethedocs.org/conf/australia/2026/) is now live on YouTube. The talk, which I gave remotely on December 3, 2026, covers how to design agent skills that automate recurring internal authoring workflows. I also contextualized this shift within a larger strategy - automating (as much as possible) the regular documentation work so you can focus on more strategic, high value tasks like making documentation agent-readable, influencing agent behavior/workflows, and listening for product frictions. Below you'll find the recording, slides, presentation description, and a cleaned-up transcript.

* TOC
{:toc}

## Recording

<iframe width="560" height="315" src="https://www.youtube.com/embed/AAzgiZS6M08" title="Building SKILLs to help automate internal authoring workflows" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

## Audio only

If you just want the audio, here it is:

{% include audio.html %}

## Slides

View the slides on Google Slides: [Write the Docs Australia 2026: Building Skills to Automate Authoring Workflows](https://docs.google.com/presentation/d/1QAhh1rSoNQChuuta6zS47iOxhX1TbnzpUdJBUFk2Dhw/edit?usp=drivesdk)

{% include ads.html %}

## Presentation description

Here's the presentation title and description from the [Write the Docs Australia 2026 speakers page](https://www.writethedocs.org/conf/australia/2026/speakers/#speaker-tom-johnson-building-skills-to-help-automate-internal-authoring-workflows-tom-johnson):

> **Building SKILLs to help automate internal authoring workflows**
>
> Skills are the new programming language for AI tools. If you do similar tasks repeatedly, like write release notes, publish specifications docs, publish weekly reports, apply style edits, and so on, you can build a skill for the agent to perform this task in a more automated way. The better your skill-making chops, the more powerful your automation can be.
>
> But how do you build skills that reflect messy processes and complex workflows without spending more time developing the skill than the docs themselves? In this presentation, I'll cover best practices for skill design, including skill and subskill structure, self-improving workflows, workflows involving multiple subagents.

## Transcript

Here's a transcript of the presentation and Q&A, cleaned up from the YouTube captions.

### Introduction and the three-phase career shift
{:.no_toc}

**Jared:** Kicking us off for day one is Tom Johnson. Tom lives in Seattle and is a father of four daughters. He describes himself as an all-or-nothing personality. That means he's either 100% into something or not at all. With that in mind, he's 100% into riding push bikes, playing basketball, and running an AI-focused book club. While he's never visited Australia before, he's thrilled to be here with us today virtually. In his talk, "Building SKILLs to help automate internal authoring workflows," Tom will explore skills, lightweight programs for LLMs that represent one of the most powerful ways technical communication tasks are being automated today. He'll focus on how sidecar skills running at regular intervals can streamline workflows and transform documentation tasks. Please welcome Tom Johnson to the stage. Take it away, Tom.

**Tom:** Thank you, Jared, and thanks for inviting me to be one of your first speakers. As Jared said, I'm going to be talking about internal skills to really automate authoring workflows. But I wanted to contextualize this in a broader picture and give more of a sense of a purpose and a big idea here.

This larger purpose behind automating a lot of this work is to facilitate what I'm calling a three-phase career shift. Let me paint the picture of that shift because it's what I'm really excited about.

Phase one involves automating existing documentation work primarily through skills. In this first phase, we try to compress all this routine maintenance work from five days into one. Take all your existing doc tasks and create skills to automate as much as possible so that you free up bandwidth.

That allows us to move into phase two, which is making this pivot from writing docs for humans to designing docs for agents. Designing them to be agent-consumable, readable, accessible, and making agents succeed with them. That's a huge pivot.

And then phase three is designing products that agents actually choose. It's winning share of model, doing it in a way that agents literally feel that your product is the right choice when they're building some app.

So how do we move through all these phases? It's through skills. Skills are like an engine that's going to allow us to do all of this. I like to think of skills as an analogy to programming. If you think about a programming language like Java, alone it doesn't really do anything. It needs a developer to write some kind of program, an application that focuses that language into some kind of task or output, some kind of working app. In the same way, we have LLMs, which can do a lot of things. Now we want to write a program to focus the LLM to actually create some kind of output. One way we can do that is by creating skills. Skills are kind of like programs for LLMs to do things.

Just to give a little bit of background on the makeup of a skill, these follow the Agent Skills spec at [agentskills.io](https://agentskills.io). You typically have a folder where you put all your skill assets, and the heart of it is a `SKILL.md` file. That `SKILL.md` file has frontmatter describing what the skill does, when it should be used, and when it shouldn't be used. And that core skill file is short, around 800 words or so. Below that are subdirectories for additional info, such as a `references/` subdirectory and a `scripts/` subdirectory.

The brilliance of skills is that they operate on progressive disclosure. When an agent is reading a skill, it first just reads the frontmatter to see whether the rest of it applies. It doesn't pull in all the tokens of the skill at once, and that allows the agents to scale. Otherwise, they would be overloaded with tokens from the start. So the agent reads the body, and it's not going to consume the references or scripts until it needs to.

I want to draw a distinction here quickly to say that there are two types of skills, at least. There are internal authoring skills, and this is what I'm talking about: skills that you build to help with documentation, writing, and publishing tasks. There is another category of skills that are external product skills that you would create for your developers or your users, and they trigger in the background as the developer is doing some task that's relevant to the skill. I'm not talking about those. That's an entirely different discussion. We're focusing on the internal authoring skills.

### Compressing authoring work with internal skills
{:.no_toc}

Now let's get into this first phase. How do you take five days of work and compress it into a single day of work? Basically you look for repeatable tasks that you do. In my workflow, the most repeatable task is generating out the documentation, specifically regenerating the reference docs and writing release notes. For multiple products, this happens every two weeks.

Before skills, this was really messy. It involved chasing down various subject matter experts (SMEs) for the information, trying to verify that the info they gave me was in the release, trying to clarify what they provided, translating this into readable information, verifying it, updating tree diagrams, cleaning up messy written policy docs or other things, and then at the last minute dealing with cherry-picks and additions or subtractions from the release. All this created an immense amount of toil that would consume several days for me, and it would repeat every two weeks for multiple products.

At the beginning of 2026, I said, "Okay, I'm going to identify everything that's recurring in some way or another. I'm going to create skills for those, and because they're recurring tasks, creating skills that reduce that time will compound, because it's not a one-off task."

For the release notes skill (this is my favorite skill of all), essentially you don't need to talk to developers hardly at all anymore. The way that I do this is I regenerate the reference documentation and look to see what has changed between the current release and the past release, so you can identify all the diffs in the release. Based on the diffs in the regenerated documentation, we extrapolate all the changes in the API. It's very rare that people change the API in a way that doesn't manifest in some kind of change in the reference documentation for that API.

Once I've generated the diffs, describing those changes becomes the foundation to layer in other stuff, and it created a multi-step process. For example, I want to always check to see if any changes are breaking changes. Maybe they changed an enum value that's required or the name of something, and now it's going to break existing implementations. We want to always check for that. We have half a dozen of these "always remember to do" steps, and we can package that into the release notes process so that every two weeks when we do the release, we make sure we do all of these necessary items: check the whole corpus of documentation to see if these changes require updates, update this diagram, and other kinds of things.

Other skills that don't involve an API, where you can't just get all the info by looking at a diff, have more creative processes. I start with a Google Doc and let SMEs write in free form what updates they have (in this case, it's about data quality and data improvements), combine those with dashboards pulling live metrics, populate them into a template, and package that up into release notes. All of this happens with a single button click, and I've now offloaded that secondary release notes process to that team. They just handle it themselves.

Another example: one team wants to publish policy information, but they have terribly messy highlighted Google Docs with seven different types of highlights, and we also want to make all of that information synchronized with the source code comments about those same elements. Here I created a skill that reads the doc, understands the highlights, synchronizes the source code comments, and publishes out the output. Again, it takes what's otherwise a lot of work and makes it into a process that you hardly even notice.

For other tasks, I mentioned an API diagram. I have these tree diagrams that have hundreds of elements showing all the parts of a Java API and other types of APIs. There's a script that I had AI build to actually create these tree diagrams, with each element linked to its reference documentation. They were so massive that they required a lot of manual updates. Now I created a skill that runs the script, repairs things, enhances them, fixes issues, and looks at the logs. There's a controversy about whether you should separate deterministic actions from probabilistic actions and only use AI for probabilistic ones. Well, I think you should use them to run your deterministic scripts as well. They'll do a better job and help you overcome any issues that occur with those scripts.

I'm not just going to keep going through skills. I'm just giving you a taste of what it means to automate your work through skills. This next one is the most interesting skill. It's called shifting left. Essentially I made myself a watcher for all the API directories that I support so that anytime an engineer makes a change, I'm copied on their changelist. This skill is a cron sidecar skill, so it's regularly monitoring my inbox for when I receive a message about some new changelist. It goes and reviews the changelist for clarity and language (it's not really looking at the correctness of the programming or the code, just the language), and it pings me when it's got some comments for me to review. I open it up and review the draft comments. If I disagree, I'll discard them, but I usually agree and just hit accept. In this way, I'm moving left on the timeline so that by the time I regenerate the reference documentation, I'm not confronted with last-minute errors, broken links, bad language, or muddled phrasing. It's already fixed, and I don't have to compete with the release window to get changes in.

These are just a few examples of skills that I've implemented. I have 35 skills or more doing different things, all trying to tackle that larger problem of how to automate all this routine, recurring work with documentation so that I can focus on other things.

### Orchestrating skills into a larger workflow
{:.no_toc}

The skills that I've mentioned are standalone skills. It gets more interesting if you try to link skills together into a larger machine-like workflow. This is my favorite workflow. It's not perfect, but it's one that I'm excited about.

In this workflow, there are three skills. The first analyzes log friction in an agentic platform that builds out apps for users. The second skill takes the output from the first skill, which are bugs, and routes them to the right team. And then the third skill fixes the documentation bugs. Theoretically, it works in a loop, so it's something that can easily repeat.

Let me dive into each of these. This first cog is my favorite one. We have a platform where people can go in and build maps, and we can see agent histories and action histories. I've got a skill that specifically looks at these logs to identify where the agents are hitting friction. Where did they run into walls? What were the walls related to? The documentation, the harness, something else, quirkiness of the model? Who knows? It looks through all of these frictions and then files bugs about them with recommendations on what to possibly fix. It runs every night, looks at a sampling of the many log histories, and creates bugs for them.

Second step: what do we do with all these bugs? They get passed to a bug triage skill that sorts the bugs to the right teams. In my team we have three different pods, so this bug triage skill pushes each bug to the right pod. Now, this is kind of a controversial one because if you just keep filing bugs and sending them to a pod, they don't get a lot of attention. They don't come from a screaming PM or a real human, so they can be somewhat ignored, easy to ignore. It's not perfect here, and you can also maybe take the approach that you'll just fix it yourself with your own doc-fixing bug skill.

The third cog in this workflow is that once you've got these bugs in front of the right person who has some awareness of the domain, they run a skill that specializes in fixing those bugs, like `fix-doc-issues`. You want to design this skill with all the logic of your expertise as a technical writer. Here are a few of these gates in my skill that fixes doc bugs:

- First, should we even fix this bug? Is this the right fix? Maybe it's not the right direction, or maybe we shouldn't even do it.
- Another gate: where's the source of truth that we're going to use to align the answer? Is there an API source that we can look at to verify this, or other sources of truth?
- Another gate: let's say the skill applies an update. Don't just add a callout on a page in some random place. You have to fit it to the flow of the whole. If you're patching a wall, you don't just patch that little spot. You have to make it blend in with the wall in a smooth, harmonious flow.
- Another gate is running what's called an adversarial workflow, where you have a questioning subagent with fresh context come in and try to second-guess every decision and verify things.

This is one of the funnest things to do: trying to figure out what all the stages should be in fixing a bug. I have other steps here too. One is to try to test it with a before-and-after measurement. Of course, there's some kind of language check, and an investigation of who the right SMEs are by looking at the file history. All this information is codified in the process defined in the skill so that I don't have to do it every time.

### Principles for scaling skills
{:.no_toc}

Now I want to talk about one more thing related to skills, and this is principles for scaling your skills. Just a few different principles.

First, modularize any subskills if you're going to use them across skills. Initially, I had three separate release notes skills that were all kind of massive. I realized that in each of these release notes skills, I'm analyzing file diffs, I'm verifying doc fixes, I'm doing this and that. So I broke up those three big release notes skills into a lot of little skills and then reused them. That means a `create-release-notes` skill might just really be a list of pointers to other skills: first you're going to rebuild the docs by running that skill, then you're going to generate the API diagram by running this other skill, and so on. This will lead to many skills, but because you've modularized them, each time you improve one of those little modular components, it benefits every parent skill that uses it.

Another pattern that is pretty cool, and one that's easy to forget, is that any of these agents has at its disposal any number of subagents that it can spin up and clone, kind of like Mr. Smith from *The Matrix*. It clones a bunch of subagents, and you can have fresh context with each of these subagents and task them. This is really helpful for the adversarial review or verification of the information. You don't want the existing agent to use any kind of bias as it's checking its work. You might also want to create subagents when you've got a lot of context. For example, with the earlier skill where I was looking through chat logs or agent friction logs, I have subagents do that because it consumes a ton of tokens to go through those logs, and of course you only have limited tokens before your agent starts to lose some of its capability.

Another design pattern is to teach the skill the larger purpose. Don't just give it a brittle, very specific checklist. These agents are incredibly smart, and they'll try to work around problems and achieve the end goal that you're really trying to accomplish. You may not anticipate all the issues in your current process. Maybe things have changed since you designed it. So if you tell it the end goal and give it a sense of what you're really trying to accomplish, you're more likely to have success with it.

This is the last design pattern that I'll mention. Every skill, more or less, should have a self-improvement loop so that at the end you say, "Okay, look back at all of the frictions that you encountered as you did this task or workflow, and see if there's any room to improve. What would you do differently next time?" And generate a changelist with those updates. I pretty much have a workspace that I call `skill-improvements`, and every time I run a skill and there are improvements, I put them in this changelist, which aggregates miscellaneous file updates across all my many skills. Then after one or two weeks, I submit it to keep updating things in this massive changelist of many different file updates. This gets into the whole recursive self-improvement loop where the skill is updating itself, and that helps accelerate it. If you have a skill that's shared by many people, say you have a team of 10 people and a skill that fixes documentation bugs, every time somebody runs it, they're running the same self-improvement loop and accelerating that skill. That's where it can be really powerful if you have a set of shared skills across your team with this self-improvement loop.

Oh, I lied. I do have one more slide on this. This comes back to the question of whether you have a single body of canonical skills that everybody uses and sticks to, or whether you let everybody go cowboy and fork, clone, and customize the skill to whatever they need. I feel like many tech writers are very wary of using somebody else's skill. We don't know how it was designed or what it's doing, and it's so easy to make our own. Why bother using somebody else's process? Skills that other people make can often be a great starting point. For example, with the sidecar skill I mentioned earlier, I thought, "Oh, that's cool, I didn't really know you could do that sort of functionality, but I don't want to use it for that original skill's purpose. I want to do something different with it." So as I'm making the skill, I said, "Hey, use this other skill as a base to understand how to work with this, but do this other thing with it."

Yeah, it's kind of a wild west. Now, I always invoke my skills explicitly. I often just paste the link into the agent and say "run this skill," or call it by a very specific name. If you're in an environment where you're hoping that these skills just silently fire and invisibly help writers in some kind of ambient intelligent environment, then all this forking, cloning, and customization might be problematic.

### Recap: Three phases powered by skills
{:.no_toc}

All right, last slide. This is a recap. These three phases that I introduced in the beginning: the way we're going to move through each phase is through skills.

First, automate your existing doc work. This happened to me this year, and it kind of blew my mind. I'm currently working in an automotive division within my team, and I'm also doing another major role in another part of my team. I'm still doing the automotive work, but I've compressed that into a much shorter amount of required bandwidth so that I can focus on this other work, which is now mostly about how we design our docs for agents. That topic is an entirely other discussion. There are many elements and facets to learn about how we write for these alien intelligences, and I think it will occupy a huge value-add for tech writers and help us become part of the important discussions right now.

And then the third phase, moving beyond all this: figuring out how we turn these frictions that agents are running into into product enhancements. This is a phase that I'm only beginning to uncover. I have a product intelligence skill that looks at the logs and asks, "Hey, did the agent run into trouble because it couldn't do what the user actually wanted? And if so, what does the user want?" So now I've got a whole list of potential issues that I could give to a PM about how to enhance our products. Of course, I've designed the skill to only look at recurring patterns, not one-offs. But if we can take that information about where the gaps in our products are and use that to help the product teams, that could be a powerful pivot in the way that we work.

That's pretty much all I had to share, and now I'm happy to take questions. Thank you so much for listening. My site, [idratherbewriting.com](https://idratherbewriting.com), has a wealth of information. I'm currently focusing mostly on phase two, designing docs for agents, so you'll see a lot more posts related to that theme.

### Q&A
{:.no_toc}

**How do you approach checking and monitoring the docs written by LLMs? Do you actively review them, or do you wait until a user leaves feedback?**

I've tried to build verification into my skills that are doing any kind of doc issue. Theoretically, they've already been verified as much as possible, and then we make sure that we identify the right subject matter expert to give that final sign-off. I'll look at the file history to see who worked on this info before and what their role is. In many ways, putting the burden more on SMEs to give the final sign-off is something we've always done, while trying to verify as much as possible ahead of time.

**Chris asks: How do you keep skills accurate and working as expected as they become outdated? Do you run evals, or does asking agents to improve them lead to hallucinations over time?**

I think every time that you use the skill, it's like running an eval. If the skill leads to the output that you wanted, great. You can do evals, and I've done evals for a lot of my skills, but for internal skills, it honestly doesn't really add much. The skill could pass its eval and still fail the actual task you're trying to do. And how do you keep them accurate? Well, if you don't use them enough that you're constantly seeing their output, then maybe they're not worth having as a skill. Maybe they were an experiment needed for a time and no longer necessary.

**Someone asks: I get AI to create and update skills for me, but they're getting long. What's important to define, and what can we cut in skills to keep them at a reasonable length?**

You definitely want to keep the `SKILL.md` body fairly short. I said around 800 words. Put the extra information in a `references/` subdirectory, or like I said in the presentation, break them up into more modular skills. See if you're reusing different steps across skills, and that way your skill becomes full of pointers to other skills.

**Sometimes getting the payload right when handing off information between skills or agents can be tricky. Have you found any strategies for data exchange during agent handoffs?**

There are a lot of strategies that people have around this, but I'm not so sure that they've impacted me as much. If your agents really max out with a certain number of tokens, then you do have to figure out a handoff to a fresh agent. Maybe you have agents that have different roles, and you hand one task off to a QA agent and then that hands it off to a publishing agent and so on.

The reason I haven't really run into this issue is that so many of the models these agents are running on can take so many thousands of tokens that for most tasks it's not really an issue. It's mostly an issue if you're mining logs and looking at content sources with a lot of content. And if that's the case, yeah, you want to define some kind of handoff points. Essentially your primary agent becomes an orchestrator agent among subagents. Some people really like that pattern.

**Jared:** I love that pattern. I use that all the time.

**Tom:** You can design things however you want, and it's kind of fun to be able to design skills. If you want to create some kind of zoo where the zookeeper is the main agent and hands it off to the lion or whatever, however you want to represent your different tasks within that skill, you can be the architect you want. I think it's powerful because once you have a skill that accomplishes a task, you've freed up bandwidth and you've also made whatever process you were doing so much more consistent. It's empowering, and it's fun to make these skills.

**Jared:** I couldn't agree more. Once you nail skill development, it feels so good and it's amazing. Tom, thank you so much for joining us today virtually and sharing your knowledge about skills. It's been a fantastic presentation, and I can assure you that everyone in the studio audience here is clapping loudly for you at the moment. Thanks again.

**Tom:** Thank you so much for having me, Jared, and enjoy the rest of your conference.
