---
title: "Site analytics for 2026, plus new reports on agent traffic, my newsletter, the podcast, and my courses"
permalink: /blog/site-analytics-2026
date: 2026-12-27
categories:
- blogging
- ai
keywords: site analytics, web traffic, AI impact on websites, search traffic decline, Google Analytics, year-over-year comparison, AI agent traffic, AI crawlers, bot traffic, newsletter metrics, email open rates, podcast metrics, course metrics, walled gardens, future of blogging
rebrandly: https://idbwrtng.com/site-analytics-2026
description: "I updated my site analytics page with the numbers for 2026. You can compare the metrics from 2019 through 2026 to see the effect AI has had on my site. I also added four new reports, which cover agent traffic, my newsletter, the podcast, and my courses. This post summarizes all five and then looks at what's still working and whether the internet is dying. I gathered and analyzed all of this info so that I could figure out my strategy in 2027, given that so much of the internet landscape has changed. In the end, I had to reach back into the reason why I started the blog in the first place."
image: ai-bots-as-messengers-thumb.jpg
---

The following sections break down analytics in all the major areas of my site. I include reports with metrics that I've never even provided before. In part this is because it's now much easier with AI &mdash; Claude can use APIs to reach into Google Analytics, YouTube Studio, Mailjet, and more. I can feed it long PDFs full of numbers and it can quickly crunch through the data like a math champion. I hoped it would steer me in the right direction, revealing what is actually working on my site so that I could double down on it in 2027.

* TOC
{:toc}

## Site analytics {#site_analytics}

The [site analytics](/analytics/) page, which is Google Analytics, so human visits on all my pages, now has the numbers for 2026. The page now covers 2019 through 2026, and you can compare page views, search traffic, reading time, and other metrics from one year to the next. What's nice is the way I show trends from year to year &mdash; you can really see how the numbers decline. :(

Comparing the years shows the effect AI has had on my site. Page views fell from about 1.5 million in 2022 to about 454,000 in 2025, and visits from search engines are down about 90% since 2022. Yep, down 90 freaking percent! AI is a major reason, but it isn't the only one, because search traffic was already falling before ChatGPT came out. Page views went up 15% in 2026, although most of that increase is probably from bots. For more details, see [The impact of AI on website traffic](/analytics/#ai_impact), which also looks at what has happened to other websites.

## Agent traffic {#agent_traffic}

The [agent traffic report](/agent-traffic/) covers the AI agents, crawlers, and other bots that Google Analytics misses. From November 27 through December 26, Cloudflare counted 892,243 page requests on my site, while Google Analytics counted only 41,678 page views. In other words, bots and agents *make about 20 times as many page requests as people do.* Yes, read that again &mdash; for every 20 requests for a page, only 1 is human. Let that stat sink in a bit because more than anything, it influenced why I added the sections below asking whether the internet is dying.

More stats: About 27% of all the requests came from AI tools that identify themselves (identification of non-human agents is a huge challenge and mystery, it turns out), and nearly all of those were crawlers that collect pages for AI search or training. Only about 1% came from tools like Claude Code and ChatGPT that fetch a page when someone asks a question.

Why are there so many bot requests? Remember that a single bot can request dozens of pages. It's not quite like a human who reads on average 1.3 pages per visit. So the request to bot ratio is likely much higher than it is for humans. Also, some bots request pages over and over, almost like they're panicking, which is known as aggressive crawling.

## Newsletter {#newsletter}

The [newsletter stats](/newsletter-stats/) report is the first one I've done for my email newsletter. Mailjet (thank God there's an API for pulling metrics) reports that about 9.6% of subscribers click something in each newsletter. However, to my surprise, about two thirds of those clicks come from security software that companies use to check the links in incoming email. Given that my blog is a professional blog, many people read it at work (and I often lose those readers when they switch jobs).

Without the security scanning software, about 216 people click something in each newsletter, or about 3%. That's a little better than the average in [Brevo's email benchmarks](https://www.brevo.com/blog/email-marketing-benchmarks/). The weaker area is new signups. The list itself is still about 6,800 subscribers, but only 457 people signed up in 2026, compared to 956 in 2023. The report also covers [which posts people click](/newsletter-stats/#top_posts), and the ones about careers and the future of tech writing do best.

## Podcast {#podcast}

The [podcast stats](/podcast-stats/) report shows that more of the podcast's audience is on YouTube than on Apple Podcasts. During the same 60 days, people spent 145 hours on episodes on YouTube and 63 hours on Apple Podcasts. The YouTube audience is also growing. People watched episodes for 1,667 hours in 2026, compared to 810 in 2025. Interviews do much better than book club recordings, and the most popular topic is how the tech writing job is changing. The report also looks at [co-hosted episodes](/podcast-stats/#cohost), which do about as well as the others and have led to a more regular schedule.

## Courses {#courses}

The [course stats](/course-stats/) report covers my API documentation course and my AI courses. The API course had about 1.4 million page views a year from 2019 to 2021, but only about 111,000 in 2026. (That number leaves out China and Singapore, because most of the traffic from there looks like bots.) Even so, the course accounts for 43% of the reading time on the site, and people still buy four or five copies of the [PDF](/learnapidoc/download.html) each month. The [AI courses](/ai/index.html) haven't caught on in the same way, with about 21,000 page views in total. Part of the reason might be that AI is covered all over the internet, while there was much less about API documentation when that course started.

## What's working and what isn't {#whats_working}

Across the five reports, the following are the things that still work:

* **YouTube.** People watched my channel for 2,458 hours in 2026, which is equal to about 62% of the reading time on the whole site.
* **LinkedIn.** Visits from LinkedIn more than doubled, from about 6,300 in 2025 to 14,400 in 2026. The visits are short, though, and they add up to only about 5% of the site's reading time.
* **Book reviews.** People spent 199 hours reading five of my reviews of books about AI. That's a little more than 20 posts and podcast pages about agents and skills combined, and Google still sends most of the visits to four of the five reviews.
* **Returning readers.** They account for 53% of the site's reading time, up from 44% in 2023.

What isn't working is anything that depends on people searching for a quick answer. Tutorials and reference pages have lost most of their readers, and with fewer new people finding the site, fewer people sign up for the newsletter each year. This is the key insight: search is on the way out. So how do people find and consume content without internet searches? In part, the people who did a random search, clicked on my site for whatever content addressed that search, and then bounced off weren't my primary readers anyway.

## Is the internet dying? {#is_the_internet_dying}

If there's one question I keep coming back to, it's this: is the internet dying? I mean, when 95% of the requests for content on my site are coming from bots rather than humans, and search is broken, there's good reason to think that the internet might be dying. 

Here's one way to think about it: The internet isn't dying, but one part of it is. For about 20 years, you could publish something useful and Google would send people to read it. Nick Maggiulli describes how that ended in [The End of an Era](https://ofdollarsanddata.com/the-end-of-an-era/), a look back at 10 years of blogging about personal finance. His traffic from Google fell 86% from January 2025 to November 2026, and he blames AI Overviews. However, he still had 1.7 million page views in 2026, because most of them come from his newsletter and social media. In other words, people still read blogs, but mostly the ones they already know. That means if you haven't already been discovered and incorporated into people's existing sites, feeds, newsletters, or other reading patterns, it's a lot harder to be discovered.

Maggiulli also says that writing used to be "proof of work," and that it isn't anymore, because anyone can generate an article in an instant. That might explain why interviews and book reviews hold up better on this site than tutorials do, since it matters more who's talking. I think content that has a more personal feel to it, with experiences and opinions, feels more meaningful to readers.

## Are AI bots parasites? {#parasites}

If the internet is partly dying, what is killing it? Are AI bots parasites? It can certainly feel that way, and one AI leader has described something close to it. In a recording [reported by The New York Times](https://www.nytimes.com/2026/12/29/science/alexandr-wang-meta-leaked-audio.html), Alexandr Wang, Meta's chief AI officer, said that before he joined the company, he had a "sinking feeling" that the largest AI companies would become a "siphon" that "slowly hollowed out the entirety of human society and economy, kind of like slurping a bone marrow." (Wang has since [apologized for his language](https://www.foxbusiness.com/technology/meta-ai-chief-apologizes-dumb-wrong-language-after-leaked-audio-surfaces) and said the excerpts were taken out of context.) Even so, my god, slurping bone marrow? What an image. Here's how that view sort of plays out:

<figure><a href="{{site.media}}/ai-bots-as-parasites.jpg"><img src="{{site.media}}/ai-bots-as-parasites.jpg" alt="Illustration of a gaunt figure lying in a coffin labeled I'd Rather Be Writing, while leeches and ticks labeled ClaudeBot, GPTBot, PerplexityBot, and other bots feed on it" /></a><figcaption>AI bots as parasites</figcaption></figure>

Note that Wang was describing what he thought would happen, not a goal. However, the numbers on this site look a lot like a siphon. In 30 days, Meta's AI crawlers requested 106,712 pages from this site and sent two visits, and Anthropic's requested 8,992 pages and sent three. In contrast, Google's crawler requested about two pages for each visit it sent. For more on this, see [What websites get back from AI crawlers](/agent-traffic/#give_back).

{% include ads.html %}

## Would blocking AI help? {#blocking_ai}

In looking at areas that are succeeding, I had a thought: maybe the walled gardens that keep AI out are where the internet is thriving? It's tempting to think that LinkedIn and YouTube are doing well because they keep AI out, but that's only partly true. LinkedIn's [rules for bots](https://www.linkedin.com/robots.txt) turn away crawlers that collect training data, but they let in OpenAI's search crawler. YouTube's [rules](https://www.youtube.com/robots.txt) don't mention AI crawlers at all. In one study, both sites were among the [three that AI tools cite most](https://docs.peec.ai/research/most-cited-domains-in-ai-search). Their bigger advantage is probably that people have accounts there and come back every day.

Although I participate in both LinkedIn and YouTube a lot, I have mixed feelings about any site that runs on an algorithm, because I have little control over what I see. If I start watching a lot of videos about one topic on YouTube, it tends to show me more of the same. On LinkedIn, I feel like it's an endless stream of mostly people I don't know, with little understanding of why I'm seeing the posts I do.

Putting a walled garden on my blog wouldn't bring readers back to my site. A [study of news publishers](https://arxiv.org/abs/2512.24968) found that the large ones that blocked AI bots ended up with less traffic than if they hadn't. Agents can seem like the cars that ruined so many cities. (Read a book like Jeff Speck's *Walkable City*, and the core premise is that too many cars ruin cities, more or less.) But for a small site, AI functions more like a highway that goes around the town. Closing Main Street to cars (the walled garden) doesn't help much when people have stopped driving through. Entire towns fell off the map when train tracks or highways routed around them. 

Case in point, I just got back from a brief Christmas vacation in Leavenworth, Washington. It turns out Leavenworth was booming in the early 1900s until the 1920s, when the railroad moved its operations to Wenatchee and rerouted the tracks around the town (a safer, easier route). Then Leavenworth, once a thriving timber town, collapsed. They brilliantly reinvented it in the 1960s by making it into a fictionalized Bavarian town. Okay, enough of a tangent there, but you get my point. If search (the internet highway) no longer routes to your city (your site), your city (site) may collapse. The only path to fix it is reinvention as a Bavarian town. :)

## Why I blog {#why_blog}

Most complaints about losing traffic are about losing revenue and readers. This got me thinking more deeply ... why did I first start blogging? What was the reason, back in 2006? If you reread my first post, [Why this blog, separate from the Suncoast Blog?](/2006/06/01/why-this-blog-separate-from-the-suncoast-blog/), here's what I wrote:

> But blogging is all about the personal voice, and this is where it gets problematic on the group blog. Personal voices include personal thoughts, ideas, narratives, etc. People feel uncomfortable posting these on other people's sites, even if they belong to the same overall group.
> 
> I realized this while reading the STC Atlanta president's blog, which is something I visit every once in a while. I enjoy the personal narrative quality to her blog. I thought, hey, I want to create a blog like that. 

In other words, I wanted a space for my personal voice. This is why I blog: I like to write. I like to give expression to my personal voice. I like thinking through situations, telling stories, challenging my own thoughts and experiences, etc. In short, it's a space for me to write, and to be personal and real and transparent. To be me, apart from a group.

I have an MFA in literary nonfiction, which I got back in 2003, and this site gives me a place to write. When I write a personal essay myself, it feels good. Sometimes I read an essay over and think, "damn, I'm good." Sometimes writing it changes how I see something. That's the best experience &mdash; the mere act of sitting down and thinking through something changes how I feel about it. Given this motivation, then whether or not Google sends me traffic doesn't matter a whole lot. Yes, I like to have readers. But even if my readers could fit around a dinner table and have a good conversation with me, that would be enough.

Revenue isn't the main point, either. The ads and the PDF are the only things here that have ever made money, and they bring in a small fraction of what I earn as a technical writer. The real paycheck is professional reputation, or branding. I wouldn't have gotten my current job without this blog, and the same goes for the jobs before it. Honestly, doors have opened for me like you wouldn't believe because of this blog. I'm not frequently on the job market, but when I am, people know me through this blog. (And if they don't, then it's a totally different experience!)

Maggiulli, the finance blogger who called it the end of an era, says his blog helped him land his job, too. The API course is a good example of how this worked out for me. The [PDF](/blog/turning-web-content-into-pdf-to-sell) earns very little, but the course is a big part of why people associate me with API documentation. The API documentation course has reached so many people &mdash; last time I was at the WTD Conference in Portland, I swear more than a dozen people told me they knew me through my API course. Sadly, that course is very much a pre-AI asset. If I were writing a new one today, it would be 90% different.

For any strategy in 2027, the question about ROI touches on two aspects: do you enjoy writing? And will that writing give you a professional reputation that's helpful? Will it brand you as an expert in something that turns out to be useful? If so, then the effort is likely worth it. I got lucky that I like to write, and this same activity reinforces my professional reputation in the job market. The activities reinforce each other in a virtuous spiral. The real threat of AI is that it reduces my own impetus to write.

In some ways, the blog is becoming its own safe haven from other AI spaces. Much of my writing at work involves directing AI (*AI, write this, do that, address these comments,* etc.). Now the blog is the one space left where I still have space for my voice, and a reason to write my own sentences. I still use AI in my writing, including summarizing statistics here and cleaning up language, but I want the posts overall to still reflect my own expression.

## Are AI bots messengers? {#messengers}

I feel I should address a counterargument. I've argued that revenue isn't as important as branding. But Tom, if no one reads your site, then you don't build any professional reputation from the effort, right? You have to be read for this to work, and to be read, that internet highway needs to go right through your site, right?

Yes, however, there is a counterargument to be made here. Instead of seeing the agents, bots, and other AI siphons as leeches and parasites sucking all the creative marrow from me, they could also be viewed as a means of mass syndication. These agents and bots are grabbing my content and lifting it high and wide for people to consume. Yes, people aren't clicking the citation links and viewing my site. But more often than is comfortable, when I search with AI, I see my site among the sources. Look for that orange square, which has been my branding since day one. I'm there, influencing the outputs in a significant way. If I try to view the situation like the following image depicts, it helps me embrace a more optimistic attitude (even if a bit naive):

<figure><a href="{{site.media}}/ai-bots-as-messengers.jpg"><img src="{{site.media}}/ai-bots-as-messengers.jpg" alt="Illustration of robots labeled GPTBot, ClaudeBot, PerplexityBot, and others carrying pages from a building labeled I'd Rather Be Writing and sending them out across a world map" /></a><figcaption>AI bots as messengers</figcaption></figure>

## What this means for 2027 {#plans_2027}

Okay, coming back to the purpose of this post. Given all these forays into metrics across my site, what works and what doesn't?

Overall, I should stick to what I love: writing personal essays. Let everything else shape around that. I still plan to post on LinkedIn, as it's the only social media platform I can stand. And I'll try to balance the personal with the professional, as this is the only way my content can stand apart from AI-generated blah, while also fulfilling my desire for personal voice.

I'll also keep recording podcasts and publishing them on YouTube. I'm an intensely audio-oriented person, and I consume multiple hours of audio on any typical day. So it's a medium I enjoy, even if it's not a medium I'm a natural in. 
