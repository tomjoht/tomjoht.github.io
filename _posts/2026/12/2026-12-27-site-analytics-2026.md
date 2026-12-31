---
title: "The internet is dying, but there's a way to save it -- reflections on my comprehensive site analytics for 2026"
permalink: /blog/site-analytics-2026
date: 2026-12-30
categories:
- blogging
- ai
keywords: site analytics, web traffic, AI impact on websites, search traffic decline, Google Analytics, year-over-year comparison, AI agent traffic, AI crawlers, bot traffic, newsletter metrics, email open rates, podcast metrics, course metrics, walled gardens, future of blogging
rebrandly: https://idbwrtng.com/site-analytics-2026
description: "As we head into 2027, the one question I've been wondering is whether the internet is dead. And if not fully dead, what part is alive and still salvageable? Then, how can I double down on that part in 2027? To think through this problem, I updated my site analytics page with the numbers for 2026. I also added four new reports in addition to the Google Analytics data: agent traffic, my newsletter, the podcast, and my courses. My answer is to recreate the internet as a figurative Bavarian town, and by this I mean to bring out those characteristics that AI cannot provide - the personal voice."
image: ai-bots-as-messengers-thumb.jpg
---

## Starting with analytics

Before we can get into the more interesting questions, we have to start with data. (If this part bores you, skip down to [Is the internet dying?](#is_the_internet_dying).) The following sections break down analytics in all the major areas of my site. I include reports with metrics that I've never even provided before. In part this is because it's now much easier with AI &mdash; Claude can use APIs to reach into Google Analytics, YouTube Studio, Mailjet, and more. I can feed it long PDFs full of numbers and it can quickly crunch through the data like a math champion. I hoped it would steer me in the right direction, revealing what is actually working on my site so that I could double down on it in 2027.

### Site analytics (human traffic) {#site_analytics}

The [site analytics](/analytics/) page, which consists of metrics from Google Analytics, in other words, mostly human visits on all my pages, now has numbers for years 2019 through 2026. You can compare page views, search traffic, reading time, and other metrics from one year to the next. What's nice is the way I show trends from year to year &mdash; you can really see how the numbers decline. :(

Comparing the years shows the effect AI has had on my site. Page views fell from about 1.5 million in 2022 to about 454,000 in 2025, and visits from search engines are down about 90% since 2022. Yep, *down 90 freaking percent!* AI is a major reason, but it isn't the only one, because apparently search traffic was already falling before ChatGPT came out. 

Page views did go up 15% in 2026, mostly due to crawling bots. For more details, see [The impact of AI on website traffic](/analytics/#ai_impact), which also looks at what has happened to other websites.

### Agent traffic metrics {#agent_traffic}

The [agent traffic report](/agent-traffic/) covers the AI agents, crawlers, and other bots that Google Analytics misses. From November 27 through December 26, Cloudflare counted 892k page requests on my site, while Google Analytics counted only 42k page views. In other words, bots and agents *make about 20 times as many page requests as people do.* Yes, read that again &mdash; for every 20 requests for a page, only 1 is human. Let that stat sink in a bit because more than anything, it influenced why I began asking whether the internet is dying.

More stats: About 27% of all the requests came from AI tools that identify themselves (identification of non-human agents is a huge challenge and mystery, it turns out). Nearly all of those were crawlers that collect pages for AI search or training. Only about 1% came from tools like Claude Code and ChatGPT that fetch a page when someone asks a question.

Why are there so many bot requests? Remember that a single bot can request dozens of pages. It's not quite like a human who reads on average 1.3 pages per visit. So the page-request-to-bot ratio is likely much higher than it is for humans. Also, some bots request pages over and over, almost like they're panicking, which is known as aggressive crawling.

### Newsletter metrics {#newsletter}

The [newsletter stats](/newsletter-stats/) report is the first one I've done for my email newsletter. Mailjet (thank God there's a Mailjet API for pulling metrics) reports that about 9.6% of subscribers click something in each newsletter. However, to my surprise, about two thirds of those clicks come from security software that companies use to check the links in incoming email. Given that my blog is a professional blog, many people read it at work (and I often lose those readers when they switch jobs).

Without the security scanning software, about 216 people click something in each newsletter, or about 3%. That's a little better than the average in [Brevo's email benchmarks](https://www.brevo.com/blog/email-marketing-benchmarks/). The weaker area is new signups. The list itself is still about 6,800 subscribers, but only 457 people signed up in 2026, compared to 956 in 2023. The report also covers [which posts people click](/newsletter-stats/#top_posts), and the ones about careers and the future of tech writing do best. It's no surprise that job/career-related posts resonate the most for my audience of professional technical writers given the tumultuous past few years with hiring and layoffs.

### Podcast metrics {#podcast}

The [podcast stats](/podcast-stats/) report shows that more of the podcast's audience is on YouTube than on Apple Podcasts. During the same 60 days, people spent 145 hours on episodes on YouTube and 63 hours on Apple Podcasts. 

The YouTube audience is also growing. People watched episodes for 1,667 hours in 2026, compared to 810 in 2025. Interviews do much better than book club recordings, and the most popular topic is how the tech writing job is changing. The report also looks at [co-hosted episodes](/podcast-stats/#cohost), which do about as well as the others and have led to a more regular schedule.

### Course metrics {#courses}

The [course stats](/course-stats/) report covers my [API documentation course](/learnapidoc/docapis_overview.html) and my [AI courses](/ai/index.html). The API course had about 1.4 million page views a year from 2019 to 2021, but only about 111,000 in 2026. (That number leaves out China and Singapore, because most of the traffic from there looks like bots.) Even so, the course accounts for 43% of the reading time on the site, and people still buy four or five copies of the [PDF](/learnapidoc/download.html) each month. 

The AI courses haven't caught on in the same way, with about 21,000 page views in total. Part of the reason might be that AI is covered all over the internet, while there was much less about API documentation when that course started. I also haven't given workshops on AI, and there's less course-like material.

## What's working and what isn't {#whats_working}

Across the five reports, the following are the things that still work:

* **YouTube.** People watched my channel for 2,458 hours in 2026, which is equal to about 62% of the reading time on the whole site.
* **LinkedIn.** Visits from LinkedIn more than doubled, from about 6,300 in 2025 to 14,400 in 2026. The visits are short, though, and they add up to only about 5% of the site's reading time.
* **Book reviews.** People spent 199 hours reading five of my reviews of books about AI. That's a little more than 20 posts and podcast pages about agents and skills combined, and Google still sends most of the visits to four of the five reviews.
* **Returning readers.** They account for 53% of the site's reading time, up from 44% in 2023.

What isn't working is anything that depends on people searching for a quick answer. Tutorials and reference pages have lost most of their readers, and with fewer new people finding the site, fewer people sign up for the newsletter each year. 

In short, this is the key insight: *traditional search traffic to blogs is on the way out.* Answers are returned directly in AI. Given this new dynamic, how do people find and consume my blog content without internet searches? Should I be concerned about the loss of search traffic to my site? In part, the people who did a random search, clicked on my site for whatever content addressed that search, and then bounced off weren't my primary readers anyway.

## Is the internet dying? {#is_the_internet_dying}

Now that we number-crunched the data, let's get to the big kahuna question. If there's one concern I keep coming back to, it's this: **Is the internet dying?** I mean, when 95% of the requests for content are coming from bots rather than humans, and organic search referrals have collapsed, there's good reason to think that the internet might be dying. 

Well, the internet is multifaceted, and people are online more than ever. But certainly at least some parts of the internet are dying. For about 20 years, you could publish something useful and Google would send people to read it. I remember looking at previous site metrics a decade ago and seeing [70% or more of my traffic come in from organic search](/2018/01/11/comprehensive-metrics-for-idratherbewriting-in-2017/#realization-4-organic-search-trumps-social-media-likes-and-retweets-but-lacks-addictive-checking-behaviors), which made me think any other means of promoting a post (e.g., social media) was a drop in the bucket from real traffic sources (organic search).

In [The End of an Era](https://ofdollarsanddata.com/the-end-of-an-era/), Nick Maggiulli, a finance blogger, describes how his search traffic ended. His traffic from Google fell 86% from January 2025 to November 2026 &mdash; he blames AI Overviews. However, he still had 1.7 million page views in 2026, because most of them come from his newsletter and social media. 

In other words, people still read blogs, but mostly the authors they already know. That means if you haven't already been discovered and incorporated into people's existing sites, feeds, newsletters, or other reading patterns, it's a lot harder to be discovered.

Maggiulli also says that writing used to be "proof of work," and that it isn't anymore, because anyone can generate an article in an instant. That might explain why interviews and book reviews hold up better on this site than tutorials do, since it matters more who's talking. I think content that has a more personal feel to it, with experiences and opinions, feels more meaningful to readers. More on that later.

## Are AI bots parasites? {#parasites}

If the internet is partly dying, being overtaken by bots and agents sucking up all the content, are AI bots parasites? It can certainly feel that way, and one AI leader at Meta has described something close to it. In a recording [reported by The New York Times](https://www.nytimes.com/2026/12/29/science/alexandr-wang-meta-leaked-audio.html), Alexandr Wang, Meta's chief AI officer, said that before he joined the company, he had a "sinking feeling" that the largest AI companies would become a "siphon" that "slowly hollowed out the entirety of human society and economy, kind of like slurping a bone marrow." (Wang has since [apologized for his language](https://www.foxbusiness.com/technology/meta-ai-chief-apologizes-dumb-wrong-language-after-leaked-audio-surfaces) and said the excerpts were taken out of context.) Even so, my god, slurping bone marrow? What an image. Here's how that view sort of plays out:

<figure><a href="{{site.media}}/ai-bots-as-parasites.jpg"><img src="{{site.media}}/ai-bots-as-parasites.jpg" alt="Illustration of a gaunt figure lying in a coffin labeled I'd Rather Be Writing, while leeches and ticks labeled ClaudeBot, GPTBot, PerplexityBot, and other bots feed on it" /></a><figcaption>AI bots as parasites</figcaption></figure>

Note that Wang was describing what he thought would happen, not a goal. However, the numbers on this site look a lot like a siphon. In 30 days, Meta's AI crawlers requested 106k pages from this site and sent two visits back, and Anthropic's requested 9k pages and sent three back. In contrast, Google's crawler requested about two pages for each visit it sent. For more on this, see [What websites get back from AI crawlers](/agent-traffic/#give_back).

{% include ads.html %}

## Would blocking AI help? {#blocking_ai}

In looking at areas that are succeeding (YouTube, LinkedIn), I had a thought: maybe the walled gardens that keep AI out are where the internet is thriving? It's tempting to think that LinkedIn and YouTube are doing well because they keep AI out, but that's only partly true. LinkedIn's [rules for bots](https://www.linkedin.com/robots.txt) turn away crawlers that collect training data, but they let in OpenAI's search crawler. YouTube's [rules](https://www.youtube.com/robots.txt) don't mention AI crawlers at all. In one study, both sites were among the [three that AI tools cite most](https://docs.peec.ai/research/most-cited-domains-in-ai-search). Their bigger advantage is probably that people have accounts there and come back every day.

I participate in both LinkedIn and YouTube a lot, but I admit I have mixed feelings about these algorithm-controlled sites that heavily define what shows up in my feeds / front page. If I start watching a lot of videos about one topic on YouTube (fitness influencers, for example), it tends to show me more of the same. On LinkedIn, I feel like it's an endless stream of mostly people I don't know writing posts denouncing AI that paradoxically seem to be written by AI. I have little understanding of why I'm seeing the posts I do.

But regardless of the algorithm, does the walled garden idea work? Putting a walled garden on my blog probably wouldn't bring readers back to my site. A [study of news publishers](https://arxiv.org/abs/2512.24968) found that the large ones that blocked AI bots ended up with less traffic than if they hadn't. 

To use an analogy, agents can seem like the cars that ruined so many cities. (Read a book like Jeff Speck's *Walkable City*, and the core premise is that too many cars is what ruins cities, more or less.) But for a small site, AI functions less like the car and more like a highway ... that goes *around the town*. Closing Main Street to cars (the walled garden) doesn't help much when people have stopped driving through. Entire towns fell off the map when train tracks or highways routed around them. 

Case in point, I just got back from a brief Christmas vacation in Leavenworth, Washington. It turns out Leavenworth was booming in the early 1900s until the 1920s, when the railroad moved its operations to Wenatchee and rerouted the tracks around the town for a safer, easier route. Around the same time, the main sawmill closed, and Leavenworth, once a thriving timber town, collapsed.

For decades Leavenworth languished, full of vacant storefronts, junked cars, and deteriorating buildings. Then someone had a brilliant idea: change the town. Two Seattle entrepreneurs first turned a struggling roadside cafe outside town into a Bavarian-themed restaurant and motel. When that took off, they teamed up with local residents to spread the idea to the rest of the town. In the 1960s, Leavenworth brilliantly reinvented itself by converting its dilapidated downtown into a recreated Bavarian village.

If you've never been to Leavenworth, this town is amazing. People drive hours and hours, over snowy mountain passes, just to get there. On the day we drove over, a winter storm hit Washington and the mountain passes required chains on all vehicles except AWD. 

<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 6px 14px; max-width: 640px; margin: 24px 0;">
<figure style="margin: 0;"><a href="{{site.media}}/bavaria-leavenworth-1.jpg"><img src="{{site.media}}/bavaria-leavenworth-1.jpg" alt="Two people in a selfie on a snowy street lined with Bavarian-style buildings covered in colored lights" style="width: 100%; height: auto;" /></a><figcaption style="margin-bottom: 0;">Downtown Leavenworth at night</figcaption></figure>
<figure style="margin: 0;"><a href="{{site.media}}/bavaria-leavenworth-2.jpg"><img src="{{site.media}}/bavaria-leavenworth-2.jpg" alt="Two people in winter coats seen through a window, with holiday lights reflected in the glass" style="width: 100%; height: auto;" /></a><figcaption style="margin-bottom: 0;">Lights reflected in a window</figcaption></figure>
<figure style="margin: 0;"><a href="{{site.media}}/bavaria-leavenworth-3.jpg"><img src="{{site.media}}/bavaria-leavenworth-3.jpg" alt="Three people in a selfie in front of a gazebo and trees covered in white, green, and purple lights" style="width: 100%; height: auto;" /></a><figcaption style="margin-bottom: 0;">The gazebo and lit-up trees</figcaption></figure>
<figure style="margin: 0;"><a href="{{site.media}}/bavaria-leavenworth-4.jpg"><img src="{{site.media}}/bavaria-leavenworth-4.jpg" alt="A man in glasses in front of snow-covered branches strung with lights, with the street below" style="width: 100%; height: auto;" /></a><figcaption style="margin-bottom: 0;">Snowy branches above the street</figcaption></figure>
</div>

It's really quite an experience. Now, why am I going on and on about Leavenworth? Because it might hold the key to the reinvention of a thriving internet. They reinvented their dying town into something that wasn't available anywhere else: a Bavarian village. Even if you fly to Germany and drive into Bavaria you won't find a town like this, since modern Bavaria can't lock its residents into Bavarian architecture, font, and style standards. Even a 76 gas station here has to render its logo, font, and building into something that resembles 19th century Bavaria.

For the internet, what's our Bavarian town? It's not intelligence, it's personal experience. Personal experience is the one thing that AI can't replicate, because as an entity conjured up in the instant of a session, it doesn't have its own personal experiences to draw upon. The Bavarian equivalent of my blog is one that's driven by personal experiences and perspectives shaped and defined by those experiences.

## Why I blog {#why_blog}

Let's dig into this idea a bit further. As I thought about why the internet is dying, and how lost search traffic means lost revenue, low readership, etc., I had to ask: why did I first start blogging? What was the reason, back in 2006? I reread my first post, [Why this blog, separate from the Suncoast Blog?](/2006/06/01/why-this-blog-separate-from-the-suncoast-blog/), and here's what I wrote: 

> But blogging is all about the personal voice, and this is where it gets problematic on the group blog. Personal voices include personal thoughts, ideas, narratives, etc. People feel uncomfortable posting these on other people's sites, even if they belong to the same overall group.
> 
> I realized this while reading the STC Atlanta president's blog, which is something I visit every once in a while. I enjoy the personal narrative quality to her blog. I thought, hey, I want to create a blog like that. 

In other words, I started this blog as a space for my personal voice. This is why I blog: I like to give expression to my personal voice. I like thinking through situations, digging into stories, assessing my experiences and thinking about them, etc. In short, it's a space for me to write, and to be personal and real and transparent. To be me, apart from a group.

I have an MFA in literary nonfiction, which I got back in 2003, and this site gives me a place to write. In that MFA program, which cost me thousands of dollars and took years to repay loans, I learned a key idea that stuck with me: Literary nonfiction gets its energy from the tension between information and experience. Or between the personal and the professional. Between the fiction and the nonfiction. I can't remember exactly how my professor Richard Locke phrased it, but that's the gist. Literary nonfiction (of which my favorite form is the personal essay) gets its thrust when you blend/mix/intertwine personal experiences with raw information. Story and fact, each pushing the other forward.

When I write a personal essay myself, it feels good. Sometimes I read an essay over and think, "damn, I'm good." Sometimes writing that personal essay changes how I see something. That's the best experience &mdash; the mere act of sitting down and thinking through something changes how I feel about it. 

Given this motivation, whether or not Google sends me traffic doesn't matter a whole lot. Yes, I like to have readers. But even if my readers could fit around a dinner table and have a good conversation with me, that would be enough.

But if I do want readers &mdash; and let's admit it, we all do want to be read &mdash; we have to be the Bavarian town, that thing that readers can't get anywhere else (including from AI). We have to mesh together our personal experiences with information and ideas. AI can provide the latter, but not the former. 

And it's not just casually alternating between the two. The strategy is to let each drive the other. You extrapolate ideas from your experiences. Those ideas also give way to new experiences. The two are like motors that propel an essay forward. With only one component, the content falls flat, either becoming a memoir or a Wikipedia article. Memoirs are boring and narcissistic, and Wikipedia articles can be created instantly by AI. But what you will not find is a memoir + Wikipedia article that is so tightly intertwined, it can't be pulled apart.

## What about revenue from traffic

I realize that my pontificating here probably makes me sound like I have my head in the clouds, and clearly my background in literary nonfiction biases me toward seeing personal essays as the revitalization of the internet. What about revenue? All that search traffic surely brings in revenue, which is being lost, right?

News flash: Revenue isn't the main point of nearly anyone's blog on the internet. On my site I have some ads and a downloadable PDF but they bring in only an infinitesimally small fraction of what I earn as a technical writer. The real paycheck is professional reputation, or branding (or cringe hard, *thought leadership*). I wouldn't have gotten my current job without this blog, and the same goes for the jobs before it. Honestly, doors have opened for me like you wouldn't believe because of this blog. I'm not frequently on the job market, but when I am, people know me through this blog. (And if they don't, then it's a totally different, much colder experience interviewing.)

Come back to the finance blogger, Maggiulli, who called it the end of an era. He also says his blog helped him land his job. The API course is a good example of how this worked out for me. The [PDF](/blog/turning-web-content-into-pdf-to-sell) earns very little, but the course is a big part of why people associate me with API documentation. The API documentation course has reached so many people &mdash; the last time I was at the WTD Conference in Portland, I swear more than a dozen people told me they knew me through my API course. (Sadly, that course is very much a pre-AI asset. If I were writing a new one today, it would be 90% different.) Basically, almost no one writes a book for money. They write the book for professional credibility.

Before I get too wrapped up in this idea, I admit that the argument has limits. Turning a site into a Bavarian town might save a personal blog, especially if it's a side hobby like mine, but it won't save the whole internet. It works for me in part because I already have 20 years of readers, a mailing list, and a day job paying the bills. It doesn't solve the discovery problem for new writers starting from scratch. It doesn't keep the lights on for newsrooms or independent reference sites that depend on traffic to fund their original reporting. Even Leavenworth only works because every other dying timber town in Washington didn't copy the same idea. Still, for an individual writer deciding whether to keep going in a changing internet landscape, the personal angle changes the math a bit.

## The ROI - two questions

Let's start to wrap this journey up. For any strategy in 2027, the question about ROI touches on two aspects: do you enjoy writing? And will that writing give you a professional reputation that's helpful? In other words, will your writing (or other content) brand you as an expert in something that turns out to be useful? If so, then the effort is likely worth it. 

I got lucky because I like to write, and this same activity reinforces my professional reputation in the field. The activities reinforce each other in a virtuous spiral. The real threat of AI is that it reduces my own impetus to write.

In some ways, the blog is becoming its own safe haven from other AI spaces. In professional technical writing, more and more of the day-to-day workflow involves guiding and reviewing AI-assisted drafts. Now the blog is the one space left where I still have room for my voice, and a reason to write my own sentences. I still use AI in my personal writing, including summarizing statistics here and cleaning up language, and adversarial idea thinking, but I want the posts overall to still reflect my own expression. (More and more I feel I have to intentionally break conventions to remind the reader that I'm still a freaking HUMAN.)

## Are AI bots messengers? {#messengers}

I feel I should address a counterargument. I've argued that revenue isn't as important as branding. But Tom, if no one reads your site, then you don't build any professional reputation from the effort, right? You have to be read for this to work, and to be read, that internet highway needs to go right through your site, right? Right?

Yes, however, there is a counterargument to be made here. Instead of seeing the agents, bots, and other AI siphons as leeches and parasites sucking all the creative marrow from me, they could also be viewed as a means of mass syndication. These agents and bots are grabbing my content and lifting it high and wide for people to consume. Yes, people aren't clicking the citation links and viewing my site. But more often than is comfortable, when I search with AI, I see my site among the sources. Look for that orange square, which has been my branding since day one. I'm there, influencing the outputs in a significant way. If I try to view the situation like the following image depicts, it helps me embrace a more optimistic attitude (even if a bit naive):

<figure><a href="{{site.media}}/ai-bots-as-messengers.jpg"><img src="{{site.media}}/ai-bots-as-messengers.jpg" alt="Illustration of robots labeled GPTBot, ClaudeBot, PerplexityBot, and others carrying pages from a building labeled I'd Rather Be Writing and sending them out across a world map" /></a><figcaption>AI bots as messengers</figcaption></figure>

To think that I might shape and influence what agents and bots say about our field might be wishful fantasy thinking. And it's never something I set out to do. But I bet it's happening to a small degree.

## What this means for 2027 {#plans_2027}

Okay, coming back to the purpose of this post. Given all these forays into metrics across my site, and my question &mdash; is the internet dying? &mdash; where do I leave this? What works and what doesn't? What should my 2027 look like?

Overall, I should stick to what I love: writing personal essays. Balance the personal and professional, but dive deeper into the personal. I've let myself become too cautious, too close-mouthed. I tell myself I like to revel in ideas, but this leads to sterile posts that can be replicated with AI. In 2027 I'll steer this blog more purposefully into personal spaces and try to intertwine those personal experiences with raw ideas and information. All still sticking within the broad theme of tech comm.

Also, I'll still continue to post links on LinkedIn and record podcasts and publish them on YouTube. The basic mechanics of posting and publishing don't need tweaking. Just the approach. In 2027, I am building out my Bavarian town.
