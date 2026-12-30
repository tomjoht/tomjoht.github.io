---
title: Agent traffic report
permalink: /agent-traffic/
type: page
last-modified: 2026-12-29
---

This report looks at how AI agents, crawlers, and other bots use this site. The numbers are for 30 days, from November 27 through December 26, 2026, and most of them come from Cloudflare, which handles the requests to the site. For details about the tools and their limits, see [Where the numbers come from](#method).

This report is AI-generated. I connected Claude to my analytics through Cloudflare and Google Analytics and asked it to explain the numbers in a lot of detail. Sorry if parts of it seem long or specific to the questions and concerns I had. I'm sharing it here as a way to learn about agent traffic.
{: .aiNote}

{{site.data.alerts.note}}There are five reports about this site's audience. This page covers all requests to the site, and most of them come from bots. The <a href="/analytics/">Site analytics</a> page uses Google Analytics and covers mostly human readers. For how those two sets of numbers fit together, see <a href="#compare">How this compares with site analytics</a>. The other reports cover the <a href="/newsletter-stats/">newsletter</a>, the <a href="/podcast-stats/">podcast</a>, and the <a href="/course-stats/">courses</a>.{{site.data.alerts.end}}

* TOC
{:toc}

## Terms used in this report {#terms}

Some of the words for this kind of traffic overlap, so this report uses them in the following ways:

* **Page request:** A request for a page that loaded successfully as HTML or Markdown. The counts leave out images, scripts, feeds, redirects, and errors.
* **Bot:** Any program that requests pages automatically. Many bots have nothing to do with AI, such as a search engine's crawler or a tool that checks for broken links.
* **Crawler:** A bot that goes through a website page by page and collects what it finds.
* **Agent:** A bot that uses an AI model to do something for a person, such as answering a question or writing code, and decides for itself which pages to open. This report calls them "live agents," because someone is usually waiting for the result.

In other words, every crawler and agent is also a bot, but most of the bots on this site aren't agents. Other reports sometimes use the word "agent" for all AI traffic, including crawlers.

## Main findings {#findings}

Cloudflare records every page request, so people, AI agents, and other bots are mixed together in its numbers. The following graphic shows an estimate of how the requests divide:

<div class="trafficGraphic">
  <p class="trafficTitle"><b>All page requests: 892,243</b> (November 27 through December 26, 2026)</p>
  <div class="trafficSummary">
    <div><span class="trafficBig">About 5%</span> people</div>
    <div class="right"><span class="trafficBig">About 95%</span> bots and agents</div>
  </div>
  <div class="trafficBar" role="img" aria-label="Bar showing the share of page requests: people 4.7%, AI crawlers and agents 26.8%, other bots that identify themselves 29.7%, and probably bots using a browser's name 38.9%.">
    <span class="seg people" style="flex-grow: 41678" title="People reading in a browser: 41,678 (4.7%)"></span>
    <span class="seg ai" style="flex-grow: 238752" title="AI crawlers, assistants, and coding agents: 238,752 (26.8%)">26.8%</span>
    <span class="seg named" style="flex-grow: 264555" title="Other bots that identify themselves (search engines, SEO tools, scripts): 264,555 (29.7%)">29.7%</span>
    <span class="seg masked" style="flex-grow: 347258" title="Probably bots using a browser's name: 347,258 (38.9%)">38.9%</span>
  </div>
  <table class="agentTable">
    <thead>
      <tr><th><b>Group</b></th><th><b>Page requests</b></th><th><b>Share</b></th></tr>
    </thead>
    <tbody>
      <tr><td><span class="swatch people" aria-hidden="true"></span>People reading in a browser</td><td>41,678</td><td>4.7%</td></tr>
      <tr><td><span class="swatch ai" aria-hidden="true"></span><a href="#ai_requests">AI crawlers, assistants, and coding agents</a></td><td>238,752</td><td>26.8%</td></tr>
      <tr><td><span class="swatch named" aria-hidden="true"></span><a href="#other_bots">Other bots that identify themselves</a> (search engines, SEO tools, scripts)</td><td>264,555</td><td>29.7%</td></tr>
      <tr><td><span class="swatch masked" aria-hidden="true"></span><a href="#browser_names">Probably bots using a browser's name</a></td><td>347,258</td><td>38.9%</td></tr>
    </tbody>
  </table>
  <p class="trafficCaption">The number for people is the page view count from Google Analytics. The other numbers come from Cloudflare. The last group ("Probably bots using a browser's name") is an estimate, and it also includes some people who block Google Analytics.</p>
</div>

The following are the main findings:

* People made about 5% of the page requests, and bots made nearly all of the rest.
* AI crawlers and agents made about 27% of the requests (238,752 of 892,243). The real share could be higher, because some AI tools might be using a browser's name.
* Crawlers made about 96% of the AI requests. Live agents, such as Claude Code and ChatGPT, made the other 4%.
* Claude made about 54% of the live agent requests (5,270 of 9,830), mostly through Claude Code. Cloudflare found something similar across its network, where [Claude averaged 50% of AI agent requests](https://blog.cloudflare.com/radar-2026-year-in-review/) in the last quarter of 2026.

### How people are separated from bots {#people_and_agents}

Cloudflare doesn't say which requests come from people, at least not on this site's plan. Google Analytics helps with this, because it depends on a script that most bots don't run. It counted 41,678 page views in the same 30 days, which is about 5% of the 892,243 page requests. This report treats the other 95% as bots.

## What's in each group {#groups}

The first graphic has three groups of bots. This section divides each one into smaller parts and explains what's in it.

### AI crawlers and agents {#ai_requests}

The following graphic covers the 238,752 requests from AI crawlers, assistants, and coding agents, which is the dark blue part of the first graphic:

<div class="trafficGraphic">
  <p class="trafficTitle"><b>AI requests: 238,752</b> (November 27 through December 26, 2026)</p>
  <div class="trafficSummary">
    <div><span class="trafficBig">About 96%</span> crawlers</div>
    <div class="right"><span class="trafficBig">About 4%</span> live agents</div>
  </div>
  <div class="trafficBar" role="img" aria-label="Bar showing the share of AI requests: crawlers for AI search 59.7%, crawlers for AI training 36.2%, AI assistants 2.6%, and coding agents 1.6%.">
    <span class="seg search" style="flex-grow: 142517" title="Crawlers for AI search: 142,517 (59.7%)">59.7%</span>
    <span class="seg training" style="flex-grow: 86405" title="Crawlers for AI training: 86,405 (36.2%)">36.2%</span>
    <span class="seg assistant" style="flex-grow: 6092" title="Live agents: AI assistants: 6,092 (2.6%)"></span>
    <span class="seg coding" style="flex-grow: 3738" title="Live agents: coding agents: 3,738 (1.6%)"></span>
  </div>
  <table class="agentTable">
    <thead>
      <tr><th><b>Group</b></th><th><b>Page requests</b></th><th><b>Share</b></th></tr>
    </thead>
    <tbody>
      <tr><td><span class="swatch search" aria-hidden="true"></span>Crawlers for AI search</td><td>142,517</td><td>59.7%</td></tr>
      <tr><td><span class="swatch training" aria-hidden="true"></span>Crawlers for AI training</td><td>86,405</td><td>36.2%</td></tr>
      <tr><td><span class="swatch assistant" aria-hidden="true"></span>Live agents: AI assistants</td><td>6,092</td><td>2.6%</td></tr>
      <tr><td><span class="swatch coding" aria-hidden="true"></span>Live agents: coding agents</td><td>3,738</td><td>1.6%</td></tr>
    </tbody>
  </table>
  <p class="trafficCaption">Crawlers collect pages for AI search or for AI training. "Live agents" are AI assistants and coding agents, which usually fetch a page when someone has just asked a question.</p>
</div>

The mix looks different on sites that host developer docs. For example, DeveloperHub's [AI Docs Report for 2026](https://developerhub.io/reports/ai-docs-report-2026) found that crawlers were 30% of readers and live assistants were 9%, compared to about 26% and 1% on this site. The two reports don't count traffic the same way. However, this site is mostly blog posts and courses, so people have fewer reasons to send a coding agent here while they build something. For more about these bots, see [AI crawlers](#ai_crawlers) and [Assistants and coding agents](#live_agents).

### Other bots that identify themselves {#other_bots}

The bots in this group give a name that isn't a browser and isn't a known AI tool. They made 264,555 requests:

<div class="trafficGraphic">
  <p class="trafficTitle"><b>Other bots that identify themselves: 264,555</b> (November 27 through December 26, 2026)</p>
  <div class="trafficBar" role="img" aria-label="Bar showing the share of requests from other bots that identify themselves: other scripts and bots 41.7%, search engines 32.1%, SEO and marketing tools 19.1%, link previews 6.3%, and feed readers and podcast apps 0.9%.">
    <span class="seg scripts" style="flex-grow: 110228" title="Other scripts and bots: 110,228 (41.7%)">41.7%</span>
    <span class="seg engines" style="flex-grow: 84821" title="Search engines: 84,821 (32.1%)">32.1%</span>
    <span class="seg seo" style="flex-grow: 50550" title="SEO and marketing tools: 50,550 (19.1%)">19.1%</span>
    <span class="seg previews" style="flex-grow: 16569" title="Link previews: 16,569 (6.3%)"></span>
    <span class="seg feeds" style="flex-grow: 2387" title="Feed readers and podcast apps: 2,387 (0.9%)"></span>
  </div>
  <table class="agentTable">
    <thead>
      <tr><th><b>Group</b></th><th><b>Largest names (approximate requests)</b></th><th><b>Page requests</b></th><th><b>Share</b></th></tr>
    </thead>
    <tbody>
      <tr><td><span class="swatch scripts" aria-hidden="true"></span>Other scripts and bots</td><td>ClueWeb (11,000), MirendilBot (4,800), docs-ssh (4,000)</td><td>110,228</td><td>41.7%</td></tr>
      <tr><td><span class="swatch engines" aria-hidden="true"></span>Search engines</td><td>Baidu (23,000), Epochal (20,300), Bing (20,100), Google (7,200)</td><td>84,821</td><td>32.1%</td></tr>
      <tr><td><span class="swatch seo" aria-hidden="true"></span>SEO and marketing tools</td><td>Barkrowler (14,000), Semrush (12,900), Ahrefs (7,000)</td><td>50,550</td><td>19.1%</td></tr>
      <tr><td><span class="swatch previews" aria-hidden="true"></span>Link previews</td><td>Facebook (11,900), Pinterest (2,800)</td><td>16,569</td><td>6.3%</td></tr>
      <tr><td><span class="swatch feeds" aria-hidden="true"></span>Feed readers and podcast apps</td><td>NewsFeedReader (500), Tiny Tiny RSS (300)</td><td>2,387</td><td>0.9%</td></tr>
    </tbody>
  </table>
</div>

"Other scripts and bots" covers everything that didn't fit elsewhere, and it has more than 2,200 different names. University and research projects made about a quarter of these requests. The largest one is ClueWeb, a crawler from Carnegie Mellon University that made about 11,000 requests. The others include link checkers, small search companies, scripts that people wrote with common programming tools, and labels that are too vague to identify (for example, some just say "Mozilla/5.0"). Some of these bots might also collect text for AI, but their names don't say so.

It's a little surprising how few of the search engine requests come from Google. Baidu requested about three times as many pages as Google's search crawler did in this period, but it sent 14 visits to the site, compared to 4,213 from Google.

### Bots that use a browser's name {#browser_names}

Each request includes a short label, called a user agent, that says what program is asking for the page. Programs write their own labels, so a bot can send the same label that Chrome or Safari sends. In total, 388,936 page requests had a browser's name. Google Analytics counted 41,678 page views from people, which leaves about 347,000 requests that probably came from bots. The following graphic divides them by how strong the evidence is:

<div class="trafficGraphic">
  <p class="trafficTitle"><b>Probably bots using a browser's name: about 347,000</b> (November 27 through December 26, 2026)</p>
  <div class="trafficBar" role="img" aria-label="Bar showing the share of requests that probably came from bots using a browser's name: browser version from 2025 or earlier 55%, newer version with another sign of a script 8%, and no clear sign 37%.">
    <span class="seg oldver" style="flex-grow: 191900" title="Browser version from 2025 or earlier: about 192,000 (55%)">55%</span>
    <span class="seg othersign" style="flex-grow: 28600" title="Newer version, but with another sign of a script: about 28,500 (8%)">8%</span>
    <span class="seg nosign" style="flex-grow: 126800" title="No clear sign: about 127,000 (37%)">37%</span>
  </div>
  <table class="agentTable">
    <thead>
      <tr><th><b>Group</b></th><th><b>Page requests</b></th><th><b>Share</b></th></tr>
    </thead>
    <tbody>
      <tr><td><span class="swatch oldver" aria-hidden="true"></span>Browser version from 2025 or earlier</td><td>About 192,000</td><td>55%</td></tr>
      <tr><td><span class="swatch othersign" aria-hidden="true"></span>Newer version, but with another sign of a script</td><td>About 28,500</td><td>8%</td></tr>
      <tr><td><span class="swatch nosign" aria-hidden="true"></span>No clear sign</td><td>About 127,000</td><td>37%</td></tr>
    </tbody>
  </table>
  <p class="trafficCaption">These numbers are estimates. They assume that the people counted by Google Analytics all use a recent browser, so the page views from people are subtracted from the last group.</p>
</div>

The three groups are based on the following signs:

* **Browser version from 2025 or earlier.** Browsers update themselves, so most people have a recent version. A script keeps sending whatever version its author typed in. For example, visitors that called themselves Chrome 131 on Windows requested 12,417 pages from December 9 through December 26, but they downloaded the site's style files only 18 times. That version of Chrome came out in November 2024. Some people do still use an old browser, so a small part of this group could be real readers.
* **Another sign of a script.** About 22,000 of these requests used an older type of connection (HTTP/1.1) that current browsers don't normally use with this site. Another 6,000 or so claimed to be Chrome 160, which was still in beta testing.
* **No clear sign.** The version and the connection both look normal. This group includes readers who block Google Analytics, but they don't seem to explain most of it. Even if half of the site's readers blocked Google Analytics, they would account for only about 42,000 of these requests. The rest are probably bots with a better disguise.

The style files provide another way to check. A real browser downloads the files that control a page's style, while a simple script usually takes only the page. From December 9 through December 26, about 69% of the page requests with a browser's name came from labels that rarely or never downloaded those files. Some bots run a full browser and download everything, so the real share is probably higher.

This is the hardest group to explain, because the data doesn't show who runs these bots or what they do with the pages. Some of them could be collecting text for AI. LWN, a news site about Linux, gets similar traffic and has [connected it to the search for AI training data](https://lwn.net/Articles/1080822/).

## How many bots visit the site {#how_many_bots}

This report counts requests, and there isn't a reliable way to count the bots themselves. However, it's possible to make a rough estimate.

Bots that identify themselves can be counted by name. In these 30 days, about 40 AI crawlers and agents and about 2,400 other names requested at least one page. Most of them requested only a few, and fewer than 200 names requested 100 pages or more. As such, a rough estimate is that a little under 200 identified bots use the site regularly.

Bots that use a browser's name are much harder to count. From December 9 through December 26, the requests with a browser's name came from about 116,000 internet addresses, and 88% of those addresses requested only one page. Google Analytics counted about 13,400 visitors on the same days, so most of the addresses probably belong to bots.

This doesn't mean that there are 100,000 bots, though. Some scrapers, which are bots that copy web pages in bulk, send their requests through a huge number of addresses, including home internet connections, so that each request looks like a different reader. LWN has described [coordinated requests from millions of addresses](https://lwn.net/Articles/1080822/) that each visit two or three times at most. The pattern on this site is similar, so a much smaller number of programs could be behind most of the addresses. A reasonable guess might be in the hundreds, but nothing in this data can confirm it.

## Should bloggers write more for bots? {#write_for_bots}

Most bloggers probably don't need to, if writing for bots means publishing separate content for them. The numbers from this site suggest that it's better to keep writing for people and to make sure that agents can read the same pages.

One reason is that most bot requests don't have a reader behind them. Crawlers made 96% of the AI requests on this site, and more than half of the crawler requests went to blog posts from 2018 or earlier. Crawlers collect whatever is on a site, so writing more for them isn't likely to bring in more readers. AI tools also send few visitors. AI assistants requested 6,092 pages in this period, while AI chat sites sent 213 visits. An AI answer can still spread an idea or mention a site by name, but that value is hard to measure.

Live agents matter more to a blogger, since there's usually a person waiting for the answer. On this site, they made about one request for every four page views from people, and they mostly requested the same pages that people read. Of the 10 pages that live agents requested most, 8 were also among the 30 pages that people viewed most. For example, the post about [Diátaxis](/blog/what-is-diataxis-documentation-framework) had 262 requests from live agents and 212 page views from people. (The page view counts for individual posts in this section leave out Singapore and China, because much of that traffic looks automated.)

A few habits help both agents and people. One is to correct older posts, because agents still use some of them. A [2017 post about Simplified Technical English](/2017/01/25/hyperste-simplified-technical-english-asd-ste100/) had 123 requests from live agents on this site, compared to 31 page views from people. If a post like that has outdated advice, a short update makes the advice less likely to show up in AI answers. It also helps to put the main points in the text of the page, since agents can miss information that's only in an image or a video, or that [loads after a click](/blog/make-documentation-agent-friendly). Finally, AI tools can already explain general topics, so interviews, analysis, and first-hand accounts tend to give them more to cite. That's also the content that [still brings people to this site](/analytics/#what_it_means).

Product documentation is a different case. Coding agents often need the docs to finish a task, so it makes more sense to design those docs with agents in mind. For more on that topic, see [A 2027 roadmap for technical writers](/blog/2027-roadmap-docs-for-agents).

These suggestions come from one site and 30 days of data, so they might not apply to every blog. The question would also be worth another look if live agents start to request about as many pages as people view.

## What websites get back from AI crawlers {#give_back}

It's easy to look at these numbers and see a website as a food source for AI companies. About two dozen AI crawlers copied pages from this site in 30 days, their companies build products from what they collect, and website owners usually aren't asked or paid. From that point of view, it's understandable that AI crawlers can seem like parasites.

Cloudflare measures the exchange with a [crawl-to-refer ratio](https://blog.cloudflare.com/crawlers-click-ai-bots-training/), which compares the pages that a company's crawlers request with the visitors that the company sends back. The following table shows the numbers for this site, along with [Cloudflare's ratios](https://radar.cloudflare.com/ai-insights) for all of the websites on its network in November 2026:

<div class="tableScroll wrapText">
<table class="agentTable">
  <thead>
    <tr><th><b>Company and crawlers</b></th><th><b>Page requests</b></th><th><b>Visits sent</b></th><th><b>Requests per visit, this site</b></th><th><b>Requests per visit, Cloudflare's network</b></th></tr>
  </thead>
  <tbody>
    <tr><td>Meta (meta-webindexer, meta-externalagent)</td><td>106,712</td><td>2</td><td>About 53,000</td><td>Not listed</td></tr>
    <tr><td>Anthropic (ClaudeBot, Claude-SearchBot)</td><td>8,992</td><td>3</td><td>About 3,000</td><td>479</td></tr>
    <tr><td>Perplexity (PerplexityBot)</td><td>11,357</td><td>11</td><td>About 1,000</td><td>4,312</td></tr>
    <tr><td>Microsoft (Bingbot)</td><td>About 20,100</td><td>269</td><td>75</td><td>36</td></tr>
    <tr><td>OpenAI (GPTBot, OAI-SearchBot)</td><td>2,824</td><td>164</td><td>17</td><td>1,492</td></tr>
    <tr><td>Google (Googlebot)</td><td>About 7,200</td><td>4,213</td><td>2</td><td>4</td></tr>
  </tbody>
</table>
</div>

The visits come from Google Analytics, and they leave out most links that people open from an app. Some of the visit counts are also tiny, so those ratios could change a lot from month to month. (Claude, which wrote this report, is made by Anthropic, one of the companies in the table.)

The complaint about AI crawlers has some merit. Regular search engines also copy every page, but they send readers in return, and that was a good reason for websites to welcome them. Googlebot requested about two pages for each visit that Google sent to this site. In contrast, AI crawlers as a group requested about 1,075 pages for each visit from an AI chat site. An AI answer can also take the place of a visit, and [search traffic to this site](/analytics/#ai_impact) has fallen about 90% since 2022, and AI answers are one likely reason. Website owners didn't agree to this exchange in advance, either. Most crawlers collect pages unless the owner tells them not to.

However, the number of requests makes the training part look bigger than it is. About 60% of the AI requests on this site came from crawlers for AI search, which can lead to an answer that cites the page and links to it. Many of the requests are also repeats. Meta's training crawler requested the average page almost seven times in 18 days, although ClaudeBot and GPTBot requested almost every page only once. The pages on this site are plain files, so each request costs very little to answer, although that isn't true for every website. LWN says that scrapers overwhelm some sites with traffic.

Whether the exchange is fair probably depends on what a website is for. A site that earns money from page views loses something when readers get the answer elsewhere. A site that exists to share ideas or build a reputation might gain something when an AI tool repeats those ideas, but there's no good way to measure that, and the answer might not mention the source.

Website owners do have some control. A site's robots.txt file can ask training crawlers to stay away and still allow search crawlers. For example, OpenAI says that a site can [block GPTBot and still allow its search crawler](https://developers.openai.com/api/docs/bots). Cloudflare's [AI Crawl Control](https://developers.cloudflare.com/ai-crawl-control/) can block individual crawlers on any plan, and its [pay per crawl](https://developers.cloudflare.com/ai-crawl-control/features/pay-per-crawl/what-is-pay-per-crawl/) feature, which charges crawlers for access, is in a closed beta. These controls work best with crawlers that give their real name, so they don't help much with the bots that use a browser's name. This site currently allows every crawler.

## How this compares with site analytics {#compare}

The [Site analytics](/analytics/) page uses Google Analytics, and this report uses Cloudflare. Google Analytics counts a page view only when a browser runs its script. Most bots don't run it, so it counts mostly people. Cloudflare counts every request for a page, whether it comes from a person or a bot.

The following table compares the two tools for the 30 days in this report and for the full year:

<div class="tableScroll wrapText">
<table class="agentTable">
  <thead>
    <tr><th><b>Dates in 2026</b></th><th><b>Google Analytics (mostly people)</b></th><th><b>Cloudflare (people and bots)</b></th><th><b>Share from people</b></th></tr>
  </thead>
  <tbody>
    <tr><td>November 27 to December 26</td><td>41,678</td><td>892,243</td><td>About 5%</td></tr>
    <tr><td>January 1 to December 26</td><td>523,374</td><td>8,770,400</td><td>About 6%</td></tr>
  </tbody>
</table>
</div>

In other words, the site gets about 24,400 page requests a day, and about 1,450 of them are from people. The full-year number from Cloudflare is an actual count, not an estimate based on one month. It leaves out Markdown pages, so the real total is somewhat higher. Cloudflare doesn't keep details about who made the requests for the full year, which is why the rest of this report covers only 30 days.

The share from people is an estimate. Some readers block Google Analytics, so the real share could be higher. However, some bots run a full browser and get counted as people, which has the opposite effect (see [2026 without the likely bots](/analytics/#automated_traffic)). As a check, Cloudflare Web Analytics, a separate tool that also depends on a script in the page, counted about 41,000 page views in the same 30 days. Google Analytics counted 41,678, so the two tools mostly match.

These numbers count requests, not visitors. A single crawler can request tens of thousands of pages, while a person views about 1.3 pages per visit. As a result, the site doesn't have 20 times as many bots as readers, even though bots make about 20 times as many requests. For an estimate of the number of bots, see [How many bots visit the site](#how_many_bots).

## How this site compares with others {#is_it_normal}

It's normal for bots to make more page requests than people do. Cloudflare reported that [60% of the requests for HTML pages](https://blog.cloudflare.com/radar-2026-year-in-review/) on its network came from bots in 2026. The share on this site is about 95%, which is higher than most published numbers. Reports from companies that host documentation are also lower:

* [Mintlify](https://www.mintlify.com/state-of-knowledge/2026): 66% agents in August 2026
* [Fern](https://buildwithfern.com/post/state-of-docs): 51.7% agents in September 2026, across 90 sites
* [DeveloperHub](https://developerhub.io/reports/ai-docs-report-2026): 39% AI from July to October 2026

### How the counting method changes the numbers {#counting_methods}

Part of the difference comes from what each report counts. This report counts every bot, including search engines, SEO tools, and scripts. The documentation reports count only AI agents, and each one defines them differently. Fern, for example, counts requests for Markdown pages and llms.txt files, and it leaves out search crawlers. DeveloperHub counts each person once per session instead of once per page.

The following table counts the same 30 days on this site in five different ways:

<div class="tableScroll wrapText">
<table class="agentTable">
  <thead>
    <tr><th><b>What is compared</b></th><th><b>Bots or agents</b></th><th><b>People</b></th><th><b>Share from bots or agents</b></th></tr>
  </thead>
  <tbody>
    <tr><td>All other page requests and Google Analytics page views (this report)</td><td>850,565</td><td>41,678</td><td>95%</td></tr>
    <tr><td>AI crawlers and agents and Google Analytics page views</td><td>238,752</td><td>41,678</td><td>85%</td></tr>
    <tr><td>Markdown requests and Google Analytics page views (similar to Fern's method)</td><td>103,903</td><td>41,678</td><td>71%</td></tr>
    <tr><td>Names that aren't a browser and names that are</td><td>503,307</td><td>388,936</td><td>56%</td></tr>
    <tr><td>Live agents only and Google Analytics page views</td><td>9,830</td><td>41,678</td><td>19%</td></tr>
  </tbody>
</table>
</div>

For example, a report that sorts visitors only by name would show about 56% bots and 44% people for this site, because it would count the bots that use a browser's name as people. As such, it's hard to compare two traffic reports without knowing what each one counts.

### Reasons for the high share {#why_high}

Even with similar methods, the share on this site is higher than the averages. It's still within the range that Fern found, where agents made up less than 10% of the traffic on some sites and more than 90% on others. The following are the most likely reasons:

* The site has a lot of pages, and each one has few readers. From December 9 through December 26, requests went to about 7,400 different addresses, which is more than twice the 3,200 pages in the sitemap. They include 20 years of blog posts, old slide presentations, and documentation for a Jekyll theme. At that rate, each address gets about 120 requests every 30 days, including about 6 page views from people.
* Some crawlers request every page again [every few days](#recrawling). The number of crawler requests depends on the number of pages, not on the number of readers.
* The site has fewer readers than it used to. Page views fell from about 1.5 million in 2022 to 523,374 in 2026. If the site still had as many readers as in 2022, people would make up about 15% of the page requests for the year instead of 6%.
* The site's robots.txt file allows every crawler. A site that blocks some crawlers would have a lower share.

Documentation for a product that people use every day usually has fewer old pages and more readers for each page, so people tend to make up a larger share of its traffic. It also attracts more live agents, because developers use coding agents while they build something with the product.

## Who requests pages {#who_requests}

The user agent label says what program is asking for a page. For example, the label from Chrome includes the word "Chrome," and the label from OpenAI's training crawler includes "GPTBot." The following are three labels from this site's traffic. The first is from Chrome, the second is from OpenAI's training crawler, and the third is from Claude Code:

```
Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36
Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; GPTBot/1.4; +https://openai.com/gptbot)
Claude-User (claude-code/2.1.354; +https://support.anthropic.com/)
```

Many labels start with "Mozilla/5.0" for historical reasons, so the useful part is usually the name in the middle or at the end. Bots that want to be recognized also include a link to a page about the bot.

The following table sorts all page requests by that label, along with Cloudflare's own bot categories. The groups in bold are AI crawlers and agents.

<div class="tableScroll wrapText">
<table class="agentTable">
  <thead>
    <tr><th><b>Group</b></th><th><b>Page requests</b></th><th><b>Share</b></th></tr>
  </thead>
  <tbody>
    <tr><td>Browsers, or <a href="#browser_names">bots using a browser's name</a></td><td>388,936</td><td class="barCell"><span class="agentBar" style="width: 65%" aria-hidden="true"></span>43.6%</td></tr>
    <tr><td><b>AI search crawlers</b> (Meta AI, Apple, Perplexity)</td><td>142,517</td><td class="barCell"><span class="agentBar" style="width: 23.8%" aria-hidden="true"></span>16.0%</td></tr>
    <tr><td>Other scripts and bots</td><td>110,228</td><td class="barCell"><span class="agentBar" style="width: 18.4%" aria-hidden="true"></span>12.4%</td></tr>
    <tr><td><b>AI training crawlers</b> (Meta, Amazon, ClaudeBot, GPTBot)</td><td>86,405</td><td class="barCell"><span class="agentBar" style="width: 14.4%" aria-hidden="true"></span>9.7%</td></tr>
    <tr><td>Search engines (Baidu, Bing, Google)</td><td>84,821</td><td class="barCell"><span class="agentBar" style="width: 14.2%" aria-hidden="true"></span>9.5%</td></tr>
    <tr><td>SEO and marketing tools (Semrush, Ahrefs)</td><td>50,550</td><td class="barCell"><span class="agentBar" style="width: 8.4%" aria-hidden="true"></span>5.7%</td></tr>
    <tr><td>Link previews (Facebook, X, LinkedIn)</td><td>16,569</td><td class="barCell"><span class="agentBar" style="width: 2.8%" aria-hidden="true"></span>1.9%</td></tr>
    <tr><td><b>AI assistants</b> (Claude, ChatGPT, NotebookLM)</td><td>6,092</td><td class="barCell"><span class="agentBar" style="width: 1%" aria-hidden="true"></span>0.7%</td></tr>
    <tr><td><b>Coding agents</b> (Claude Code, OpenCode, Cursor)</td><td>3,738</td><td class="barCell"><span class="agentBar" style="width: 0.6%" aria-hidden="true"></span>0.4%</td></tr>
    <tr><td>Feed readers and podcast apps</td><td>2,387</td><td class="barCell"><span class="agentBar" style="width: 0.4%" aria-hidden="true"></span>0.3%</td></tr>
  </tbody>
</table>
</div>

The nine rows that don't claim to be a browser add up to 503,307 page requests, or 56% of the total. In other words, bots make more than half of the page requests even without counting any of the bots in the first row.

### What each group does {#group_definitions}

* **AI search crawlers** build an index ahead of time, and an AI tool searches that index when it answers a question. For example, PerplexityBot collects pages so that Perplexity can [show and link to websites](https://docs.perplexity.ai/guides/bots) in its answers. By the time someone asks Perplexity a question, PerplexityBot has usually read the pages already. (Perplexity also has a second bot, Perplexity-User, that can open a page while the person waits.)
* **AI training crawlers** collect text that might be used to train AI models.
* **AI assistants** fetch a page while they answer someone's question in a chat window.
* **Coding agents** also fetch pages while someone waits, but they run in a developer's terminal or code editor.
* **Search engines** build the index for regular search results.
* **SEO and marketing tools** collect data about links and rankings, which they sell to website owners.
* **Link previews** fetch a page to show its title and image when someone shares the link.
* **Feed readers and podcast apps** check for new posts and episodes.
* **Other scripts and bots** are everything else that doesn't claim to be a browser, such as research crawlers, link checkers, and custom scripts.

One company can have a bot in several groups. For example, [OpenAI](https://developers.openai.com/api/docs/bots) uses GPTBot for training, OAI-SearchBot for search, and ChatGPT-User for questions from people. [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) uses ClaudeBot, Claude-SearchBot, and Claude-User in the same way. The separate names let a website block one use and allow another.

Cloudflare also checks some bots to confirm who they are, and it calls these "verified bots." For example, a company can publish the internet addresses that its bot uses, and Cloudflare can check that a request came from one of them.

### False names {#fake_names}

Nothing stops a program from sending a false name, so the names in this report can't be trusted completely. The most common case on this site seems to be a bot that sends a browser's name to look like an ordinary reader, which makes it less likely to be blocked. If some of those bots are AI crawlers, the AI share in this report is too low.

Some programs also pretend to be AI tools. They look for security holes in websites and send a trusted name while they do it. DeveloperHub found that [1 in 5 requests](https://developerhub.io/reports/ai-docs-report-2026) that claimed to be from an AI assistant came from a vulnerability scanner in disguise. For the names of AI crawlers, it was nearly 2 in 5. This report counts only pages that loaded, which should leave out most of the scanners, because they usually look for files that don't exist on this site. However, some fake names could still be included in the AI numbers.

## AI crawlers {#ai_crawlers}

The following table shows the 10 crawlers that requested the most pages. The last column shows how often each one received Markdown instead of HTML.

<div class="tableScroll wrapText">
<table class="agentTable">
  <thead>
    <tr><th><b>Crawler</b></th><th><b>Purpose</b></th><th><b>Page requests</b></th><th><b>Markdown</b></th></tr>
  </thead>
  <tbody>
    <tr><td>Meta (meta-webindexer)</td><td>AI search</td><td>58,075</td><td>33%</td></tr>
    <tr><td>Meta (meta-externalagent)</td><td>Training</td><td>48,637</td><td>0%</td></tr>
    <tr><td>Linkup (LinkupBot)</td><td>AI search</td><td>21,845</td><td>0%</td></tr>
    <tr><td>Apple (Applebot)</td><td>AI search</td><td>17,010</td><td>11%</td></tr>
    <tr><td>Keenable (KeenableBot)</td><td>AI search</td><td>15,813</td><td>100%</td></tr>
    <tr><td>Parallel (ShapBot)</td><td>AI search</td><td>12,341</td><td>100%</td></tr>
    <tr><td>Perplexity (PerplexityBot)</td><td>AI search</td><td>11,357</td><td>0%</td></tr>
    <tr><td>Amazon (Amazonbot)</td><td>Training</td><td>10,757</td><td>23%</td></tr>
    <tr><td>Anthropic (ClaudeBot)</td><td>Training</td><td>8,988</td><td>28%</td></tr>
    <tr><td>ByteDance (Bytespider)</td><td>Training</td><td>5,555</td><td>0%</td></tr>
  </tbody>
</table>
</div>

Meta's two crawlers made about 45% of all the AI requests. The larger one is mostly new traffic. The crawler that Meta uses for [Meta AI search results](https://developers.facebook.com/docs/sharing/webmasters/web-crawlers) averaged about 400 page requests a day through December 14, and then about 4,200 a day after that. OpenAI's crawlers were much smaller, with 2,174 requests from GPTBot and 650 from OAI-SearchBot.

Crawler counts don't say much about how popular a page is. For example, Apple's crawler requested the same eight posts from 2014 and 2015 more than 1,200 times each, which adds up to about 64% of its page requests. That's odd behavior, and it isn't clear why it keeps returning to them.

### How often crawlers come back {#recrawling}

Crawlers vary a lot in how often they return to the same page. The following table covers December 9 through December 26 (18 days), when nearly every request was counted. The HTML and Markdown versions of a page count as one page.

<div class="tableScroll wrapText">
<table class="agentTable">
  <thead>
    <tr><th><b>Crawler</b></th><th><b>Purpose</b></th><th><b>Different pages</b></th><th><b>Requests per page</b></th><th><b>Pages requested only once</b></th></tr>
  </thead>
  <tbody>
    <tr><td>Meta (meta-webindexer)</td><td>AI search</td><td>6,355</td><td>8.3</td><td>2%</td></tr>
    <tr><td>Meta (meta-externalagent)</td><td>Training</td><td>3,477</td><td>6.7</td><td>1%</td></tr>
    <tr><td>Linkup (LinkupBot)</td><td>AI search</td><td>2,961</td><td>4.8</td><td>Less than 1%</td></tr>
    <tr><td>Perplexity (PerplexityBot)</td><td>AI search</td><td>2,054</td><td>3.5</td><td>28%</td></tr>
    <tr><td>Google (Googlebot)</td><td>Regular search</td><td>1,958</td><td>2.2</td><td>62%</td></tr>
    <tr><td>Amazon (Amazonbot)</td><td>Training</td><td>2,085</td><td>1.8</td><td>44%</td></tr>
    <tr><td>Anthropic (ClaudeBot)</td><td>Training</td><td>3,306</td><td>1.1</td><td>93%</td></tr>
    <tr><td>OpenAI (GPTBot)</td><td>Training</td><td>1,547</td><td>1.0</td><td>97%</td></tr>
  </tbody>
</table>
</div>

Meta's search crawler came back to the average page about every two days, while ClaudeBot and GPTBot requested almost every page only once. As such, a crawler with a high request count might just be reading the same pages many times.

Two recent studies looked at the same question across many sites. A [December 2026 preprint](https://arxiv.org/abs/2612.02670) measured how long crawlers took to fetch half of their pages again on sites that use a service called Prerender. Meta's training crawler took 6 days, Googlebot took 13, OpenAI's search crawler took 28, ClaudeBot took 46, and GPTBot took 66. Perplexity's crawler took more than 90 days in that study, but it comes back much sooner on this site.

The other study is from [Cloudflare](https://blog.cloudflare.com/crawler-waste-freshness/), which looked at crawlers across its network in November 2026. It found that 32% of their requests were redundant, such as fetching a page that hadn't changed. The share was about a third for search crawlers and 17% for AI training crawlers.

### Why crawlers come back {#why_recrawl}

The most common reason is probably to look for changes. A crawler usually can't tell whether a page has changed without requesting it again. A search crawler has the most reason to do this, because an old copy leads to outdated answers. Popular pages also get more visits. Google says that it crawls [popular pages more often](https://developers.google.com/crawling/docs/crawl-budget) to keep them fresher in its index, but AI companies don't publish as much detail about how they decide.

Some repeat visits look like mistakes. Cloudflare found crawlers that requested the same address again within a minute, and most of those repeats came from a small number of crawlers on a small number of sites. Apple's repeated requests for eight old posts on this site might be a similar problem.

There's a cheaper way to check for changes. A crawler can ask for a page only if it has changed since the last visit, and the site can reply "not modified" (status code 304) without sending the page again. LinkupBot, Googlebot, and Bing's crawler all received some of these replies in this period. Meta's two crawlers didn't receive any, so they apparently downloaded a full copy every time.

## Assistants and coding agents {#live_agents}

The following table lists the agents that usually fetch a page while a person waits for an answer. They're counted by the name in the user agent, such as "Claude-User" or "ChatGPT-User." The counts are small, so treat them as rough numbers.

<div class="tableScroll wrapText">
<table class="agentTable">
  <thead>
    <tr><th><b>Agent</b></th><th><b>Type</b></th><th><b>Page requests</b></th></tr>
  </thead>
  <tbody>
    <tr><td>Claude Code</td><td>Coding agent</td><td>3,556</td></tr>
    <tr><td>Claude (Claude-User)</td><td>Assistant</td><td>1,714</td></tr>
    <tr><td>ChatGPT (ChatGPT-User)</td><td>Assistant</td><td>1,701</td></tr>
    <tr><td>DuckDuckGo (DuckAssistBot)</td><td>Assistant</td><td>1,365</td></tr>
    <tr><td>NotebookLM</td><td>Assistant</td><td>468</td></tr>
    <tr><td>Exa (ExaUser)</td><td>Assistant</td><td>440</td></tr>
    <tr><td>All other assistants</td><td>Assistant</td><td>404</td></tr>
    <tr><td>All other coding agents</td><td>Coding agent</td><td>182</td></tr>
  </tbody>
</table>
</div>

Claude Code's requests came from at least 1,500 different internet addresses in many countries, so they aren't the work of a few heavy users. The number of people could be lower than that, because one person can use several addresses.

A request from a live agent shows that the page was fetched, but not what happened next. These numbers don't show the question that the person asked, how much of the page the agent read, or whether the answer mentioned this site. One question can also lead to several requests, or to none if the tool already has a copy of the page.

The other coding agents are probably undercounted. Some of them don't put their name in the request, and others get content from a search index instead of visiting the page.

## What they read {#what_they_read}

Crawlers go through the whole site, so more than half of their requests go to blog posts from 2018 or earlier. Assistants and coding agents read more of the recent posts and the [API course](/learnapidoc/).

<div class="tableScroll wrapText">
<table class="agentTable">
  <thead>
    <tr><th><b>Section</b></th><th><b>AI search crawlers</b></th><th><b>AI training crawlers</b></th><th><b>Assistants</b></th><th><b>Coding agents</b></th></tr>
  </thead>
  <tbody>
    <tr><td>Blog posts from 2018 or earlier</td><td>61%</td><td>57%</td><td>17%</td><td>20%</td></tr>
    <tr><td>Blog posts from 2019 or later</td><td>14%</td><td>14%</td><td>39%</td><td>45%</td></tr>
    <tr><td>API course</td><td>7%</td><td>5%</td><td>16%</td><td>17%</td></tr>
    <tr><td>AI course</td><td>2%</td><td>2%</td><td>6%</td><td>5%</td></tr>
    <tr><td>Home page and everything else</td><td>15%</td><td>22%</td><td>23%</td><td>13%</td></tr>
  </tbody>
</table>
</div>

The following are the 10 pages that assistants and coding agents requested most, not counting the home page. The counts are small, so the order could easily change from month to month.

1. [What is Diátaxis and should you be using it with your documentation?](/blog/what-is-diataxis-documentation-framework) (262)
1. [API course home page](/learnapidoc/) (145)
1. [A 2027 roadmap for technical writers](/blog/2027-roadmap-docs-for-agents) (141)
1. [Breaking down AI agent traffic](/blog/breaking-down-ai-agent-traffic) (133)
1. [Review of *Nexus*, by Yuval Noah Harari](/blog/review-harari-nexus-scms-and-alien-intelligence) (133)
1. [Orchestrating docs instead of writing them yourself, a podcast with Sarah Deaton](/blog/podcast-deaton-anthropic-tw-automation) (131)
1. [Review of *Co-Intelligence*, by Ethan Mollick](/blog/book-review-co-intelligence-mollick) (125)
1. [Simplified Technical English and HyperSTE](/2017/01/25/hyperste-simplified-technical-english-asd-ste100/) (123)
1. [Building skills to help automate internal authoring workflows](/blog/wtd-australia-2026-building-skills) (104)
1. [Should you put agent-directed notes in your docs?](/blog/agent-directed-notes-in-doc-pages) (104)

## Markdown and llms.txt {#markdown}

Each page on this site also has a Markdown version, which has the text of the page without the menus, styles, and scripts. This makes it much smaller. For example, the post about Diátaxis is about 93 KB as HTML and 23 KB as Markdown. A smaller page takes up less of the limited space that an AI tool has for reading, so more of the page is likely to be read.

A bot can get the Markdown version in two ways:

* **Use the Markdown address.** Adding `.md` to a page's address opens the Markdown version. Each HTML page also includes a link to that address in its code.
* **Ask for Markdown in the request.** Each request can include a line called an `Accept` header, which lists the formats that the program wants. If the list includes Markdown, the normal address returns Markdown instead of HTML.

About a quarter of the AI crawler requests received Markdown, and the rest received HTML. The following are the results for each type of agent:

* Coding agents received Markdown for 98% of their page requests. Claude Code asks for Markdown automatically, so it received Markdown almost every time.
* AI search crawlers received Markdown 36% of the time, and training crawlers 8% of the time.
* AI assistants received Markdown only 1% of the time. In other words, Claude and ChatGPT still read the HTML pages when someone asks about a post in a chat window.

### Why most crawler requests are for HTML {#why_html}

Among the crawlers, only a few of the newer AI search companies ask for Markdown in the request, including Keenable, Parallel, and Exa. The crawlers from Meta, Amazon, Apple, Anthropic, and OpenAI almost never ask for it. When they received Markdown on this site, it was because they requested the `.md` address, which they probably found through the link in the HTML page. Dries Buytaert, who started Drupal, [saw the same thing](https://dri.es/node/6121) on his own site in March 2026.

The companies don't explain why, but there are a few likely reasons. Most websites don't have a Markdown version, so a crawler has to be able to read HTML anyway, and the large companies already have software that pulls the text out of a page. The HTML version also has the menus and links that a crawler uses to find more pages. In addition, a crawler can't assume that the Markdown version says the same thing as the page that people see, so some companies might prefer the version for people.

A smaller page matters more to a coding agent, because the agent reads the page right away and has limited space for it. A crawler can clean up the page later, before anyone uses it.

### Use of llms.txt {#llms_txt}

The [llms.txt](/llms.txt) file is a list of the site's courses and posts for agents. It's generated each time the site is published, so new posts are added automatically. However, the file gets little use. It had 549 requests, and only about 36 of them came from the AI crawlers and agents in this report.

Almost half of the requests for llms.txt and the yearly index files that it links to came from a tool called [docs-ssh](https://github.com/erfianugrah/docs-ssh). It's an open source project that copies about 500 documentation sources, converts them to Markdown, and puts them in one place where coding agents can search them. (The "ssh" part refers to a common way to connect to another computer from the command line, which is how the agents reach the copy.) This site is on the project's list of sources, mainly for the API course, the AI courses, and some blog posts. The tool uses llms.txt to find the pages, and it made about 4,000 page requests in this period.

The project's documentation doesn't mention selling the content or giving it to search companies. Anyone can run a copy, and there's also a free public version. When an agent uses one of these copies, it reads this site's content without visiting the site, so that reading doesn't show up in this report.

## Missing pages {#missing_pages}

Every request gets a status code that shows how it went. A 200 means that the page loaded, a 301 means that it moved to a new address, and a 404 means that there's no page at that address. The rest of this report counts only the requests with a 200, while this section looks at the 404s.

Agents sometimes guess an address that doesn't exist. Claude Code got a "page not found" error on 87 requests, or about 2% of the time. The rate for AI assistants was also about 2%, but some of those requests were for files such as `.env`, which usually means a security scanner is pretending to be an AI assistant. Some of the wrong guesses were close to real pages. For example, agents asked for `/about-me`, `/contact-us`, `/advertise/`, and `/learnapidoc/docapis_rate_limiting.html`. A redirect from the wrong address to the right page fixes this kind of problem.

Training crawlers had many more errors (11,711). Many of those were for old files that aren't on the site anymore.

## Visits from AI chat sites {#referrals}

This section is about people, not agents. When someone clicks a link to this site in a chat website, such as chatgpt.com or claude.ai, Google Analytics usually records which site they came from. This information is called the referrer, and the browser sends it along with the request. AI chat sites sent 213 visits in this period, out of 31,732 total:

* ChatGPT (chatgpt.com): 164
* Gemini (gemini.google.com): 33
* Perplexity (perplexity.ai): 11
* Claude (claude.ai): 3
* Meta AI (meta.ai): 2

These numbers cover only the chat websites. Links opened from a desktop app, a phone app, or a coding agent often don't show where the visit came from, so the real number is probably somewhat higher.

## Where the numbers come from {#method}

The numbers in this report come from four sources. Two of them count people and bots together, and two of them count mostly people:

<div class="tableScroll wrapText">
<table class="agentTable">
  <thead>
    <tr><th><b>Source</b></th><th><b>What it records</b></th><th><b>Who is included</b></th><th><b>Main limits</b></th></tr>
  </thead>
  <tbody>
    <tr><td><b>Cloudflare request data</b> (most of this report)</td><td>Every request that reaches the site, with the user agent, page, and status code</td><td>People and bots, mixed together</td><td>About 31 days of data. Some days are sampled. It doesn't say which requests are from people.</td></tr>
    <tr><td><b>Cloudflare daily totals</b> (the full-year number)</td><td>The number of HTML pages requested each day</td><td>People and bots, mixed together</td><td>About a year of data. It leaves out Markdown pages and doesn't show who made the requests.</td></tr>
    <tr><td><b>Google Analytics</b></td><td>Page views reported by a script that runs in the browser</td><td>Mostly people</td><td>Ad blockers can block it. It includes some bots that run a full browser.</td></tr>
    <tr><td><b>Cloudflare Web Analytics</b> (used only as a check)</td><td>Page views reported by a different script that runs in the browser</td><td>Mostly people</td><td><a href="https://developers.cloudflare.com/web-analytics/faq/">Ad blockers can block it</a>. After 7 days, Cloudflare keeps only about 10% of the data and estimates the rest.</td></tr>
  </tbody>
</table>
</div>

The two kinds of Cloudflare data are easy to confuse. The request data is collected on Cloudflare's servers. Requests to this site pass through those servers on the way to the web server, so agents are always included. Cloudflare Web Analytics is a separate service that works like Google Analytics. It depends on a script in the page, and most agents never run that script, so they don't show up in it.

Claude got the request data through Cloudflare's [GraphQL Analytics API](https://developers.cloudflare.com/analytics/graphql-api/), which is a way for programs to ask for these counts. It asked for one day at a time, broken down by user agent, page, status code, and format (HTML or Markdown). Claude then sorted the user agents into the groups in this report. The Google Analytics numbers came from Google's reporting API for the same dates.

### What the data can't show {#data_limits}

* **Who is a person.** Cloudflare sells a bot score that estimates this for each request, but it isn't part of this site's plan.
* **Why an agent came.** The data doesn't include the question that someone asked or the task that an agent was working on.
* **What happened to the content.** There's no way to see whether a page was used in an answer, cited, or added to training data.
* **Agents that never visit.** Some AI tools answer from an index or a saved copy, so those uses of the content don't appear at all.

### Sampling {#sampling}

For some dates, Cloudflare provides only a sample of the requests and multiplies it to estimate the total. From November 27 through December 8 (12 days), it kept about 1 in 10 requests, so each one it kept counts as 10. From December 9 through December 26 (18 days), nearly every request was counted, so those numbers aren't multiplied.

The details in [Other bots that identify themselves](#other_bots) and [Bots that use a browser's name](#browser_names) were added a day after the rest of the report. By then, Cloudflare no longer had the first few hours of November 27, so those details are rounded and could be slightly low.

### Reliability {#reliability}

Sampling adds an error of about 1% to 2% to the counts for the large groups and about 6% to the count for Claude Code. The counts for single pages and errors could be off by more than that. However, sampling is probably a smaller problem than the following ones:

* **Names can be faked.** For more about this, see [False names](#fake_names). Cloudflare verifies many of the large crawlers, including Meta, Apple, Amazon, and ClaudeBot. It didn't verify PerplexityBot, Bytespider, or Claude Code in this data, so those counts are less certain.
* **Some bots fit in more than one group.** For example, Cloudflare lists Meta's search crawler under link previews, but this report counts it as an AI search crawler because of how Meta describes it.
* **One month might not be typical.** For example, Meta's search crawler became about 10 times more active in the middle of this period.
* **The time zones differ.** Cloudflare's days are in Universal Time and Google Analytics uses Pacific Time, so the two periods are offset by eight hours.

<style>
table thead>tr>th {
  text-align: left;
  text-transform: none;
}

.tableScroll {
  overflow-x: auto;
  margin-bottom: 20px;
}

/* table.scss sets `table-layout: fixed` globally, which makes every column the same width. */
.tableScroll table.agentTable {
  table-layout: auto;
  width: 100%;
}

/* Wrap the user agent examples so that the names stay visible. */
#content pre, #content pre code {
  white-space: pre-wrap;
  overflow-wrap: anywhere;
}

.trafficGraphic {
  border: 1px solid #ddd;
  border-radius: 6px;
  padding: 20px;
  margin: 20px 0 30px;
}

.trafficGraphic table.agentTable {
  table-layout: auto;
  width: 100%;
  margin: 18px 0 12px;
}

.trafficGraphic .trafficTitle {
  margin: 0 0 12px;
}

.trafficGraphic .trafficCaption {
  margin: 0;
  font-size: 0.85em;
  line-height: 1.5;
  color: #666;
}

.trafficSummary {
  display: flex;
  justify-content: space-between;
  margin-bottom: 8px;
}

.trafficSummary .right {
  text-align: right;
}

.trafficBig {
  display: block;
  font-size: 1.7em;
  font-weight: 600;
  line-height: 1.2;
}

.trafficBar {
  display: flex;
  gap: 2px;
  height: 36px;
}

.trafficBar .seg {
  flex-basis: 0;
  min-width: 0;
  border-radius: 4px;
  font-size: 13px;
  font-weight: 600;
  line-height: 36px;
  text-align: center;
  color: #0b0b0b;
}

.trafficBar .seg.ai,
.trafficBar .seg.scripts,
.trafficBar .seg.oldver,
.trafficBar .seg.othersign {
  color: #fff;
}

.swatch {
  display: inline-block;
  width: 12px;
  height: 12px;
  margin-right: 8px;
  border-radius: 3px;
}

/* People are orange. The three bot groups are shades of blue. */
.seg.people, .swatch.people { background: #f47230; }
.seg.ai, .swatch.ai { background: #1757ac; }
.seg.named, .swatch.named { background: #338ced; }
.seg.masked, .swatch.masked { background: #84b9f3; }

/* The second graphic divides the AI requests into groups. */
.seg.search, .swatch.search { background: #00b894; }
.seg.training, .swatch.training { background: #f2a600; }
.seg.assistant, .swatch.assistant { background: #ee7fac; }
.seg.coding, .swatch.coding { background: #6a4ce2; }

/* The third graphic divides the other bots that identify themselves. */
.seg.scripts, .swatch.scripts { background: #a8326e; }
.seg.engines, .swatch.engines { background: #e2a400; }
.seg.seo, .swatch.seo { background: #3f8f3a; }
.seg.previews, .swatch.previews { background: #e0609a; }
.seg.feeds, .swatch.feeds { background: #2f62c9; }

/* The fourth graphic goes from strong evidence of a bot (dark) to weak evidence (light). */
.seg.oldver, .swatch.oldver { background: #4a2a86; }
.seg.othersign, .swatch.othersign { background: #8566c4; }
.seg.nosign, .swatch.nosign { background: #bfaee3; }

.agentTable .barCell {
  width: 45%;
  white-space: nowrap;
}

.agentBar {
  display: inline-block;
  height: 12px;
  min-width: 2px;
  margin-right: 8px;
  background: #257de0;
  border-radius: 0 4px 4px 0;
  vertical-align: middle;
}
</style>
