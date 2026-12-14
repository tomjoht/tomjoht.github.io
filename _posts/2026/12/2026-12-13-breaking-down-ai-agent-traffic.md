---
title: "Breaking down AI agent traffic"
permalink: /blog/breaking-down-ai-agent-traffic
date: 2026-12-13
categories:
- ai
- technical-writing
keywords: agentic traffic, AI agent traffic, coding agents, Claude Code WebFetch, Markdown mirrors, llms.txt, MCP, RAG chunking, agent analytics, server-side logs, Mintlify, Fern, DeveloperHub
rebrandly: https://idbwrtng.com/breaking-down-ai-agent-traffic
description: "Mintlify, DeveloperHub, and Fern recently published reports showing that roughly half of developer doc traffic is now non-human. This post breaks down what's inside that traffic (coding agents, AI assistants, crawlers, and spoofed scanners), how Claude Code's WebFetch actually reads your pages, why low-volume MCP traffic can signal higher intent, five practical takeaways for doc sites, and why you should assemble your own agentic traffic report."
image: four_types_nonhuman_trafficthumb.png
linkedin: https://lnkd.in/p/gTKnQGhU
---

* TOC
{:toc}

Recently, Mintlify, DeveloperHub, and Fern documentation platforms published metrics on AI agent traffic to their sites. Those reports prompted my own investigation on the site I work on, and getting a basic read on agentic traffic has been a game changer for reasons I'll get into later. There's so much to say about agent traffic that it's hard to know where to start.

First, hats off to the three documentation platforms that shared their data, namely, DeveloperHub's [AI Docs Report 2026](https://developerhub.io/reports/ai-docs-report-2026) (covering July to October 2026), Mintlify's [2026 State of Knowledge Report](https://www.mintlify.com/state-of-knowledge/2026) (covering February to August 2026, along with their [March 2026 breakdown](https://www.mintlify.com/blog/state-of-ai)), and Fern's [State of Docs: Agents are your top readers](https://buildwithfern.com/post/state-of-docs) (published November 10, 2026). Broader web studies like Cloudflare's [The Internet has a second audience](https://blog.cloudflare.com/agentic-web) show the same shift, though these first three are more relevant because they focus on developer doc sites.

Before leaning too hard on those numbers, though, let's pause and consider bias. Why are these companies publishing metrics now? Do they stand to benefit?

Presumably, if you own a doc site and read these posts, you start thinking: holy s\*%#, half my traffic is non-human, and everything I've built is for humans. How do I quickly get Markdown mirrors, llms.txt, an MCP server, and agent analytics? Quick, onboard to Mintlify, DeveloperHub, or Fern! Maybe that's not their only motivation, but it's worth asking.

Some skepticism is healthy, but I don't think it's entirely warranted here. These platforms aren't just inventing a sales angle. They're documenting a real non-human audience we need to start writing for. Documentation tech stacks are probably a couple of years ahead of marketing stacks here, which still seem mostly unaware that so much of their traffic isn't human.

## Breaking down the non-human traffic

Just knowing that roughly half your traffic is non-human (39% on DeveloperHub, 51.7% on Fern's cohort, 66% on Mintlify by August) isn't enough. Analytics gets tricky fast because non-human traffic splits into four distinct buckets:

- **Runtime coding agents:** Your highest-impact web traffic. Agents inside terminals and IDEs like Claude Code, Cursor, Windsurf, Codex CLI, and Antigravity fetch your docs in real time while writing code. You can influence them at runtime instead of waiting months for a model retraining cycle. Across the industry reports, Claude Code is the largest named coding agent by a wide margin.
- **AI assistants:** Browser-based tools like Claude.ai and ChatGPT.com fetching pages on a user's behalf. These could represent a pre-build research phase while someone compares platforms or checks constraints before opening an editor.
- **Training crawlers and AI search indexers:** People lump all crawlers together, though they run on different timelines. Training crawlers (GPTBot, ClaudeBot) feed future model weights, so your doc updates take months to show up. AI search indexers (OAI-SearchBot, PerplexityBot) feed live search indexes where your edits surface much sooner.
- **Vulnerability scanners:** Malicious bots probing for exposed API keys or security holes while spoofing AI user-agent headers. DeveloperHub found that about 1 in 5 requests claiming to be an AI assistant (and nearly 2 in 5 using AI crawler names) were actually spoofed scanners.

<figure><a href="{{site.media}}/four_types_nonhuman_traffic.png"><img src="{{site.media}}/four_types_nonhuman_traffic.png" alt="Infographic titled 'The 4 Types of Non-Human Doc Traffic' with four cards: Runtime Coding Agents (real-time IDE and CLI fetches while coding), AI Assistants (pre-build research on a user's behalf), Crawlers and Search Indexers (feeding future model weights and live search), and Vulnerability Scanners (spoofed bots probing for keys and security holes)" /></a><figcaption>Non-human doc traffic splits into four buckets, and only the first three are worth optimizing for.</figcaption></figure>

Obviously you don't want vulnerability scanners in your counts, so you'll need to filter out the fakes by checking IP addresses and request patterns. The opposite problem also happens. Some coding agents don't identify themselves in the user-agent header, so their requests look like ordinary script traffic. Other agents never reach your site at all, because they pull your content from their provider's search index or from an installed skill. In other words, your logs probably count some traffic as AI that isn't, and miss some AI traffic that is.

There's another distortion hiding behind those 50% headlines: Raw requests aren't users. A human browser carries cookies, so analytics tools can tell the difference between 1,000 developers and 10 developers refreshing a page 100 times. Agents don't carry cookies, and some (especially browser-based assistants) fetch through shared cloud infrastructure, so server logs rarely show how many unique agents are behind the traffic. One developer prompt can fire 10 or 20 HTTP fetches (guessed 404s, retries, chained pricing and policy reads), and a handful of automated loops can rack up thousands of requests. Half of your requests being non-human doesn't mean half your actual audience is non-human.

At the end of the day, exact precision is probably impossible and not totally necessary. Even with these caveats, we know a massive share of developer doc requests are now non-human (though Fern saw huge variance, from under 10% on UI-heavy products to over 90% on code-driven APIs). Without getting lost in specifics, the general shift alone should jolt technical writing teams, because it upends decades of human-centered doc design. And we still know surprisingly little about how these agents actually read.

## How coding agents read your pages

Let's dig into that last point more — exactly how are coding agents "reading" your pages? What's going on when a web agent makes a request to your content? It depends on the agent. Take Claude Code, the top named coding agent across the reports. Seeing the numbers, you might assume Claude Code visits your Markdown mirror and reads the whole page top to bottom.

That isn't how it works with Claude Code's built-in WebFetch tool, at least as of late 2025. As [Mikhail Shilkov documented](https://mikhail.io/2025/10/claude-code-web-tools/), WebFetch takes a URL and a focused question, converts the page to Markdown (truncating past 100 KB), and hands it to a smaller model (Haiku) to summarize just the answer to that prompt.

To use an analogy, suppose a senior developer needs a current detail about an API that isn't in memory. Rather than reading the docs themselves, the senior developer pages an intern who shows up with a single Post-it note and a pen. The intern goes out, reads the page with one narrow question in mind, and brings back whatever fits on that Post-it note.

To see this in action, ask Claude Code's WebFetch to return a specific paragraph of a web page verbatim. It won't. It returns a compressed summary focused strictly on the question asked. Claude will say something like "My fetch tool only returned a paraphrase, so I can't give you the exact wording." Not every agent works this way (running curl, using another IDE harness, or calling an MCP server can pass raw Markdown straight to the main model). Still, knowing that the leading coding agent often reads your page through a summarizer can make you think twice about adding clever agent-oriented notes at the tops of your pages &mdash; those notes might not make it into the summaries.

{% include ads.html %}

## MCP, RAG, and why lower volume can mean higher intent

One dimension the web traffic reports barely touch on is MCP traffic, where coding agents query a documentation RAG server directly. For example, agents can query our [Google Maps Platform docs](https://developers.google.com/maps/documentation) using the [Developer Knowledge API](https://developers.google.com/knowledge/api), which acts as the RAG. The retrieving-developer-knowledge skill, which installs alongside the [Google Maps Platform skills](https://developers.google.com/maps/ai/agent-skills), teaches agents how to make these queries over MCP. 

How do agent-requested RAG results differ from web page traffic? Raw MCP volume is still far smaller than open-web agent traffic. In August, Mintlify saw 257 million agent web requests and just over 2 million MCP tool calls, a gap of more than 100 to 1.

Smaller volume doesn't mean lower importance, though. A web fetch can happen casually during a search, whereas an MCP call (often triggered by an installed product skill) usually means a developer deliberately wired up your tooling to build with your product right now, which signals a higher-intent builder.

There's another important difference with RAG requests: when an agent searches your docs over MCP, it usually isn't reading full pages. It's reading *chunks*. All your carefully structured pages get fed into a giant woodchipper that slices them into heading-level sections and returns isolated chunks. Gone is navigation. Gone is top-level context. Gone is page flow. For the most part, the chunks have to stand on their own.

Not every MCP call is a search, though. Mintlify found that 47% of MCP calls retrieved a page by its path, which happens when the agent already knows where the page lives.

When measuring RAG traffic, it also helps to separate who is calling it: coding agents in local IDEs (like [Antigravity](https://antigravity.google/)) over MCP, browser-based app builders (like Google [AI Studio](https://aistudio.google.com/)), and human visitors typing into an on-site docs chatbot. The more metrics you can collect about RAG calls, the better, because you can paint a more accurate picture of how agents are accessing your content.

When weighing channel priorities, don't write off crawlers either. Runtime agents feel urgent because you can influence them today, but training crawlers shape what a model knows before it ever decides to search. Live web fetches usually kick in only when a model knows its training might be stale or incomplete. 

For newer APIs, that means agents hit reference docs and changelogs, which fits Fern's finding that agents account for 74% of reference and changelog page views across its sites. For mature, well-known APIs whose syntax is already in model weights, live web fetches skew heavily toward fast-changing operational pages like pricing, billing, policies, and API key setup.

## The missing piece: Did your docs actually help?

While I like the data in these industry reports, what's still missing is a way to see whether our docs helped an agent finish the user's task. What scenario prompted the developer to ask their agent for help? What queries did the agent send to our RAG? Did the returned chunks contain the right answer? Closing that loop would give technical writers a real feedback system.

There's a catch, though. Suppose a user asks an agent to add a checkout flow to their app. On a remote MCP or RAG server, you never see that original prompt. Instead, the agent breaks the task into separate sub-queries, such as "how to create a payment session," "how to verify webhook signatures," and "which API version to pin." Or more likely, even more fragmented, vague queries like "ACME API checkout flow" and "pricing checkout multiple product bundles." Each query arrives on its own, which leaves you to guess backward at what the user was trying to build. 

To tell the full story, you need a complete picture of the user's query, how the agent decomposed the query to RAG, what was returned, other actions the agent took, and what the agent finally built. Each part of this user/agent journey is difficult to access, and these gaps leave the metrics with more unknowns.

## Five practical takeaways from the metrics

Putting these reports and reading mechanics together, let's boil it down to five practical steps:

- **Serve clean Markdown mirrors and check what breaks.** This is step one for almost any agentic strategy: serve Markdown mirrors for all your doc pages. Fern found 93% of agent requests go to Markdown. Mintlify, which counts HTML fetches by recognized AI user agents, found that 83% of agent traffic arrived through `.md` pages, llms.txt, or skills. Support `.md` URLs and `Accept: text/markdown` content negotiation, and inspect your rendered Markdown regularly. If you have colspans or rowspans in your tables, or click-to-load JavaScript tabs, your content is probably munged in the Markdown view. Watch page length too, because very long pages will get truncated by fetch limits like WebFetch's 100 KB cap.
- **Provide llms.txt as a navigation map without over-hyping it.** Crawler fetches almost never request llms.txt (DeveloperHub saw 1 in 5,000 crawler hits), and even for live coding agents it usually accounts for a small slice of traffic (around 4% on Mintlify and 5.7% on Fern). Still, because Markdown mirrors strip sidebar navigation, linking to llms.txt at the top of each Markdown page (plus links within the topic itself) helps agents orient. In Mintlify's controlled tests across 20 doc sites, adding a single link to llms.txt on Markdown pages cut 404s from 1.42 per task to 0.11. I remember ages ago reading Jakob Nielsen on [information foraging](https://www.nngroup.com/articles/information-foraging-leave-site/): readers follow link cues to refine their search path. Help agents forage the same way.
- **Treat high-traffic agent pages like Park Place billboards, in plain prose.** Find the handful of pages getting the heaviest agent traffic and make sure key guidance lives right there, such as how to get started, current API versions, or no-cost prototyping keys. Write that guidance in plain, visible prose for humans and agents alike rather than hidden or imperative "Attention agents:" directives that risk prompt-injection filters or get dropped during summarization. There's an important catch tied back to the Post-it-note intern analogy above: A note on a high-traffic page only survives summarization if it directly answers the question that brought the agent to that page. For example, putting free-tier or quick-setup guidance on a pricing page works if the agent came there asking about cost and billing; an unrelated promo banner gets filtered straight out.
- **Track agent 404s and add redirects.** DeveloperHub found that 12% of Claude's fetches hit missing pages (compared with 0.4% for ChatGPT). It blows my mind that an agent will flat-out guess where a page might live, like shooting in the dark at a target. Regularly monitor your agent 404 logs and add redirects where a valid destination exists (even if you never had a page there previously).
- **Prioritize reference docs, changelogs, and operational pages.** Agents lean heavily on API references, changelogs, pricing, policies, and setup pages rather than conceptual overviews. Treat those pages as first-class deliverables, and pair them with regular reviews of RAG queries and build tests to catch doc drift quickly. In short, identify those high-traffic pages that agents are going to and prioritize them.

Keep in mind that all five takeaways above focus on web fetches to your public docs. Your MCP server probably draws from those same docs, but search calls deliver them as chunks. For that reason, self-contained sections matter more there than page-level fixes like llms.txt links. Agents can also get product context without touching your docs at all, through bundled product skills or repo scaffolding (like starter templates or `AGENTS.md` files). Those channels are part of your docs surface too, even though they live outside your doc site.

## Assemble your own agentic traffic report

I haven't mentioned this yet, but you should absolutely try to assemble your own agentic traffic report. Standard JavaScript analytics like Google Analytics miss almost all agent traffic because agents fetch text directly without running scripts. You need server-side request logs (and MCP server logs, if you run one).

At work, I spent about two weeks tracking this data down. I used AI to figure out which server-side logs I needed, how to get permissions, and who to nudge. I was patient and persistent. I kept knocking on doors until they opened. Eventually I pulled the sources together to compile the first agentic traffic report our group had seen, and we could suddenly answer questions we'd only been guessing about.

When I pulled server-side logs on the docs I work on, the broad patterns matched what these reports describe: non-human traffic is now a major share of requests, coding agents lean heavily on Markdown exports, MCP volume is much smaller than open-web fetches, and coding agents regularly guess URLs and hit 404s.

Additionally, once you have an agent traffic report, you can start to answer all kinds of questions about agents and behavior. For example, remember those [quick reference pages](/blog/quick-reference-agent-intelligence) I wrote about recently? How are they performing? Are agents accessing them? Are they performing better with MCP or web fetches? How do they compare to the traditional product overview? I could finally start answering those questions with real numbers (more on that in another post).

Analytics informs strategy, and when you can speak to strategy with your own data, your influence in an organization goes way up. You can make real decisions instead of speculating. Should you invest more in product skills, MCP retrieval, or Markdown mirrors? Are updates on high-traffic pages changing agent behavior? Once you unlock your own logs, you unlock the ability to steer your docs strategy with evidence.