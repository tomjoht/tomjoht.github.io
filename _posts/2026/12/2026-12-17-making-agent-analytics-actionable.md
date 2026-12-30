---
title: "Making agent analytics actionable"
permalink: /blog/making-agent-analytics-actionable
date: 2026-12-17
categories:
- ai
keywords: agent analytics, AI agent traffic, agent traffic report, MCP retrieval, Markdown mirrors, llms.txt, agent-guessed 404s, redirects, agent skills, docs metrics
rebrandly: https://idbwrtng.com/making-agent-analytics-actionable
description: "In my previous post, <a href='/blog/breaking-down-ai-agent-traffic'>Breaking down AI agent traffic</a>, I wrote about the importance of putting together your own agent traffic report. In this post, I'll expand on this idea with more guidance. My agent analytics effort is in progress and I'm documenting my journey here, so be patient and feel free to provide input to help steer it."
image: making-agent-analytics-actionable-charcoal-thumb.jpg
linkedin: https://lnkd.in/p/gexz8R62
---

<figure><a href="{{site.media}}/making-agent-analytics-actionable-charcoal.jpg"><img style="max-width: 650px" src="{{site.media}}/making-agent-analytics-actionable-charcoal.jpg" alt="Charcoal sketch showing chaotic charts, broken links, and faint bot silhouettes on the left being examined through a hand-held magnifying glass in the center, resolving on the right into signpost arrows, clean document pages, a wrench and gear fixing a page corner, and task cards arranged in a weekly loop" /></a><figcaption>Turning messy agent analytics into scoped, repeatable doc improvements takes human scrutiny in the middle.</figcaption></figure>

Note that a report about agentic traffic gets attention fast. Teams across organizations are trying to figure out how agents use their docs, and most of the conversation is still guesswork. Real traffic data replaces guesswork with evidence, and sharing the report widely turns you into a go-to source for people who have questions. You might find yourself suddenly being asked questions about agent behavior and optimization that are beyond what you know. If you used AI to gather a lot of the metrics and put together the report, you'll soon be on the hook to explain it all in depth.

As a reult, just possessing some metrics about agents isn't enough. You have to *understand* what the numbers measure, because agent analytics are much messier than Google Analytics. For example, one chart in my report flagged off-topic pages from another domain appearing in MCP results. When I dug into the query behind it, I found it was mixing automated test traffic with real users and mislabeling legitimate policy pages on a sibling domain as off-topic (a phenomenon called "domain bleed"). If I hadn't questioned the chart, I might have asked engineering for a domain filter we didn't need instead of fixing the query.

## What I included in the report

In my agent metrics report, I included sections such as the following:

* Human browsers vs. AI agent channels
* Direct web traffic: runtime agents vs. crawlers and top platforms
* MCP and documentation API lookups
* What agents read by page category
* Top 10 most visited pages
* Top 10 downloaded agent skills
* Markdown delivery modes and llms.txt uptake
* Top 10 guessed URL 404 errors

And a few other categories. I made the report as visual as possible, full of charts and other graphics (so that people could glance through it). At the top and bottom I bookended the report with "What changed this week" and "What the docs team should do next" (my attempt at making metrics more actionable).

I converted the agent analytics into an automated skill that runs weekly to gather the latest info. After gathering the data, the skill archives last week's results and publishes the new ones to an internal web page. Then it emails the updates to people interested in following it.

## Turning the report into actions

Over the course of my tech comm career, I've fallen into many actionless metrics report meetings where we sit around and wonder what to do with the metrics we're seeing, like time on page, most visited, and least visited. Is more time on page good, or does it indicate problems? *Cue the shoulder shrugs.* ¯\\\_(ツ)\_/¯

For my agent traffic report, I instructed the skill to surface possible action items from each report. I obviously vet those suggestions before filing bugs, because automated audits mix real problems with misclassified charts, trivial style nits, or changes that belong with a page generator's owner. But the intent is to move from analysis to action.

I started with the following actions:

* **For the agent-guessed 404 URLs, create a pull request with the redirects.** In the redirect file, note that the redirects address agent-guessed URLs (so that people have a historical trail about why we have redirects for pages we never had). This is among the easiest fixes to make, and week over week I can start to see whether those same redirects are leading to fewer 404s.

* **For the top 10 visited pages, review the Markdown mirror and make sure it reflects the HTML accurately.** In practice, you have to separate actual defects from cosmetic quirks. Some issues break code for both humans and agents, like invalid JSON examples, stale anchors, broken code spans, or copy-pasted wrong API names. Other automated Markdown suggestions make the human page worse (like flattening readable lists or adding awkward commas to stacked lines). Part of the task is knowing what not to fix.

* **For the most-visited product skills, audit them for issues.** This opens a whole other discussion, but basically if you have product skills and know the download numbers, review those top-downloaded skills. And if you think you have too many skills to feasibly review, remember the Pareto Principle. If 80% of the agent traffic originates from just 20% of the skills, this cuts your workload down a lot. You can fix just 20% of your content and have 80% impact. I don't often like to think about this 80/20 rule, as it makes so much of my other work seem insignificant, but in triaging where to apply edits and updates, focus on that 20%. Let your agent metrics report guide you.

* **Fix MCP retrieval issues, such as the wrong pages being returned for queries.** With MCP retrieval issues, often the cause is structural. If a guide hides its class names and code samples inside an interactive iframe widget, search indexes and RAG retrievers can't read them. As a result, queries fall back to older docs that share the same vocabulary in plain text. Putting real identifiers and inline snippets directly in the page text fixes retrieval for both humans and agents.

I'm only scratching the surface here, and yesterday I spent a long time just working my way through half the above list. (One problem I have is that I want to make all these fixes myself rather than assigning them out to others, but this doesn't scale and I need to get a lot better at assigning bugs out to people.)

That's where the weekly loop helps. You can't fix every finding yourself. Also, don't act on every chart or audit result without checking it first. When you pair a weekly report with a bit of human skepticism, you end up with vetted, well-scoped bugs you can hand to the right owners. Overall, I love the idea that metrics can lead to actionable tasks, so that week over week you can see if you're improving in the areas you're working on.

{% include ads.html %}