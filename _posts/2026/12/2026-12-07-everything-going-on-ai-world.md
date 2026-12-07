---
title: "A list of things going on in my AI-related world"
permalink: /blog/everything-going-on-ai-world
date: 2026-12-06
categories:
- ai
keywords: agent readability, llms.txt, Markdown mirrors, Developer Knowledge API, Google Antigravity, agentic traffic metrics, agent skills, group agents, afdocs.dev, AI Book Club, NotebookLM, share of model, technical writing
rebrandly: https://idbwrtng.com/everything-going-on-ai-world
description: "This post provides a quick tour of the AI-related documentation projects moving at once in my world right now. Topics include serving Markdown mirrors at .md, adding llms.txt and 50+ quick reference pages, exploring the Developer Knowledge API, tracking agentic traffic, running scheduled and group-agent skills, moving from an F to an A on afdocs.dev, wrapping up the AI Book Club after 19 books, and preparing a 2027 focus on designing docs for agents."
image: everything-going-on-ai-world-napkin-thumb.jpg
linkedin: https://lnkd.in/p/guTeU99F
---

* TOC
{:toc}

These past few weeks, everything seems like it's moving so fast. I've got my hands in a lot of different projects, efforts, and initiatives all seemingly going on at the same time. So while my usual approach is to go in depth with a topic in a blog post, this time I'll fan out and just briefly mention a few things going on, in a cursory way.

<figure><img style="max-width: 650px" src="{{site.media}}/everything-going-on-ai-world-napkin.jpg" alt="Black-and-white napkin sketch mapping out concurrent AI documentation projects, including Markdown mirrors, llms.txt, automated skills, agentic traffic logs, table parity, moving from books to podcasts, and looking ahead to 2027" /><figcaption>A napkin sketch of everything moving at once in my AI-related documentation work right now.</figcaption></figure>

## Leveling up the doc site for agents

First, we've leveled up our [doc site](https://developers.google.com/maps/documentation) in a few ways. We're now serving content at `.md`, not just `.md.txt`. This aligns more with standard and predictable Markdown mirror paths.

Also, we added an `llms.txt` file, which you can see at [https://developers.google.com/maps/llms.txt](https://developers.google.com/maps/llms.txt). This file actually links to a series of sub-llms.txt files. It's too early to say whether these files aid agent navigation. Cold discovery of the URL path isn't happening (and wasn't expected); we're evaluating whether agents that read a `.md` page follow the index link at the top of the file.

I also consolidated the quick reference guides that I wrote about earlier in [Rediscovering the quick reference for a new audience: agents](/blog/quick-reference-agent-intelligence). I realized that unless I expose them more explicitly on the site, they won't get picked up by search engines. You can browse them all here: [Google Maps Platform product quick references](https://developers.google.com/maps/documentation/quick-references). There are more than 50 of them, which becomes apparent when they're consolidated like this. The goal is to use these partly for product skill information, and also to surface that product skill information on our site for runtime coding agents that don't have the product skill files.

On the MCP side, I've also been paying more attention to the [Developer Knowledge API](https://developers.google.com/knowledge/api) and its companion MCP server. It's a publicly documented Google product for retrieving Google developer docs as Markdown, and it's interesting to see how centralized doc retrieval backends like this are evolving to serve coding agents more efficiently.

## A new daily rhythm and agentic traffic metrics

Writing docs has also taken on a different rhythm. I spend most of my day in the internal version of Google Antigravity's Agent Manager. I switch between 3–5 conversations at any given time. My go-to model is Gemini 4 Neon (High), and it's extremely good. If it's unavailable, I use Claude Opus instead. I spend most of my time reading, evaluating, and directing the responses, which can be lengthy.

One notable goal I'm chasing is to get a better handle on our agentic traffic metrics, which I consider essential for setting any goals around designing for agents. Trying to measure agentic traffic (outside of MCP-based requests) means digging into server-side logs and figuring out how to filter and parse the signal from the noise (e.g., crawlers and bots vs. runtime coding agents). Public reports from [Mintlify](https://www.mintlify.com/state-of-knowledge/2026), [Fern](https://buildwithfern.com/post/state-of-docs), and [DeveloperHub](https://developerhub.io/reports/ai-docs-report-2026) give a useful industry baseline, though building reliable site-level measurement is still a work in progress.

More broadly, I've been thinking about why pricing, billing, and setup pages are such tricky territory for coding agents in general. Someone proposed an interesting angle on this: agents tend to stall or send users back to the docs in areas where they can't act on the user's behalf, like setting up billing or configuring API keys in a cloud console. Simplifying those pages seems like a good investment regardless of the exact traffic breakdown.

{% include ads.html %}

## Group agents, personal agents, and automated skills

I've automated some of my release notes skills more completely using group agents. Internal group agents are shared team agents wired up to a specific product or release process that you can invoke by typing `@` and their name. I've instructed one skill to simply `@` the group agent to ask for the input parameters (build numbers, launch details, etc.). These group agents and personal agents are taking off. It seems like more and more, people use their personal agents to review changelists (CLs) and do other tasks.

In cases where group agents are absent, I simply tell my agent to pull this information from the release chat group threads where it exists. Previously, agents couldn't navigate these spaces, but now they can. Agents can go into any chat space, email thread, calendar event, Google Doc, issue tracker, changelist, version control history, or more that I can see. In other words, the agent's permissions mirror my own. In prompts I can say things like, "Jane replied to my email recently, go see that thread, and then update this changelist with the right information, and draft a reply to Jane."

Or I say, "John hasn't replied to this CL yet. Check his schedule and CLs to see what he's doing. Look at version history and see if he's even the right SME. If so, send him a friendly nudge via chat to review the CL." 

More and more I'm using AI to write comments, send emails, and send chats. For example, suppose I'm digging into some issue and find that an adjacent person is also working on a related issue. I might say, "Reach out to Sanjay about this project via a short email, ask him if he has an engineering implementation plan or more info about this topic and whether we should be collaborating or syncing more on this effort." Then the agent does this, pulling together layers of context I'd never have time to dig through myself, and provides an intelligent, actionable response.

## Presentations, weekly snippets, and readability scores

I also gave a couple of presentations last week. First I gave a presentation to the Write the Docs Australia conference on [Building SKILLs to help automate internal authoring workflows](https://www.writethedocs.org/conf/australia/2026/speakers/#speaker-tom-johnson-building-skills-to-help-automate-internal-authoring-workflows-tom-johnson). The video will be available shortly. In looking at the topic (agent skills), note that you submit talk proposals months ahead of time. I feel like agent skills are now old news, although they're also a tried-and-true technique that really works, not just hype. I have 35+ skills I use regularly.

I really like making new skills, especially skills that run on an automated schedule without me explicitly telling an agent to run them (for example, a weekly job that refreshes our `llms.txt` index). Scheduled skills are great because putting a skill on a schedule means you actually follow through on it. Either it works, you adjust it until it works, or you drop it because it doesn't. Either way, it's not a skill you create and forget about.

The other presentation I gave was an internal one — a spinoff of the WTD AU presentation, focused on a 2027 roadmap for tech writers: designing docs and products for agents. In 2027 I plan to shift the focus of an internal AI writing group I help organize toward designing docs for agents. 

BTW, whenever I propose pivots like this, I almost always hear these two objections: what about our human audience? What tradeoffs will we need to make as we write for agents? More on that in another post, but briefly, most of the time the improvements benefit both groups.

Back to the topic of skills — I just added another skill (or rather expanded an existing skill) in an interesting way. Each week I write weekly snippets that give a mini report on my week. I added an element to my snippets skill that looks at what everyone around me is doing and helps me understand where our work intersects.

What are those intersection points I want to know about? Some months back I explained my [AI strategy with docs](/blog/ai-strategy-to-fix-docs-based-logs) (also see this post: [Achieving a feedback improvement loop with documentation](/blog/improvement-feedback-loop-docs)). This strategy involves 3 main goals: (1) develop intake streams with teams to surface bugs, then route those bugs to the right teams, (2) develop skills to accelerate the doc bug fixing, and (3) make our docs agent-readable. This skill expansion gives me a detailed look into all the teams I'm working with and where their work intersects with my strategy. It ends with an action item list of things for me to do. It's pretty cool when you work at a place with so much transparency. I can see the bugs, changelists, and open work of the teams around me. Although I usually create skills to help with writing and publishing docs, I also like skills that do more information-gathering tasks like this, keeping me aware of what's going on around me.

On the third goal I mentioned, agent readability, our Maps doc site moved from an F to an A recently on the [afdocs.dev](https://afdocs.dev) score. I'm not sure if that means much without other paired metrics and goals, of which there are plenty. But it feels better at least on the surface. I want to get more serious about designing for agents in 2027. This is a direction I turned toward in the last couple of months, but I feel like it's the right direction to pursue in more depth. We've only scratched the surface on the topic.

For example, one category I got dinged on in that `afdocs.dev` report is the [Observability category](https://afdocs.dev/checks/observability), which includes checking for parity between your Markdown mirror and HTML content. On the surface, it seems like that would be easy. But have you actually checked for discrepancies between the two? When I checked our pricing and billing pages directly, they had parity issues because complex HTML tables don't convert cleanly into Markdown.

For example, some of our tables use merged divider rows (`colspan` rows) inside the table to separate pricing tiers, and those rows don't translate well to Markdown tables, breaking the structure or silently dropping the tier labels. Other tables without standard header markup convert with the Markdown separator row in the wrong place. A human scanning the rendered HTML page barely notices, but an agent reading the Markdown mirror gets broken data.

## Ending the AI Book Club and looking toward 2027

In other news, I did end my [AI Book Club](/ai-book-club/) recently. After 19 books on AI, I felt like it had run its course. Books were either repeating themes or just moving too slowly. Also, reading seems so tedious sometimes. I feel like my brain is on rapid fire. I mostly listen to [NotebookLM podcasts](https://notebooklm.google) that are AI-generated dialogs of everything going on at work — documents, proposals, strategies, and so on that are sprouting up all over the place. I also sometimes listen to podcasts about my own slides and blog posts. (If you haven't ever done this, it's always trippy.)

I have so many strategies and plans that I want to move forward. At the same time, a lot of the engineering teams I support are pushing out their last releases before the end of the year. I have about 10 changelists for new doc features queued up, just waiting to publish when the features release. I only have so much bandwidth, so in order to focus on some of the agentic strategies in Google Maps docs, I've been leaning more heavily on AI for the routine doc work. When SMEs add comments on the changelists, I often tell my agent to address the comments and stage draft replies for me to review. The staged replies from AI mostly look good.

It's not that routine release documentation is low-value work, of course. It's just that my value isn't really hitting its sweet spot if I'm spending most of my time writing docs that others can generate using AI themselves. Where tech writers can add more leverage now is with influencing agents. This perspective is partly why I see the pivot to agent influence with docs as so critical. If we just keep treading down the same path we've always walked down (writing and publishing tech docs in support of engineering teams), I think there's only one end to that story: fewer tech writers supporting more and more teams, with AI doing more of the writing.

I'm curious to see where we end up going in 2027. The latter half of 2026 definitely felt like a level-up. I've never so directly witnessed an immediate acceleration of everything as I've felt in the past several months. There really is a direct correlation between model capabilities and the pace and scope of our own work. I want to expand my view about what's possible and stop limiting myself. 

Before the year's end, there are a few projects I want to complete. (1) I want to source product skills more fully from our documentation. (2) I want to finalize our agentic traffic report and figure out how that informs our strategy. (3) I want to fix those HTML-to-Markdown parity issues for some problem areas on our site. (4) I also want to set up product intelligence loops that identify areas where agents fail or hit friction due to actual product gaps, not just bugs.

So much of our strategy comes from reviewing agent evaluation runs, looking at server-side metrics, analyzing other feedback channels, and taking direction from the challenges there. I think anytime you start by observing where the friction points for your audience (agent or human) occur, and then try to fix those friction areas, you can't go wrong.