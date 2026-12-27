---
title: Agent traffic report
permalink: /agent-traffic/
type: page
last-modified: 2026-12-27
---

This page reports how AI agents, crawlers, and other bots use this site. The numbers come from Cloudflare, which handles the requests to the site, and they cover 30 days, from November 27 through December 26, 2026. For details about the tools and their limits, see [Where the numbers come from](#method).

{{site.data.alerts.note}}There are two traffic reports for this site. This page covers all requests, and most of them come from bots. The <a href="/analytics/">Site analytics</a> page uses Google Analytics and covers mostly human readers. For how the two sets of numbers fit together, see <a href="#compare">How this compares with site analytics</a>.{{site.data.alerts.end}}

In this report, a "page request" is a request for a page that loaded successfully as HTML or Markdown. The counts leave out images, scripts, feeds, redirects, and errors.

* TOC
{:toc}

## Main findings {#findings}

Cloudflare records every page request, so people, AI agents, and other bots are mixed together in its numbers. To measure the agents, this report first takes out the people and then sorts the rest. The following graphic shows an estimate of the split:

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
      <tr><td><span class="swatch ai" aria-hidden="true"></span>AI crawlers, assistants, and coding agents</td><td>238,752</td><td>26.8%</td></tr>
      <tr><td><span class="swatch named" aria-hidden="true"></span>Other bots that identify themselves (search engines, SEO tools, scripts)</td><td>264,555</td><td>29.7%</td></tr>
      <tr><td><span class="swatch masked" aria-hidden="true"></span>Probably bots using a browser's name</td><td>347,258</td><td>38.9%</td></tr>
    </tbody>
  </table>
  <p class="trafficCaption">The number for people is the page view count from Google Analytics. The other numbers come from Cloudflare. The last group is an estimate, and it also includes some people who block Google Analytics.</p>
</div>

### Are people mixed in with the agents? {#people_and_agents}

Yes. Cloudflare records every page request, and it doesn't say which ones come from people (at least not on my plan). To measure the agents, this report has to take the people out first. The number for people comes from Google Analytics, which counted 41,678 page views in the same 30 days. That's about 5% of the 892,243 page requests, so this report treats the other 95% as bots and agents.

### What the AI requests are made of {#ai_requests}

The next graphic shows only the 238,752 requests from AI crawlers, assistants, and coding agents, which is the dark blue part of the first graphic:

<div class="trafficGraphic">
  <p class="trafficTitle"><b>AI requests only: 238,752</b> (November 27 through December 26, 2026)</p>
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

The following points explain the two graphics:

* **AI made about 27% of all page requests.** That's 238,752 of 892,243. The other 73% came from the following groups:
  * Likely bots using a browser's name: 347,258
  * Other bots that identify themselves, such as search engines and SEO tools: 264,555
  * People: 41,678
* **The names aren't always true.** Bots choose the name they send, so many of them claim to be a browser when they aren't. Some of those could be AI agents, which would make the AI share higher than 27%. For more about this, see [Can you trust the names?](#fake_names)
* **Crawlers made about 96% of the AI requests.** They made 228,922 of the 238,752 AI requests. Live agents made the other 9,830.
* **Claude made about 54% of the live agent requests.** That's 5,270 of 9,830, mostly through Claude Code. This is close to what Cloudflare found across its network, where [Claude averaged 50% of AI agent requests](https://blog.cloudflare.com/radar-2026-year-in-review/) in the last quarter of 2026.

The mix looks different on sites that host developer docs. For example, DeveloperHub's [AI Docs Report for 2026](https://developerhub.io/reports/ai-docs-report-2026) found that crawlers were 30% of readers and live assistants were 9%. On this site, crawlers were about 26% and live agents were about 1%. The two reports don't count traffic the same way, but the gap isn't surprising. This site is mostly blog posts and courses, so people probably have fewer reasons to send a coding agent here while they build something.

## Should I write more for bots? {#write_for_bots}

Probably not, if writing for bots means publishing separate content for them. These numbers suggest that it's better to keep writing for people and to make sure that agents can read the same pages. There are three main reasons:

* **Most bot requests don't have a reader behind them.** Crawlers made 228,922 of the 238,752 AI requests (96%), and more than half of the crawler requests went to blog posts from 2018 or earlier. Crawlers collect whatever is on the site, so writing more for them probably wouldn't bring in more readers.
* **Live agents mostly request the same pages that people read.** Of the 10 pages that live agents requested most, 8 were also among the 30 pages that people viewed most. For example, the post about [Diátaxis](/blog/what-is-diataxis-documentation-framework) had 262 requests from live agents and 212 page views from people. (The page view counts for individual posts in this section leave out Singapore and China, because much of that traffic looks automated.)
* **AI tools send few people to the site.** AI assistants requested 6,092 pages in this period, while AI chat sites sent 211 visits. An AI answer can still spread an idea or mention the site by name, but it doesn't lead to many readers or newsletter subscribers.

However, live agents are worth some effort. They made about one request for every four page views from people, and there's usually a person waiting for the answer. The following changes would help both agents and people:

* **Keep older posts accurate.** Agents still use some of them. For example, a [2017 post about Simplified Technical English](/2017/01/25/hyperste-simplified-technical-english-asd-ste100/) had 123 requests from live agents, compared to 31 page views from people. If a post has outdated advice, a short update makes that advice less likely to show up in AI answers.
* **Put the main points in the text of the page.** Agents can miss information that's only in an image or a video, or that [loads after a click](/blog/make-documentation-agent-friendly).
* **Write more from experience.** AI tools can already explain general topics. Interviews, analysis, and first-hand accounts give them something new to cite, and that's also the content that [still brings people to the site](/analytics/#what_it_means).

The answer is different for product documentation. Coding agents often need the docs to finish a task, so it makes more sense to design those docs with agents in mind. For more on that topic, see [A 2027 roadmap for technical writers](/blog/2027-roadmap-docs-for-agents).

This recommendation is based on only 30 days of data. If live agents start to request about as many pages as people view, it would be worth looking at the question again.

## How this compares with site analytics {#compare}

The [Site analytics](/analytics/) page uses Google Analytics, and this report uses Cloudflare. The difference is in what each tool counts:

* **Google Analytics** counts a page view only when a browser runs its JavaScript. Most bots don't run it, so it counts mostly people.
* **Cloudflare** counts the request for the page, whether it comes from a person or a bot.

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

The share from people is an estimate. Some readers block Google Analytics, which would make the share higher. Some bots run a full browser and get counted as people, which would make it lower (see [2026 without the likely bots](/analytics/#automated_traffic)). As a check, Cloudflare Web Analytics, a separate tool that also depends on JavaScript, counted about 41,000 page views in the same 30 days. That's close to the 41,678 from Google Analytics.

These numbers count requests, not visitors. A single crawler can request tens of thousands of pages, while a person views about 1.3 pages per visit. Bots make about 20 times as many requests as people do, but that doesn't mean there are 20 times as many bots as readers.

## Is this site an outlier? {#is_it_normal}

Partly. It's normal for bots to make more page requests than people do, but the share on this site is higher than most published numbers. Cloudflare reported that [60% of the requests for HTML pages](https://blog.cloudflare.com/radar-2026-year-in-review/) on its network came from bots in 2026, compared to about 95% here. Reports from companies that host documentation are also lower:

* [Mintlify](https://www.mintlify.com/state-of-knowledge/2026): 66% agents in August 2026
* [Fern](https://buildwithfern.com/post/state-of-docs): 51.7% agents in September 2026, across 90 sites
* [DeveloperHub](https://developerhub.io/reports/ai-docs-report-2026): 39% AI from July to October 2026

### The counting method changes the answer {#counting_methods}

Part of the difference comes from what each report counts. This report counts every bot, including search engines, SEO tools, and scripts. The documentation reports count only AI agents, and each one defines them differently. Fern, for example, counts requests for Markdown pages and llms.txt files, and it leaves out search crawlers. DeveloperHub counts each person once per session instead of once per page.

The following table shows how much the answer changes when the same 30 days on this site are counted in different ways:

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

All of these numbers describe the same traffic. A report that sorts visitors only by name would show a split of about 56% to 44% for this site, because the bots that use a browser's name would be counted as people. As a result, two traffic reports can't be compared until you know what each one counts.

### Why the share is still high {#why_high}

Even with similar methods, the share on this site is higher than the averages. However, it isn't outside the normal range. Fern found that agents made up less than 10% of the traffic on some of its sites and more than 90% on others. The following are the most likely reasons for the high share here:

* **There are a lot of pages and not many readers for each one.** From December 9 through December 26, requests went to about 7,400 different addresses, which is more than twice the 3,200 pages in the sitemap. They include 20 years of blog posts, old slide presentations, and documentation for a Jekyll theme. At that rate, each address gets about 120 requests every 30 days, but only about 6 page views from people.
* **Crawlers come back often.** The number of crawler requests depends on the number of pages, not on the number of readers. Some crawlers request every page again [every few days](#recrawling).
* **There are fewer readers than before.** Page views fell from about 1.5 million in 2022 to 523,374 in 2026. With the same bot traffic and as many readers as in 2022, people would make up about 15% of the page requests for the year instead of 6%.
* **Nothing is blocked.** The site's robots.txt file allows every crawler. A site that blocks some crawlers would have a lower share.

Documentation for a product that people use every day is a different situation. It usually has fewer old pages and more readers for each page, so people probably make up a larger share of its traffic. It also attracts more live agents, because developers use coding agents while they build something with the product.

## Who requests pages {#who_requests}

Each request includes a short label called a user agent, which says what program is asking for the page. For example, the label from Chrome includes the word "Chrome," and the label from OpenAI's training crawler includes "GPTBot." The following are three labels from this site's traffic. The first is from Chrome, the second is from OpenAI's training crawler, and the third is from Claude Code:

```
Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/160.0.0.0 Safari/537.36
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
    <tr><td>Browsers, or bots using a browser's name (<a href="#browser_names">explained below</a>)</td><td>388,936</td><td class="barCell"><span class="agentBar" style="width: 65%" aria-hidden="true"></span>43.6%</td></tr>
    <tr><td><b>AI search crawlers</b> (Meta AI, Apple, Perplexity)</td><td>142,517</td><td class="barCell"><span class="agentBar" style="width: 23.8%" aria-hidden="true"></span>16.0%</td></tr>
    <tr><td>Other scripts and bots</td><td>110,228</td><td class="barCell"><span class="agentBar" style="width: 18.4%" aria-hidden="true"></span>12.4%</td></tr>
    <tr><td><b>AI training crawlers</b> (Meta, Amazon, ClaudeBot, GPTBot)</td><td>86,405</td><td class="barCell"><span class="agentBar" style="width: 14.4%" aria-hidden="true"></span>9.7%</td></tr>
    <tr><td>Search engines (Google, Bing, Baidu)</td><td>84,821</td><td class="barCell"><span class="agentBar" style="width: 14.2%" aria-hidden="true"></span>9.5%</td></tr>
    <tr><td>SEO and marketing tools (Semrush, Ahrefs)</td><td>50,550</td><td class="barCell"><span class="agentBar" style="width: 8.4%" aria-hidden="true"></span>5.7%</td></tr>
    <tr><td>Link previews (Facebook, X, LinkedIn)</td><td>16,569</td><td class="barCell"><span class="agentBar" style="width: 2.8%" aria-hidden="true"></span>1.9%</td></tr>
    <tr><td><b>AI assistants</b> (Claude, ChatGPT, NotebookLM)</td><td>6,092</td><td class="barCell"><span class="agentBar" style="width: 1%" aria-hidden="true"></span>0.7%</td></tr>
    <tr><td><b>Coding agents</b> (Claude Code, OpenCode, Cursor)</td><td>3,738</td><td class="barCell"><span class="agentBar" style="width: 0.6%" aria-hidden="true"></span>0.4%</td></tr>
    <tr><td>Feed readers and podcast apps</td><td>2,387</td><td class="barCell"><span class="agentBar" style="width: 0.4%" aria-hidden="true"></span>0.3%</td></tr>
  </tbody>
</table>
</div>

### What each group does {#group_definitions}

* **AI search crawlers** build an index that an AI tool searches when it answers a question. They work ahead of time, so nobody is waiting for the page.
* **AI training crawlers** collect text that might be used to train AI models.
* **AI assistants** fetch a page while they answer someone's question in a chat window.
* **Coding agents** also fetch pages while someone waits, but they run in a developer's terminal or code editor.
* **Search engines** build the index for regular search results.
* **SEO and marketing tools** collect data about links and rankings, which they sell to website owners.
* **Link previews** fetch a page to show its title and image when someone shares the link.
* **Feed readers and podcast apps** check for new posts and episodes.
* **Other scripts and bots** are everything else that doesn't claim to be a browser, such as monitoring tools and custom scripts.

One company can have a bot in several groups. For example, [OpenAI](https://platform.openai.com/docs/bots) uses GPTBot for training, OAI-SearchBot for search, and ChatGPT-User for questions from people. [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) uses ClaudeBot, Claude-SearchBot, and Claude-User in the same way. The separate names let a website block one use and allow another. For example, a site can block GPTBot and still appear in ChatGPT's search results.

Cloudflare also checks some bots to confirm who they are, and it calls these "verified bots." For example, a company can publish the internet addresses that its bot uses, and Cloudflare can check that a request came from one of them.

### Browsers, or bots using a browser's name {#browser_names}

Programs write their own user agent labels, so a bot can send the same label that Chrome or Safari sends. As a result, the first row in the table (388,936 page requests) mixes two kinds of visitors:

* **People using a browser.** Google Analytics recorded 41,678 page views in the same 30 days, which is about 11% of this row. For more about these readers, see [Site analytics](/analytics/).
* **Bots that use a browser's name.** Most of the other 347,000 requests are probably scripts. Some could be AI agents, and some are people who block Google Analytics, but this data doesn't provide a reliable way to separate them.

One way to test this is to look at what else each visitor downloads. A real browser also downloads the files that control a page's style, while a simple script usually takes only the page. From December 9 through December 26, about 69% of the page requests with a browser's name came from labels that rarely or never downloaded the style files. For example, visitors that called themselves Chrome 131 on Windows requested 12,417 pages but downloaded style files only 18 times. That version of Chrome is also about two years old.

This test doesn't catch every bot, because some bots run a full browser and download everything. As a result, 69% is probably the low end.

The other nine rows are programs that don't claim to be an ordinary browser. They add up to 503,307 page requests, or 56% of the total. In other words, bots make more than half of the page requests even without counting any of the bots in the first row.

### Can you trust the names? {#fake_names}

Not completely. Nothing stops a program from sending a false name, and it happens in two ways:

* **Bots pretend to be people.** They send a browser's name so that they look like ordinary readers and are less likely to be blocked. This is probably the most common case on this site.
* **Scanners pretend to be AI tools.** Some programs look for security holes in websites and send a trusted name while they do it. DeveloperHub found that [1 in 5 requests](https://developerhub.io/reports/ai-docs-report-2026) that claimed to be from an AI assistant were from a vulnerability scanner in disguise. For the names of AI crawlers, it was nearly 2 in 5.

The first case makes the AI share in this report too low, and the second case makes it too high. This report counts only pages that loaded, which probably leaves out most of the scanners, because they usually look for files that don't exist on this site. Even so, some fake names could be included in the AI numbers.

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

Crawler counts don't say much about how popular a page is. For example, Apple's crawler requested the same eight posts from 2014 and 2015 more than 1,200 times each, which adds up to about 64% of its page requests. It isn't clear why it keeps returning to them.

### How often crawlers come back {#recrawling}

Crawlers differ a lot in how often they return to the same page. The following table covers December 9 through December 26 (18 days), when nearly every request was counted. The HTML and Markdown versions of a page count as one page.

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

Meta's search crawler came back to the average page about every two days. In contrast, ClaudeBot and GPTBot requested almost every page once and moved on. This means that a crawler with a high request count isn't necessarily reading more of the site. It might be reading the same pages many times.

Two recent studies looked at the same question across many sites:

* **Time between visits.** A [December 2026 preprint](https://arxiv.org/abs/2612.02670) measured how long crawlers took to fetch half of their pages again on sites that use Prerender. Meta's training crawler took 6 days, Googlebot took 13, OpenAI's search crawler took 28, ClaudeBot took 46, and GPTBot took 66. Perplexity's crawler took more than 90 days in that study, but it comes back much sooner on this site.
* **Repeat visits that find nothing new.** [Cloudflare](https://blog.cloudflare.com/crawler-waste-freshness/) studied crawlers across its network in November 2026 and found that 32% of their requests were redundant, such as fetching a page that hadn't changed. The share was about a third for search crawlers and 17% for AI training crawlers.

### Why crawlers come back {#why_recrawl}

There are a few reasons for a crawler to request a page it already has:

* **To look for changes.** A crawler usually can't tell whether a page has changed without requesting it again. A search crawler has the most reason to do this, because an old copy leads to outdated answers. A training crawler mostly needs to collect a page once.
* **Because the page is popular.** Google says that it crawls [popular pages more often](https://developers.google.com/crawling/docs/crawl-budget) to keep them fresher in its index. AI companies don't publish as much detail about how they decide.
* **Because something is stuck.** Cloudflare found crawlers that requested the same address again within a minute, and most of those repeats came from a small number of crawlers on a small number of sites. Apple's repeated requests for eight old posts on this site might be a similar problem.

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

Claude Code's requests came from at least 1,500 different internet addresses in many countries, so they aren't the work of a few heavy users. An address isn't the same as a person, though, because one person can use several addresses.

A request from a live agent shows that the page was fetched, but not what happened next. These numbers don't show the question that the person asked, how much of the page the agent read, or whether the answer mentioned this site. One question can also lead to several requests, or to none if the tool already has a copy of the page.

The other coding agents are probably undercounted. Some of them don't put their name in the request, and others get content from a search index instead of visiting the page.

## What they read {#what_they_read}

Crawlers and live agents read different parts of the site. Crawlers go through everything, so more than half of their requests go to blog posts from 2018 or earlier. Assistants and coding agents read more of the recent posts and the [API course](/learnapidoc/).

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

An agent gets the Markdown version in one of two ways, either by adding `.md` to the page's address or by asking for Markdown in the request. (Each request can include a line called an `Accept` header, which lists the formats that the program wants.) Both methods worked in tests of a blog post and a course page on December 27.

Most crawlers do neither of these things. They request the normal address, so they get the normal HTML page. The HTML pages include a link to the Markdown version, but it's up to each crawler to follow it. The following are the results for each type of agent:

* Coding agents received Markdown for 98% of their page requests. Claude Code asks for Markdown automatically, so it received Markdown almost every time.
* AI search crawlers received Markdown 36% of the time, and training crawlers 8% of the time.
* AI assistants received Markdown only 1% of the time. In other words, Claude and ChatGPT still read the HTML pages when someone asks about a post in a chat window.

The [llms.txt](/llms.txt) file is a list of the site's courses and posts for agents. It's generated each time the site is published, so new posts are added automatically.

However, the file gets little use. It had 549 requests, and only about 36 of them came from the AI crawlers and agents in this report. A tool called [docs-ssh](https://github.com/erfianugrah/docs-ssh), which copies documentation sites so that coding agents can search them, made almost half of the requests for llms.txt and the yearly index files it links to.

## Missing pages {#missing_pages}

Every request gets a status code that shows how it went. A 200 means that the page loaded, a 301 means that it moved to a new address, and a 404 means that there's no page at that address. The rest of this report counts only the requests with a 200, while this section looks at the 404s.

Agents sometimes guess an address that doesn't exist. Claude Code got a "page not found" error on 87 requests, or about 2% of the time. The rate for AI assistants was also about 2%, but some of those requests were for files such as `.env`, which usually means a security scanner is pretending to be an AI assistant.

Some of the wrong guesses were close to real pages. For example, agents asked for `/about-me`, `/contact-us`, `/advertise/`, and `/learnapidoc/docapis_rate_limiting.html`. After this review, 50 redirects were added so that many of these addresses lead to the right page.

Training crawlers had many more errors (11,711). Many of those were for old files that aren't on the site anymore, so they don't have redirects.

## Visits from AI chat sites {#referrals}

This section is about people, not agents. When someone clicks a link to this site in a chat website, such as chatgpt.com or claude.ai, Google Analytics usually records which site they came from. This information is called the referrer, and the browser sends it along with the request. AI chat sites sent 211 visits in this period, out of 31,732 total:

* ChatGPT (chatgpt.com): 164
* Gemini (gemini.google.com): 33
* Perplexity (perplexity.ai): 11
* Claude (claude.ai): 3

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

* **Who is a person.** Cloudflare sells a bot score that estimates this for each request, but it isn't part of my plan.
* **Why an agent came.** The data doesn't include the question that someone asked or the task that an agent was working on.
* **What happened to the content.** There's no way to see whether a page was used in an answer, cited, or added to training data.
* **Agents that never visit.** Some AI tools answer from an index or a saved copy, so those uses of the content don't appear at all.

### Sampling {#sampling}

For some dates, Cloudflare provides only a sample of the requests and multiplies it to estimate the total. This affected 12 of the 30 days:

* **November 27 through December 8 (12 days).** Cloudflare kept about 1 in 10 requests, so each one it kept counts as 10.
* **December 9 through December 26 (18 days).** Nearly every request was counted, so these numbers aren't multiplied.

### Reliability {#reliability}

The large numbers are fairly reliable, and the small ones are rougher. Sampling adds an error of about 1% to 2% for the large groups and about 6% for Claude Code. The counts for single pages and errors could be off by more than that.

The bigger uncertainty is who made each request:

* **Names can be faked.** For more about this, see [Can you trust the names?](#fake_names) Cloudflare verifies many of the large crawlers, including Meta, Apple, Amazon, and ClaudeBot. It didn't verify PerplexityBot, Bytespider, or Claude Code in this data, so those counts are less certain.
* **Some bots fit in more than one group.** For example, Cloudflare lists Meta's search crawler under link previews, but this report counts it as an AI search crawler because of how Meta describes it.
* **Requests aren't people.** One question to an agent can lead to several page requests.
* **One month might not be typical.** For example, Meta's search crawler became about 10 times more active in the middle of this period.
* **The time zones differ.** Cloudflare's days are in Universal Time and Google Analytics uses Pacific Time, so the two periods are offset by eight hours.

This report was generated by AI. Claude pulled the numbers using its Cloudflare and Google Analytics connectors and wrote the text.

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

.trafficBar .seg.ai {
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
