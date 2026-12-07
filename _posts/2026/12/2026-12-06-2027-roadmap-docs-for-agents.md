---
title: "A 2027 roadmap for technical writers: designing docs and products for agents"
permalink: /blog/2027-roadmap-docs-for-agents
date: 2026-12-06
categories:
- ai
keywords: 2027 roadmap, technical writing, designing docs for agents, agent readability, agent skills, agent analytics, task-outcome evals, share of model, product friction loop, MCP chunking, llms.txt
rebrandly: https://idbwrtng.com/2027-roadmap-docs-for-agents
description: "A three-phase roadmap for technical writers heading into 2027, adapted from a recent presentation. Phase 1 uses agent skills to compress routine doc maintenance, Phase 2 focuses on designing and testing documentation for coding agents alongside human developers and non-technical builders, and Phase 3 feeds recurring agent friction back into product design to earn share of model."
image: 2027-roadmap-docs-for-agents-napkin-thumb.jpg
pulbished: false
---

* TOC
{:toc}

With 2026 wrapping up, I keep thinking about where I should put my energy next year. If AI tools can already draft my release notes, summarize engineering changes, and clean up reference pages, what work is worth spending my time on? And if I only use AI to do the same traditional documentation tasks faster, where does that road lead?

From my own experience this year, simply doing the traditional tech writer job faster tends to stretch me across more and more products while routine authoring loses value. I've settled on a three-phase roadmap for where I see technical writing heading in 2027 (at least the paths I want to go down), adapted from a presentation I gave recently:

1. **Automate routine doc work** so I reclaim bandwidth each week.
2. **Design documentation for coding agents** so they succeed when building with our product (this is where I want to spend most of 2027).
3. **Feed agent friction back into product design** so agents choose our product on merit.

<figure><img style="max-width: 650px" src="{{site.media}}/2027-roadmap-docs-for-agents-napkin.jpg" alt="Black-and-white napkin sketch showing the three-phase 2027 roadmap for technical writers: automating routine doc work from 5 days to 1, designing and testing docs for agents, and feeding friction back into product merit" /><figcaption>A three-phase roadmap for 2027: automate routine doc maintenance, spend the reclaimed time designing docs for agents, and route recurring agent friction back into product fixes.</figcaption></figure>

## Phase 1: Automate routine doc work

Most of my 2026 went into Phase 1. I found that reusable agent skills can compress recurring doc maintenance from a full five-day week down to a day or two, which frees up the rest of my week for Phase 2. For example, I use skills to generate release notes and breaking-change checks straight from code diffs. I turn rough SME notes and API specs into publishable drafts, and I run scheduled checks on incoming API source code changes to stage review comments before release.

In other words, routine drafting is getting pretty close to a commodity, and compressing that work buys me time for harder problems that automated drafting won't solve. However, I don't think technical writers disappear from traditional docs. Someone still has to own governance, consistency, and accuracy, because docs without an owner tend to decay into an outdated wiki fairly quickly.

## Phase 2: Design docs for an "alien" audience

Phase 2 is where I plan to spend most of 2027, and where I think technical writers more broadly should focus. Public traffic reports across several documentation platforms all point in the same direction:

- **Mintlify:** In its [2026 State of Knowledge report](https://www.mintlify.com/state-of-knowledge/2026), AI agent traffic rose from 20.8% in February 2026 to 66% in August 2026 (257 million agent requests vs. 131 million human page loads).
- **Fern:** Its [State of Docs](https://buildwithfern.com/post/state-of-docs) report measured 51.7% AI traffic in September 2026 across a consistent cohort of 90 sites, up from 13.5% in January.
- **DeveloperHub:** Its [AI Docs Report for 2026](https://developerhub.io/reports/ai-docs-report-2026) found that 39% of readers from July to October 2026 were AI (30% crawlers and 9% live assistants).

Each platform counts requests a little differently, of course. Even so, it's clear that coding agents are already a primary audience for developer docs.

The trouble is that agents don't read anything like humans do. MCP servers and RAG pipelines pull isolated chunks instead of full pages, so a warning banner or deprecation note at the top of a page rarely carries down to a section halfway down the file. Long pages can also get cut off or summarized mid-fetch by smaller models, which means details near the bottom vanish without an error.

Visual formatting breaks down too. When HTML gets converted to Markdown, cues like CSS icons, color-coded badges, and JavaScript click-to-load tabs often disappear. Technical communication has always started with understanding the audience, yet we still know very little about how different coding agents behave. Most of the advice I read online right now comes from vendor blogs and untested claims, so there is plenty of room for real experimentation.

### What designing for agents covers

When I audit a doc site for coding agents, most of the work falls into three buckets:

- **Findability:** Serve clean `.md` mirrors and check what gets lost during HTML conversion. Add `llms.txt` links so agents hit fewer 404s, keep legacy APIs from outranking current ones, and watch out for web caches and summarizers.
- **Structure:** Use real headings and modular sections for [MCP chunking](/blog/chunking-content-for-mcp-ingestion-agent-readability), and carry [top-level page notes into independent chunks](/blog/agent-readability-deprecated-content-page-notes). Avoid JS-only tabs and [overly long pages](/blog/make-documentation-agent-friendly) that get truncated, and spell out status or table meaning in text instead of [color or CSS styling](/blog/identify-semantics-in-styling-agents).
- **Content and skills:** Keep code samples runnable as written, and add compact [quick reference pages](/blog/quick-reference-agent-intelligence) that summarize an API in one place. Document environment variables, sandbox keys, and "not supported" limits clearly, and keep product skills single-sourced from the docs.

{% include ads.html %}

### Measure first with analytics, scorecards, and evals

Before I start rewriting pages on a hunch, I want some basic measurement in place so I can tell whether my edits help. Three layers cover most of what I need, though each comes with a catch:

- **Agent analytics:** Standard JavaScript analytics miss most agent fetches. Server logs and MCP call logs show which pages agents request, though raw request counts don't equal task volume, and user-agent headers can be missing or spoofed.
- **Readability scorecards:** Tools like [afdocs.dev](https://afdocs.dev) and platform linters catch broken Markdown, weak headings, and hidden tabs fast. Still, no study proves a higher scorecard rating guarantees better coding results.
- **Task-outcome evals:** Paired before-and-after tests check whether a doc edit helps an agent finish a real build task. Just watch out for tiny test sets, since random noise can look like real lift without a baseline.

In practice, I like to work through them in that order. Start with analytics to see where agents go, run scorecards to clear obvious structural bugs, and use paired evals to check whether big doc changes make a difference.

### Close the loop with continuous friction tracking

Metrics alone don't tell me how to fix a page, so I pair them with a continuous friction loop (I wrote more about this in [Achieving a feedback improvement loop with documentation](/blog/improvement-feedback-loop-docs)). The loop has four steps:

1. **Replay build tasks:** Run realistic build prompts in my own test setup and check the tool traces and build logs for stalls.
2. **File and route bugs:** Log concrete failures, separate doc bugs from product gaps, and send each issue to the right owner.
3. **Fix the docs:** Draft edits grounded in the actual API source and review them before publishing.
4. **Verify with evals:** Re-run the paired evals against the updated Markdown to confirm the fix worked.

One thing I've learned from running these replays is that you can't trust an agent's own explanation of why it failed. Agents are unreliable narrators and will often invent a plausible excuse or blame the wrong step. Because of that, I rely on tool traces and build outcomes instead of an agent's self-report.

### Balancing three audiences at once

Of course, none of this means abandoning human readers. Alongside coding agents and experienced developers, a third group is growing fast. More people without a coding background are using AI tools to build apps.

When their agent stalls on project setup, authentication, billing, or console steps, these builders open the docs themselves and hit terminology a veteran engineer takes for granted. Good docs in 2027 will probably have to serve all three audiences on the same site without splitting everything into separate silos.

## Phase 3: Design products so agents choose them

Once an agent can read my docs and build with an API, a harder question comes up. Why did the agent pick our product in the first place? Or why did it skip us and reach for a competitor?

More teams are tracking "share of model" by running unbranded prompts across Gemini, ChatGPT, Claude, and Perplexity to see which tools models recommend for an open-ended task. When a product doesn't show up, the first instinct I see is to reach for SEO or generative engine optimization (GEO) tactics.

Public evidence makes me skeptical that SEO tricks will go very far here. In an [Ahrefs study of ChatGPT query fan-out](https://ahrefs.com/blog/query-fan-out-chatgpt/), only 14.4% of 66.6 million free, logged-out responses even contained web search fan-out queries. Most of the time, the model answered straight from memory.

Even when a model does pull live search results, it doesn't always follow them. In [research on LLM knowledge conflicts](https://arxiv.org/abs/2305.13300) (arXiv:2305.13300v4), models followed clean, consistent external evidence, but when search results were mixed, they showed strong confirmation bias toward what they already remembered from training. In other words, SEO might help at the margin when a model is unsure, yet I doubt it often overrides training priors.

Instead, I think durable share of model comes from product merit. While replaying agent build sessions, I keep seeing the same walls push agents toward simpler open-source options. Common culprits include missing client SDKs (like no browser library, forcing raw REST workarounds), limited sandbox keys that skip key endpoints, CORS blocks, or heavy billing and API key setup.

That puts technical writers in a good spot to run a product intelligence loop alongside the doc loop. When an agent stalls on a build, I can check the actual API behavior to rule out hallucinations, separate doc bugs from real product gaps, and track which gaps keep showing up. Handing those vetted patterns to product managers gives writers a useful voice in product decisions.

## Open questions for 2027

Putting these three phases together gives me a rough map for the year ahead. Phase 1 frees up the time, Phase 2 takes most of my energy, and Phase 3 ties doc work back to product quality. Still, I'm left with a few open questions as I try to put this into practice:

- Once I've automated most of my routine doc work, should designing docs for agents become my main focus in 2027?
- How can we test doc-design advice with repeatable experiments instead of relying on vendor claims?
- How do I serve coding agents, veteran developers, and non-technical builders cleanly on the same site?

For a longer narrative version of these ideas (including how I compressed five days of routine doc work into one), see [A three-phase path to reinventing the tech comm career](/blog/path-to-reinventing-tech-comm-career). If you're wrestling with any of these same shifts on your own docs team, I'd be curious to hear how you're approaching 2027.
