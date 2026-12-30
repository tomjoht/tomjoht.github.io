---
title: Site analytics
permalink: /analytics/
type: page
last-modified: 2026-12-29
---

This page provides site analytics for my site. Each year in January, I gather up these analytics to analyze trends and plan content directions.

{{site.data.alerts.note}}There are two traffic reports for this site. This page uses Google Analytics and covers mostly human readers. The <a href="/agent-traffic/">Agent traffic report</a> uses Cloudflare and covers AI agents, crawlers, and other bots. There are also separate reports for the <a href="/newsletter-stats/">newsletter</a>, the <a href="/podcast-stats/">podcast</a>, and the <a href="/course-stats/">courses</a>.{{site.data.alerts.end}}

I skipped this annual review for two years. Watching the numbers drop after 2023 was discouraging, so I put off digging into them. After looking through the 2024, 2025, and 2026 data, the picture is clearer, but it's also much bleaker than I first thought. Search traffic is down about 90% since 2022, and fewer regular readers are coming back too. The 2026 totals look like a recovery, but most of that increase is probably from bots. If you only read part of this page, jump to [What changed in 2026](#what_changed_2026), [What I make of the decline](#what_it_means), and [The impact of AI on website traffic](#ai_impact) at the bottom, which explain what happened and which metrics still matter.

Most of the analysis on this page is AI-generated. Claude pulled the recent numbers from my Google Analytics account and wrote most of the text, and Gemini edited some of it. I asked the questions and added a few points of my own.
{: .aiNote}

{{site.data.alerts.note}}For details about advertising spaces available, see <a href="/advertising">Advertising</a>.{{site.data.alerts.end}}

<h2 id="page_traffic">Overall page traffic</h2>
<p>
   In 2026 (January 1 through December 26), idratherbewriting.com had 523,374 page views, or about 1,454 page views a day. However, much of the increase over 2025 looks like automated traffic, which is covered in <a href="#automated_traffic">2026 without the likely bots</a>. These numbers also leave out most AI agents and crawlers, which make far more requests than people do. For that comparison, see <a href="/agent-traffic/#compare">How this compares with site analytics</a> in the agent traffic report. More details are in the following table:
</p>

<table>
  <col width="40%">
  <col width="30%">
  <col width="30%">
    <thead>
      <tr>
        <th><b>Metric</b></th>
        <th><b>2026</b></th>
        <th><b>2025</b></th>
    </tr>
    </thead>
    <tr>
      <td><b data-bs-toggle="tooltip" title="The total number of times that all pages on the website have been loaded.">Pageviews</b></td>
      <td>523,374 <span class="positive">(+15%)</span></td>
      <td>454,036</td>
    </tr>
    <tr>
      <td><b data-bs-toggle="tooltip" title="The average duration a user spends actively engaged on a page or set of pages on your website.">Average engagement time</b></td>
      <td>0:46 minutes <span class="negative">(-38%)</span></td>
      <td>1:14 minutes</td>
    </tr>
    <tr>
      <td><b data-bs-toggle="tooltip" title="A group of user interactions with your website that take place within a given time frame, typically a single visit">User sessions</b></td>
      <td>393,565 <span class="positive">(+16%)</span></td>
      <td>339,557</td>
    </tr>
    <tr>
      <td><b data-bs-toggle="tooltip" title="People who have initiated at least one session on the website during a given time frame.">Users</b></td>
      <td>302,959 <span class="positive">(+33%)</span></td>
      <td>227,470</td>
    </tr>
    <tr>
      <td><b data-bs-toggle="tooltip" title="The average number of sessions initiated by each user over a specified period">Sessions per user</b></td>
      <td>1.30 <span class="negative">(-13%)</span></td>
      <td>1.49</td>
    </tr>
</table>

<p>A "page view" is when the page loads, regardless of whether it's the same visitor or a different visitor. A "session" refers to a unique visit to the site. If the same visitor views 10 pages, it only counts as a single session.</p>

<h2 id="trends_over_time">Trends over time (2019 through 2026)</h2>

<p>This section compares the same values across years, providing a sense of trends over time. Years run newest to oldest from left to right, and the percentage in parentheses is the change from the prior year (the column to its right). The 2026 figures cover January 1 through December 26, so they are missing the last five days of the year.</p>

<div class="tableScroll">
<table>
  <thead>
    <tr>
      <th><b>Metric</b></th>
      <th><b>2026</b></th>
      <th><b>2025</b></th>
      <th><b>2024</b></th>
      <th><b>2023</b></th>
      <th><b>2022</b></th>
      <th><b>2021</b></th>
      <th><b>2020</b></th>
      <th><b>2019</b></th>
    </tr>
  </thead>
  <tr>
    <td><b>Page views</b></td>
    <td>523,374 <span class="positive">(+15%)</span></td>
    <td>454,036 <span class="negative">(-21%)</span></td>
    <td>577,097 <span class="negative">(-42%)</span></td>
    <td>992,255 <span class="negative">(-35%)</span></td>
    <td>1,535,622 <span class="negative">(-18%)</span></td>
    <td>1,865,635 <span class="positive">(+3%)</span></td>
    <td>1,814,770 <span class="negative">(-8%)</span></td>
    <td>1,974,524</td>
    </tr>
  <tr>
    <td>Average page views per day</td>
    <td>1,454 <span class="positive">(+17%)</span></td>
    <td>1,244 <span class="negative">(-21%)</span></td>
    <td>1,577 <span class="negative">(-42%)</span></td>
    <td>2,719 <span class="negative">(-35%)</span></td>
    <td>4,207 <span class="negative">(-18%)</span></td>
    <td>5,111 <span class="positive">(+3%)</span></td>
    <td>4,971 <span class="negative">(-8%)</span></td>
    <td>5,409</td>
    </tr>
  <tr>
    <td>Users</td>
    <td>302,959 <span class="positive">(+33%)</span></td>
    <td>227,470 <span class="negative">(-19%)</span></td>
    <td>281,545 <span class="negative">(-46%)</span></td>
    <td>517,954 <span class="negative">(-37%)</span></td>
    <td>820,365 <span class="negative">(-17%)</span></td>
    <td>982,313 <span class="positive">(+7%)</span></td>
    <td>916,922 <span class="positive">(+1%)</span></td>
    <td>909,236</td>
    </tr>
  <tr>
    <td>Sessions</td>
    <td>393,565 <span class="positive">(+16%)</span></td>
    <td>339,557 <span class="negative">(-20%)</span></td>
    <td>426,021 <span class="negative">(-46%)</span></td>
    <td>782,783 <span class="negative">(-27%)</span></td>
    <td>1,068,404 <span class="negative">(-15.7%)</span></td>
    <td>1,266,999 <span class="positive">(+6.0%)</span></td>
    <td>1,195,729 <span class="negative">(-1.0%)</span></td>
    <td>1,207,264</td>
    </tr>
  <tr>
    <td>Average engagement time<sup>*</sup></td>
    <td>0:46 <span class="negative">(-38%)</span></td>
    <td>1:14 <span class="negative">(-13%)</span></td>
    <td>1:25 <span class="positive">(+9%)</span></td>
    <td>1:18 <span class="positive">(+3%)</span></td>
    <td>1:16 <span class="negative">(-34%)</span></td>
    <td>1:19 <span class="negative">(-7%)</span></td>
    <td>1:25 <span class="negative">(-16%)</span></td>
    <td>1:41</td>
    </tr>
  <tr>
    <td>Page views per session</td>
    <td>1.33 <span class="negative">(-0.5%)</span></td>
    <td>1.34 <span class="negative">(-0.7%)</span></td>
    <td>1.35 <span class="positive">(+6%)</span></td>
    <td>1.27 <span class="negative">(-12%)</span></td>
    <td>1.44 <span class="negative">(-2.0%)</span></td>
    <td>1.47 <span class="negative">(-3.3%)</span></td>
    <td>1.52 <span class="negative">(-7.3%)</span></td>
    <td>1.64</td>
    </tr>
</table>
</div>

<small>* Previously, this value was "Average sessions per user." With the change in 2023, I think "Average engagement time" most closely maps to this previous value.</small>

<p>There are two important caveats to keep in mind when looking at this drop. First, Universal Analytics stopped collecting data in mid-2023, and the numbers from 2023 onward come from Google Analytics 4 (GA4). The switch explains very little of the 2023 drop, though. GA4 was already running on the site in 2022, and it recorded 1,506,342 page views that year, which is within 2% of the Universal Analytics total. Comparing GA4 to GA4, page views fell 34% in 2023. Between 2023 and 2025, page views fell 54% and users fell 56%.</p>

<p>Second, these overall totals mix together two different groups of visitors, and one shrank much faster than the other. The first group is people arriving from search engines, and the second is people coming to the site directly or through other links. The <a href="#traffic_origins">traffic origins</a> section below separates those two groups.</p>

<h3 id="automated_traffic">2026 without the likely bots</h3>

<p>The 2026 totals show the first increase since 2021, but most of it probably isn't people. Users from Singapore went from 11,162 in 2025 to 59,702 in 2026, and they averaged about 2 seconds of engagement each. Users from China averaged about 9 seconds. For comparison, users from the US averaged about 49 seconds. The following table leaves out China and Singapore for all three years:</p>

<div class="tableScroll">
<table>
  <thead>
    <tr>
      <th><b>Metric (excluding China and Singapore)</b></th>
      <th><b>2026</b></th>
      <th><b>2025</b></th>
      <th><b>2024</b></th>
    </tr>
  </thead>
  <tbody>
    <tr><td>Page views</td><td>425,614 <span class="positive">(+0.5%)</span></td><td>423,508 <span class="negative">(-25%)</span></td><td>561,008</td></tr>
    <tr><td>Users</td><td>214,970 <span class="positive">(+7%)</span></td><td>201,028 <span class="negative">(-26%)</span></td><td>271,451</td></tr>
    <tr><td>Sessions</td><td>308,714 <span class="negative">(-1%)</span></td><td>310,726 <span class="negative">(-25%)</span></td><td>412,517</td></tr>
    <tr><td>Engaged sessions</td><td>109,659 <span class="negative">(-11%)</span></td><td>123,431 <span class="negative">(-31%)</span></td><td>178,391</td></tr>
    <tr><td>Average engagement time</td><td>1:03 <span class="negative">(-23%)</span></td><td>1:22 <span class="negative">(-5%)</span></td><td>1:27</td></tr>
    <tr><td>Sessions from organic search</td><td>91,177 <span class="negative">(-31%)</span></td><td>131,424 <span class="negative">(-46%)</span></td><td>242,585</td></tr>
    <tr><td>Sessions from everywhere else</td><td>217,537 <span class="positive">(+21%)</span></td><td>179,302 <span class="positive">(+6%)</span></td><td>169,932</td></tr>
  </tbody>
</table>
</div>

<p>With those two countries removed, page views and sessions were about flat in 2026, after falling by about a quarter in 2025. However, that doesn't mean the decline is over. The total time people spent reading fell 18%, and engaged sessions (visits that last longer than 10 seconds, view two or more pages, or trigger a key event) fell 11%. Since bots add visits but very little reading time, the drop in reading time is probably the more accurate measure.</p>

<p>This is a rough filter. It removes some real readers in China and Singapore, and it misses bots coming from other countries. For example, a single automated client that appeared to be in the UK loaded one page 783 times on December 16 and 17.</p>

<h2 id="locations">Locations</h2>

<div class="tableScroll">
<table>
  <thead>
    <tr>
      <th><b>Location</b></th>
      <th><b>2026</b></th>
      <th><b>2025</b></th>
      <th><b>2024</b></th>
      <th><b>2023</b></th>
      <th><b>2022</b></th>
      <th><b>2021</b></th>
      <th><b>2020</b></th>
      <th><b>2019</b></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>US</td>
      <td>31.4% <span class="negative">(-27%)</span></td>
      <td>43.3% <span class="positive">(+14%)</span></td>
      <td>37.9% <span class="positive">(+22%)</span></td>
      <td>31% <span class="positive">(+11%)</span></td>
      <td>28% <span class="positive">(+12%)</span></td>
      <td>25% <span class="negative">(-14%)</span></td>
      <td>29% <span class="negative">(-9%)</span></td>
      <td>32%</td>
    </tr>
    <tr>
      <td>Singapore</td>
      <td>19.7% <span class="positive">(+302%)</span></td>
      <td>4.9% <span class="positive">(+365%)</span></td>
      <td>1.1%</td>
      <td>&mdash;</td>
      <td>&mdash;</td>
      <td>&mdash;</td>
      <td>&mdash;</td>
      <td>&mdash;</td>
    </tr>
    <tr>
      <td>China</td>
      <td>11.4% <span class="positive">(+7%)</span></td>
      <td>10.7% <span class="positive">(+310%)</span></td>
      <td>2.6%</td>
      <td>&mdash;</td>
      <td>&mdash;</td>
      <td>&mdash;</td>
      <td>&mdash;</td>
      <td>&mdash;</td>
    </tr>
    <tr>
      <td>India</td>
      <td>4.5% <span class="negative">(-36%)</span></td>
      <td>7.0% <span class="negative">(-38%)</span></td>
      <td>11.3% <span class="negative">(-25%)</span></td>
      <td>15% <span class="negative">(-12%)</span></td>
      <td>17% <span class="negative">(-15%)</span></td>
      <td>20% <span class="positive">(+5%)</span></td>
      <td>19% <span class="positive">(+12%)</span></td>
      <td>17%</td>
    </tr>
    <tr>
      <td>Canada</td>
      <td>4.8% <span class="negative">(-2%)</span></td>
      <td>4.9% <span class="positive">(+3%)</span></td>
      <td>4.8%</td>
      <td>&mdash;</td>
      <td>&mdash;</td>
      <td>&mdash;</td>
      <td>&mdash;</td>
      <td>&mdash;</td>
    </tr>
    <tr>
      <td>UK</td>
      <td>3.2% <span class="negative">(-24%)</span></td>
      <td>4.2% <span class="negative">(-21%)</span></td>
      <td>5.3% <span class="positive">(+6%)</span></td>
      <td>5% <span class="positive">(+25%)</span></td>
      <td>4% <span class="neutral">(0%)</span></td>
      <td>4% <span class="negative">(-20%)</span></td>
      <td>5% <span class="neutral">(0.0%)</span></td>
      <td>5%</td>
    </tr>
  </tbody>
</table>
</div>

<p>In 2026, Singapore became the second-largest location at 19.7% of users. As noted in <a href="#automated_traffic">2026 without the likely bots</a>, most of that traffic appears to be automated. Because those visits inflate the total, they also push down every other country's percentage share. For example, the US share dropped from 43.3% to 31.4% even though the actual number of US users only fell about 3%.</p>

<p>In 2025, China saw a similar jump, rising from 2.6% of users in 2024 to 10.7% in 2025. Given that China's traffic tripled while most other segments fell and its average engagement time is only about 9 seconds, most of that traffic also looks like bots or crawlers rather than human readers.</p>

<p>Meanwhile, India, long my second-largest audience, fell from 11.3% in 2024 to 7.0% in 2025 and 4.5% in 2026. Looking at raw user counts between 2023 and 2025 makes the gap clearer: my US audience fell about 39%, while my India audience fell about 80%. That suggests the traffic I lost skewed heavily toward search-driven, mobile, non-US visitors who were looking for a quick answer rather than following the site regularly.</p>

<h2 id="browsers">Browsers</h2>

<div class="tableScroll">
<table>
  <thead>
    <tr>
      <th><b>Browser</b></th>
      <th><b>2026</b></th>
      <th><b>2025</b></th>
      <th><b>2024</b></th>
      <th><b>2023</b></th>
      <th><b>2022</b></th>
      <th><b>2021</b></th>
      <th><b>2020</b></th>
      <th><b>2019</b></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Chrome</b></td>
      <td>81.2% <span class="positive">(+9%)</span></td>
      <td>74.8% <span class="positive">(+7%)</span></td>
      <td>70.2% <span class="positive">(+5%)</span></td>
      <td>67% <span class="negative">(-8%)</span></td>
      <td>73% <span class="negative">(-5%)</span></td>
      <td>77% <span class="negative">(-1%)</span></td>
      <td>78% <span class="positive">(+3%)</span></td>
      <td>76%</td>
    </tr>
    <tr>
      <td><b>Safari</b></td>
      <td>7.4% <span class="negative">(-35%)</span></td>
      <td>11.4% <span class="negative">(-21%)</span></td>
      <td>14.4% <span class="positive">(+31%)</span></td>
      <td>11% <span class="negative">(-8%)</span></td>
      <td>12% <span class="positive">(+33%)</span></td>
      <td>9% <span class="positive">(+13%)</span></td>
      <td>8% <span class="neutral">(0%)</span></td>
      <td>8%</td>
    </tr>
    <tr>
      <td><b>Edge</b></td>
      <td>3.5% <span class="negative">(-47%)</span></td>
      <td>6.7% <span class="negative">(-17%)</span></td>
      <td>8.1% <span class="positive">(+34%)</span></td>
      <td>6% <span class="neutral">(0%)</span></td>
      <td>6% <span class="positive">(+20%)</span></td>
      <td>5% <span class="positive">(+67%)</span></td>
      <td>3% <span class="positive">(+50%)</span></td>
      <td>2%</td>
    </tr>
    <tr>
      <td><b>Firefox</b></td>
      <td>1.9% <span class="negative">(-61%)</span></td>
      <td>5.0% <span class="positive">(+10%)</span></td>
      <td>4.5% <span class="negative">(-10%)</span></td>
      <td>5% <span class="negative">(-17%)</span></td>
      <td>6% <span class="negative">(-14%)</span></td>
      <td>7% <span class="negative">(-13%)</span></td>
      <td>8% <span class="negative">(-11%)</span></td>
      <td>9%</td>
    </tr>
  </tbody>
</table>
</div>

<h2 id="device_types">Device types</h2>
<div class="tableScroll">
<table>
  <thead>
    <tr>
      <th><b>Device type</b></th>
      <th><b>2026</b></th>
      <th><b>2025</b></th>
      <th><b>2024</b></th>
      <th><b>2023</b></th>
      <th><b>2022</b></th>
      <th><b>2021</b></th>
      <th><b>2020</b></th>
      <th><b>2019</b></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Desktop</b></td>
      <td>85.9% <span class="positive">(+5%)</span></td>
      <td>81.7% <span class="positive">(+4%)</span></td>
      <td>78.2% <span class="negative">(-7%)</span></td>
      <td>84% <span class="negative">(+2%)</span></td>
      <td>82% <span class="negative">(-4.7%)</span></td>
      <td>86% <span class="negative">(-2.3%)</span></td>
      <td>88%</td>
      <td>88%</td>
    </tr>
    <tr>
      <td><b>Mobile</b></td>
      <td>13.5% <span class="negative">(-24%)</span></td>
      <td>17.7% <span class="negative">(-17%)</span></td>
      <td>21.2% <span class="positive">(+33%)</span></td>
      <td>16% <span class="positive">(-11%)</span></td>
      <td>18% <span class="positive">(+28.6%)</span></td>
      <td>14% <span class="positive">(+16.7%)</span></td>
      <td>12% <span class="positive">(+9.1%)</span></td>
      <td>11%</td>
    </tr>
    <tr>
      <td><b>Tablet</b></td>
      <td>0.26% <span class="negative">(-31%)</span></td>
      <td>0.38% <span class="negative">(-17%)</span></td>
      <td>0.46%</td>
      <td>&mdash;</td>
      <td>&mdash;</td>
      <td>&mdash;</td>
      <td>&mdash;</td>
      <td>&mdash;</td>
    </tr>
  </tbody>
</table>
</div>

<h2 id="traffic_origins">Traffic origins — organic and social referrals</h2>
<div class="tableScroll">
<table>
  <thead>
    <tr>
      <th><b>Traffic Origin</b></th>
      <th>2026</th>
      <th>2025</th>
      <th>2024</th>
      <th>2023</th>
      <th>2022</th>
      <th>2021</th>
      <th>2020</th>
      <th>2019</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>User sessions</b></td>
      <td>393,565</td>
      <td>339,557</td>
      <td>426,021</td>
      <td>782,783</td>
      <td>1,068,404</td>
      <td>1,266,999</td>
      <td>1,195,729</td>
      <td>1,207,264</td>
    </tr>
    <tr>
      <td><b>Organic Search Traffic</b></td>
      <td>23.7% <span class="negative">(-40%)</span></td>
      <td>39.3% <span class="negative">(-33%)</span></td>
      <td>58.4% <span class="negative">(-19%)</span></td>
      <td>72% <span class="negative">(-11%)</span></td>
      <td>81% <span class="negative">(-9.1%)</span></td>
      <td>90% <span class="positive">(+1.1%)</span></td>
      <td>89% <span class="positive">(+4.7%)</span></td>
      <td>85%</td>
    </tr>
    <tr>
      <td><b>Sessions via Social Referral</b></td>
      <td>17,588 <span class="positive">(+47%)</span></td>
      <td>11,939 <span class="negative">(-20%)</span></td>
      <td>14,839 <span class="negative">(-7%)</span></td>
      <td>15,883<sup>*</sup> <span class="negative">(-67%)</span></td>
      <td>48,018 <span class="positive">(+3,960%)</span></td>
      <td>11,346 <span class="positive">(+2%)</span></td>
      <td>13,840 <span class="positive">(+24%)</span></td>
      <td>11,163</td>
    </tr>
  </tbody>
</table>
</div>

<small>* This page previously listed 56,327 social sessions for 2023. GA4 shows 15,883 for that year, so the number was corrected in December 2026.</small>

<p>The share of sessions coming from organic search (unpaid results on Google and other search engines) is the most revealing row in this table. It dropped from 90% in 2021 to 39% in 2025 and 24% in 2026. Because percentages can be misleading when the total is changing, the following table shows the actual session counts, split into organic search and everything else:</p>

<div class="tableScroll wrapText">
<table>
  <thead>
    <tr>
      <th><b>Year</b></th>
      <th><b>Total sessions</b></th>
      <th><b>From organic search</b></th>
      <th><b>From everywhere else</b></th>
    </tr>
  </thead>
  <tbody>
    <tr><td>2026</td><td>393,565</td><td>93,324</td><td>300,241</td></tr>
    <tr><td>2025</td><td>339,557</td><td>133,276</td><td>206,281</td></tr>
    <tr><td>2024</td><td>426,021</td><td>248,583</td><td>177,438</td></tr>
    <tr><td>2023</td><td>782,783</td><td>563,604</td><td>219,179</td></tr>
    <tr><td>2022</td><td>1,068,404</td><td>865,407</td><td>202,997</td></tr>
    <tr><td>2021</td><td>1,266,999</td><td>1,140,299</td><td>126,700</td></tr>
  </tbody>
</table>
</div>

<p>Most of the drop came from search. By 2025, organic search sessions had fallen <b>88%</b> from their 2021 peak, while sessions from everywhere else (direct visits, the newsletter, LinkedIn, and links from other sites) fell only 6% between 2023 and 2025. Because search used to make up 90% of total visits, losing it accounts for most of the decline in the overall charts.</p>

<p>The "everywhere else" column makes it look like that group has grown since 2021, but the two tracking tools sort visits differently. Universal Analytics counted about 203,000 sessions from everywhere else in 2022, while GA4 counted about 262,000 for the same year. When you compare only the GA4 years, the non-search audience has gotten smaller too, just not as much. See <a href="#ai_site_alive">Whether the site is dead</a> for those numbers.</p>

<p>In 2026, organic search fell another 30%, putting it 92% below the 2021 peak. The jump in the "everywhere else" column for 2026 is inflated by bots, since most automated visits show up as direct traffic. With China and Singapore removed, sessions from everywhere else still grew about 21%, from 179,302 to 217,537. However, the reading time from those sessions fell about 13%, so much of that growth is probably also from bots.</p>

<p>Referrals from AI assistants aren't making up for the lost search clicks. Sessions from ChatGPT, Gemini, Claude, Perplexity, and similar tools fell from about 6,600 in 2025 to about 4,400 in 2026. ChatGPT referrals dropped by half, from 5,039 to 2,517, while Gemini and Claude referrals more than doubled from a small starting point.</p>

<p>Social referrals follow a separate trend that isn't related to AI. I purposely left Twitter a couple of years ago when Elon Musk became more political and controlling, and I decided to focus on LinkedIn instead. In October 2025, I also started adding <a href="/blog/disabled-commento-service-uselinkedin-instead">Comment on LinkedIn buttons</a> to my posts. That's the main reason LinkedIn traffic is up. LinkedIn sent about 300 sessions a month during the first nine months of 2025, and it has averaged about 1,200 a month since then. For the full year, LinkedIn went from 6,318 sessions in 2025 to 14,221 in 2026, while referrals from Reddit and Medium declined.</p>

<p>Leaving Twitter didn't cost the site much traffic. Twitter sent 3,735 sessions in 2022, compared to 8,235 from LinkedIn that same year. The high social number in 2022 came mostly from Hacker News, which sent about 32,500 sessions, most of them in June.</p>


<h2 id="top_pages">Top 30 pages</h2>

<p>The blog home page and the API documentation course landing page are still the most visited pages, aside from the "Page Not Found" page. Below them, the list changed quite a bit. Eleven of the 30 pages were new in 2026, and most of those are about AI, agents, or skills. The API course has seven pages in the list, including its landing page, compared to about a dozen in 2025.</p>

<p>The older lookup and tutorial pages kept falling. The post on the ideal number of slides lost another 64%. The page on accessing a specific JSON value went from 5.7K views to 1.4K, which drops it out of the list.</p>

<div class="tableScroll wrapText">
<table>
  <col width="55%">
  <col width="13%">
  <col width="13%">
  <col width="19%">
  <thead>
  <tr>
    <th>Page</th>
    <th>2026 views</th>
    <th>2025 views</th>
    <th>Change vs. 2025</th>
  </tr>
  </thead>
  <tbody>
  <tr>
    <td><a href="/">I&#x27;d Rather Be Writing blog</a></td>
    <td>54K</td>
    <td>45K</td>
    <td><span class="positive">+20.6%</span></td>
  </tr>
  <tr>
    <td><a href="/404.html">Page Not Found</a></td>
    <td>26K</td>
    <td>6.9K</td>
    <td><span class="negative">+275.2%</span></td>
  </tr>
  <tr>
    <td><a href="/learnapidoc/">Documenting APIs: A guide for technical writers and engineers</a></td>
    <td>23K</td>
    <td>29K</td>
    <td><span class="negative">-20.9%</span></td>
  </tr>
  <tr>
    <td><a href="/blog/chunking-content-for-mcp-ingestion-agent-readability">Chunking your content for agent readability</a></td>
    <td>6.3K</td>
    <td>&mdash;</td>
    <td><span class="neutral">New in 2026</span></td>
  </tr>
  <tr>
    <td><a href="/blog/podcast-deaton-anthropic-tw-automation">Orchestrating docs instead of writing them yourself — podcast with Sarah Deaton of Anthropic</a></td>
    <td>5K</td>
    <td>&mdash;</td>
    <td><span class="neutral">New in 2026</span></td>
  </tr>
  <tr>
    <td><a href="/blog/tech-comm-predictions-for-2026">12 predictions for tech comm in 2026</a></td>
    <td>5K</td>
    <td>&mdash;</td>
    <td><span class="neutral">New in 2026</span></td>
  </tr>
  <tr>
    <td><a href="/blog/cyborg-model-emerging-talk">The Emerging Picture of a Changed Profession: Cyborg Technical Writers — Augmented, Not Replaced, by AI</a></td>
    <td>4.9K</td>
    <td>&mdash;</td>
    <td><span class="neutral">New in 2026</span></td>
  </tr>
  <tr>
    <td><a href="/blog/what-is-diataxis-documentation-framework">What is Diátaxis and should you be using it with your documentation?</a></td>
    <td>4.4K</td>
    <td>4.7K</td>
    <td><span class="negative">-5.6%</span></td>
  </tr>
  <tr>
    <td><a href="/blog/will-tech-writers-survive-ai-academics-nupoor-jeremy">Will tech writers survive AI? Perspectives from two professors, Nupoor Ranade and Jeremy Merritt</a></td>
    <td>3.8K</td>
    <td>&mdash;</td>
    <td><span class="neutral">New in 2026</span></td>
  </tr>
  <tr>
    <td><a href="/blog/review-harari-nexus-scms-and-alien-intelligence">Review of Yuval Noah Harari&#x27;s &quot;Nexus&quot; — and why we don&#x27;t need self-correcting mechanisms for &quot;alien intelligence&quot;</a></td>
    <td>3.6K</td>
    <td>1K</td>
    <td><span class="neutral">Published late 2025</span></td>
  </tr>
  <tr>
    <td><a href="/learnapidoc/docapis_overview.html">Course overview (API documentation course)</a></td>
    <td>3.5K</td>
    <td>2.7K</td>
    <td><span class="positive">+30.8%</span></td>
  </tr>
  <tr>
    <td><a href="/learnapidoc/docapis_introtoapis.html">Chapter 1: Introduction to REST APIs</a></td>
    <td>3.4K</td>
    <td>4.2K</td>
    <td><span class="negative">-19.1%</span></td>
  </tr>
  <tr>
    <td><a href="/blog/book-review-if-anyone-builds-it-everyone-dies">Book review of &#x27;If Anyone Builds It, Everyone Dies&#x27;—why AI doom isn&#x27;t as visceral as nuclear war</a></td>
    <td>3.4K</td>
    <td>&mdash;</td>
    <td><span class="neutral">New in 2026</span></td>
  </tr>
  <tr>
    <td><a href="/blog/2027-roadmap-docs-for-agents">A 2027 roadmap for technical writers: designing docs and products for agents</a></td>
    <td>3.3K</td>
    <td>&mdash;</td>
    <td><span class="neutral">New in 2026</span></td>
  </tr>
  <tr>
    <td><a href="/blog/all-about-skills-intro">Tom&#x27;s opinionated guide to skill building 101</a></td>
    <td>3.3K</td>
    <td>&mdash;</td>
    <td><span class="neutral">New in 2026</span></td>
  </tr>
  <tr>
    <td><a href="/ai-book-club/">AI Book Club: A Human in the Loop</a></td>
    <td>3.3K</td>
    <td>5.1K</td>
    <td><span class="negative">-35.6%</span></td>
  </tr>
  <tr>
    <td><a href="/blog/book-review-empire-of-ai-karen-hao">Book review of &#x27;Empire of AI: Dreams and Nightmares in Sam Altman&#x27;s OpenAI&#x27; by Karen Hao</a></td>
    <td>3.2K</td>
    <td>1.8K</td>
    <td><span class="neutral">Published late 2025</span></td>
  </tr>
  <tr>
    <td><a href="/aboutme/">Tom Johnson</a></td>
    <td>3K</td>
    <td>3.3K</td>
    <td><span class="negative">-7.8%</span></td>
  </tr>
  <tr>
    <td><a href="/blog/internal-skills-release-docs">Developing internal skills for recurring documentation processes like release notes</a></td>
    <td>3K</td>
    <td>&mdash;</td>
    <td><span class="neutral">New in 2026</span></td>
  </tr>
  <tr>
    <td><a href="/learnapidoc/docapis_intro_to_rest_api_doc.html">Introduction to REST API documentation</a></td>
    <td>2.9K</td>
    <td>3.7K</td>
    <td><span class="negative">-20.8%</span></td>
  </tr>
  <tr>
    <td><a href="/ai/skills.html">Agent skills (course)</a></td>
    <td>2.9K</td>
    <td>&mdash;</td>
    <td><span class="neutral">New in 2026</span></td>
  </tr>
  <tr>
    <td><a href="/2018/10/15/ideal-number-of-slides-for-an-hour-long-presentations/">The ideal number of slides for an hour-long presentation, and other thoughts on preparing slides</a></td>
    <td>2.8K</td>
    <td>7.8K</td>
    <td><span class="negative">-64.1%</span></td>
  </tr>
  <tr>
    <td><a href="/ai/prompt-engineering.html">Prompt engineering for tech comm*</a></td>
    <td>2.7K</td>
    <td>2.9K</td>
    <td><span class="negative">-7.4%</span></td>
  </tr>
  <tr>
    <td><a href="/learnapidoc/docapis_what_is_a_rest_api.html">What is a REST API?</a></td>
    <td>2.7K</td>
    <td>3.4K</td>
    <td><span class="negative">-20.8%</span></td>
  </tr>
  <tr>
    <td><a href="/blog/10-principles-of-cyborg-technical-writer">10 principles of the cyborg technical writer</a></td>
    <td>2.7K</td>
    <td>&mdash;</td>
    <td><span class="neutral">New in 2026</span></td>
  </tr>
  <tr>
    <td><a href="/blog/book-review-co-intelligence-mollick">Book review of &quot;Co-Intelligence: Living and Working with AI&quot; by Ethan Mollick</a></td>
    <td>2.6K</td>
    <td>388</td>
    <td><span class="neutral">Published late 2025</span></td>
  </tr>
  <tr>
    <td><a href="/learnapidoc/pubapis_swagger.html">Swagger UI tutorial</a></td>
    <td>2.4K</td>
    <td>2.8K</td>
    <td><span class="negative">-16.5%</span></td>
  </tr>
  <tr>
    <td><a href="/ai/index.html">AI courses hub</a></td>
    <td>2.3K</td>
    <td>2.2K</td>
    <td><span class="positive">+2.8%</span></td>
  </tr>
  <tr>
    <td><a href="/learnapidoc/docendpoints.html">Chapter 3: Documenting API endpoints</a></td>
    <td>2.3K</td>
    <td>4K</td>
    <td><span class="negative">-43.6%</span></td>
  </tr>
  <tr>
    <td><a href="/blog/movemate-review-standing-board">Movemate standing board review — fixing your back, legs from sedentary decline from a tech job</a></td>
    <td>2.3K</td>
    <td>2.4K</td>
    <td><span class="negative">-4.8%</span></td>
  </tr>
  </tbody>
</table>
</div>

<small>* The prompt engineering page includes 783 views from a single automated client in December. Without them, the page had about 1.9K views, down 34%.</small>

<p>Views of the "Page Not Found" page nearly quadrupled, from 6.9K to 26K. Those views are spread across almost 10,000 different URLs, and most of the URLs were only requested a few times. That pattern looks more like crawlers guessing at addresses than readers following broken links, although some are real pages that moved or were removed.</p>

<h2 id="what_changed_2026">What changed in 2026</h2>

<p>The following points summarize how 2026 compares to the earlier trends:</p>

<ul>
  <li><b>Visits were flat, but reading time fell.</b> Without China and Singapore, page views were up 0.5% and sessions were down 0.6%. However, total reading time fell 18%, compared to a 30% drop the year before. The decline has slowed, but it hasn't stopped.</li>
  <li><b>Search kept shrinking.</b> Organic search sessions fell 30%, and search now accounts for less than a quarter of all sessions.</li>
  <li><b>LinkedIn more than doubled.</b> Direct traffic also grew, but people probably don't account for much of that growth, because the total reading time from direct visits went down.</li>
  <li><b>New posts drew more of the views.</b> There were 68 posts in 2026, up from 57 in 2025, and ten of them made the top 30 list.</li>
  <li><b>Engagement time fell.</b> Even without China and Singapore, the average went from 1:22 to 1:03 per user. This is the least encouraging number for 2026. It might reflect more undetected bots, shorter visits from social links, or people reading less.</li>
</ul>

<p>Raw totals in Google Analytics are now harder to trust than they were a few years ago. From here on, total reading time is probably a better measure than page views, sessions, or users, because bots don't add much to it.</p>

<h2 id="what_it_means">What I make of the decline</h2>

<p>This section looks at why traffic fell between 2023 and 2025, and which metrics I still find useful.</p>

<h3>Publishing less explained part of the drop</h3>

<p>Before blaming all of this on AI, there is a simpler factor to account for. Traffic on this site has always tracked how often I publish, and I posted less after 2023: 81 posts in 2023, 60 in 2024, and 57 in 2025. Fewer posts mean fewer new pages in search results, fewer newsletter issues, fewer links from other sites, and fewer reasons for regular readers to check back.</p>

<p>However, the numbers don't match up closely enough for publishing volume to be the main cause. From 2023 to 2024, posts dropped about 26% while sessions dropped 46%. From 2024 to 2025, posts were nearly flat (-5%) while sessions fell another 20%. Publishing less played a role, but it doesn't explain why older pages lost so much of their search traffic.</p>

<h3>Lookup and tutorial pages dropped the most</h3>

<p>To see what kind of content lost the most traffic, I grouped my top 30 pages from 2025 into five categories. The categories are rough, but the pattern is clear:</p>

<table>
  <col width="55%">
  <col width="45%">
  <thead>
    <tr>
      <th><b>Type of page</b></th>
      <th><b>Average change, 2024 to 2025</b></th>
    </tr>
  </thead>
  <tbody>
    <tr><td>Destination pages (blog home, author page, course landing)</td><td><span class="negative">-5%</span></td></tr>
    <tr><td>Conceptual explainers ("What is a REST API?")</td><td><span class="negative">-32%</span></td></tr>
    <tr><td>Essays and opinion pieces</td><td><span class="negative">-47%</span></td></tr>
    <tr><td>Step-by-step how-tos</td><td><span class="negative">-54%</span></td></tr>
    <tr><td>Pure lookups ("Access and print a specific JSON value")</td><td><span class="negative">-64%</span></td></tr>
  </tbody>
</table>

<p>Pages that answer a quick, specific question dropped the sharpest. Questions like "How do I access a JSON value" or "What's the ideal number of slides for a presentation" are easy for a chatbot or AI Overview to answer directly, so people no longer click through to a blog post. By contrast, my blog home page grew 2.3% in 2025 and my author page stayed flat. Pages that people visit on purpose held up well.</p>

<h3>How returning readers behaved</h3>

<p>Between 2023 and 2025, visitors who did come to the site behaved much the same as before. Page views per session rose slightly from 1.27 in 2023 to 1.34 in 2025, sessions per user stayed around 1.5, and average engagement time stayed roughly in the same range. (Engagement time did drop in 2026, though it's hard to tell how much of that is from undetected bots versus shorter visits.)</p>

<p>In other words, the people who come still read about as much per visit, but there are fewer of them. Most of the loss was one-time search visitors. However, the number of returning visitors who don't come from search also fell, from 22,517 in 2023 to 14,449 in 2025 and 12,579 in 2026.</p>

<h3>Reach that Google Analytics can't measure</h3>

<p>My API documentation course was likely part of the training data for major AI assistants, and it still gets cited and summarized in AI responses that never show up in Google Analytics. That means page views are no longer a reliable stand-in for how many people the content reaches.</p>

<h3>Which numbers I watch now</h3>

<p>Based on these trends, here are the metrics I pay the most attention to now:</p>

<ul>
  <li><b>Traffic from everywhere except search.</b> This tracks the audience that chose to visit the site directly or through links. Reading time works better than sessions here, since bots inflate the session count.</li>
  <li><b>Destination pages.</b> Visits to the blog home page, the course landing pages, and my author page show whether core readership is holding steady.</li>
  <li><b>Newsletter subscribers.</b> This number isn't tracked in Google Analytics, but it's a direct measure of people who signed up to read my posts without a search engine or social platform in the middle. There are currently about 6,800 subscribers. For details, see <a href="/newsletter-stats/">Newsletter stats</a>.</li>
  <li><b>Total reading time and returning visitors.</b> These show whether people are spending time on the site and coming back, and bots have less effect on them than on the other numbers.</li>
</ul>

<p>I put much less weight on total page views (which mostly reflect changes in Google Search and bot traffic), browser and device breakdowns (which don't affect how I write), and social referrals (which depend on platform algorithms I don't control).</p>

<p>I would also like to include podcast numbers here, but my podcast host only keeps 60 days of download data, and YouTube views don't closely match audio listens, so there isn't a reliable annual total to share. As more of an audience moves to direct channels like a podcast, newsletter, or book club, it becomes harder to measure everything in one dashboard.</p>

<h3>What this means for what I write</h3>

<p>The reference and tutorial material that built this site's traffic now mostly gets surfaced through AI tools rather than bringing visitors directly from Google. I'm glad I wrote it and I'll keep it updated, but I no longer expect it to drive search traffic the way it used to.</p>

<p>The content that still brings people directly to the site is opinion, first-hand experience, analysis, and community projects. That includes the book club, the podcast, and the agent skills course, which are harder to summarize into a quick chatbot answer and give people a reason to visit the site directly.</p>

<h2 id="ai_impact">The impact of AI on website traffic</h2>

<p>How much traffic did AI take away from this site? Does that mean the site is dead? Did AI kill the internet in general? What should people with websites do differently now? This section compares the numbers from before and after ChatGPT, which launched on November 30, 2022, and then looks at how site owners are changing their strategies.</p>

<p>In a nutshell, search traffic to this site has fallen about 90% since 2022. AI is probably a major reason, but it isn't the only one, because search traffic was already falling before ChatGPT came out. The site still has readers, though a lot fewer than before. The internet isn't dead either, but it's much harder for a website to depend on visitors from Google. For most websites, the strategy is shifting from ranking well in Google to building an audience that comes back without it.</p>

<h3 id="ai_before_after">Search traffic before and after ChatGPT</h3>

<p>The following table compares the same month each year, starting with the last month before ChatGPT. Overall, search sessions in November 2026 were 92% lower than in November 2022.</p>

<div class="tableScroll wrapText">
<table>
  <thead>
    <tr>
      <th><b>Month</b></th>
      <th><b>Sessions from organic search</b></th>
      <th><b>AI tools at the time</b></th>
    </tr>
  </thead>
  <tbody>
    <tr><td>November 2022</td><td>68,379</td><td>Before ChatGPT</td></tr>
    <tr><td>November 2023</td><td>30,823 <span class="negative">(-55%)</span></td><td>ChatGPT had been out for a year</td></tr>
    <tr><td>November 2024</td><td>17,861 <span class="negative">(-42%)</span></td><td>Google had added AI Overviews to US search results in May</td></tr>
    <tr><td>November 2025</td><td>7,872 <span class="negative">(-56%)</span></td><td>AI Overviews had expanded to more searches and countries</td></tr>
    <tr><td>November 2026</td><td>5,423 <span class="negative">(-31%)</span></td><td>AI answers were a routine part of search</td></tr>
  </tbody>
</table>
</div>

<h3 id="ai_share">How much of the drop came from AI</h3>

<p>AI can't explain the whole drop. Search sessions averaged about 89,000 a month from January through May 2022, and they were already down to about 68,000 by November, before ChatGPT existed. For the full year, search traffic fell 24% from 2021 to 2022. I also published about half as many posts in 2021 as in 2020, which might have contributed.</p>

<p>One rough way to estimate the effect of AI is to ask what would have happened if search traffic had kept falling at that same 24% a year. In that case, the site would have had about 300,000 search sessions in 2026. It had about 93,000, which is roughly 70% lower. AI is the most likely reason for much of that gap, but Google also changed how it ranks pages during those years, and the analytics can't separate the two.</p>

<p>Other research points in the same direction:</p>

<ul>
  <li>In a <a href="https://www.promarket.org/2026/08/17/how-to-preserve-the-online-information-ecosystem-in-the-presence-of-google-ai-overviews/">field experiment</a> with more than 1,000 people, clicks to other websites fell 39.8% when an AI Overview appeared in the search results.</li>
  <li><a href="https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/">Pew Research Center</a> found that people clicked a regular search result in 8% of visits that had an AI summary, compared to 15% of visits without one.</li>
  <li><a href="https://chartbeat.com/resources/articles/pageviews-down-ai-impact/">Chartbeat</a> found that search traffic over two years fell 60% for small sites, 47% for medium sites, and 22% for large sites. This site falls in the small group (1,000 to 10,000 page views a day), and its search sessions fell 76% from 2023 to 2025.</li>
</ul>

<p>Google disagrees with this picture. In August 2025, it said that <a href="https://blog.google/products/search/ai-search-driving-more-queries-higher-quality-clicks/">total clicks from search to websites were "relatively stable"</a> compared to the year before, although some sites were getting less traffic and others more.</p>

<h3 id="ai_site_alive">Is this site dead?</h3>

<p>The site isn't dead, but it's much smaller. The following table uses GA4 data only and leaves out China and Singapore. It shows total reading time, since bots don't add much to it:</p>

<div class="tableScroll wrapText">
<table>
  <thead>
    <tr>
      <th><b>Year</b></th>
      <th><b>Hours read, from search</b></th>
      <th><b>Hours read, from everywhere else</b></th>
      <th><b>Returning visitors not from search</b></th>
    </tr>
  </thead>
  <tbody>
    <tr><td>2026</td><td>1,847 <span class="negative">(-22%)</span></td><td>1,936 <span class="negative">(-13%)</span></td><td>12,579 <span class="negative">(-13%)</span></td></tr>
    <tr><td>2025</td><td>2,376 <span class="negative">(-40%)</span></td><td>2,233 <span class="negative">(-15%)</span></td><td>14,449 <span class="negative">(-21%)</span></td></tr>
    <tr><td>2024</td><td>3,936 <span class="negative">(-49%)</span></td><td>2,628 <span class="negative">(-20%)</span></td><td>18,258 <span class="negative">(-19%)</span></td></tr>
    <tr><td>2023</td><td>7,749 <span class="negative">(-38%)</span></td><td>3,282 <span class="negative">(-41%)</span></td><td>22,517 <span class="negative">(-33%)</span></td></tr>
    <tr><td>2022</td><td>12,524</td><td>5,588</td><td>33,572</td></tr>
  </tbody>
</table>
</div>

<p>People still spent about 3,800 hours reading the site in 2026, or more than 10 hours a day. Ten of the top 30 pages were posts written that year, and the newsletter has about 6,800 subscribers. For a blog about technical writing, that's still a good audience.</p>

<p>However, the non-search audience has also dropped by almost two thirds since 2022, so the loss isn't limited to people looking for quick answers. Search was probably how many regular readers first found the site. With fewer people arriving that way, fewer of them become regular readers later. (Returning visitors are also undercounted, since browsers delete cookies and people switch devices.)</p>

<h3 id="ai_internet_dead">Did AI kill the internet?</h3>

<p>AI didn't kill the internet, but it has badly damaged the way many websites worked. For years, a site could publish free pages, get visitors from Google, and make money from those visitors through ads, sales, or leads. Now AI tools can answer many questions using the information on those pages, and fewer people click through to the site. The sites hurt most are probably the ones that need a steady supply of search visitors to pay their bills.</p>

<p>People haven't stopped using the internet, though. Cloudflare, which handles traffic for a large number of websites, reported that <a href="https://blog.cloudflare.com/radar-2026-year-in-review/">bots made 60% of the requests for web pages on its network in 2026</a>. However, requests from people still grew 27% on sites with steady traffic. In other words, bots are now the majority because their numbers grew faster, not because people left. (The 27% doesn't say much about sites like this one, where traffic has been falling.) Chartbeat also found that visits from social media, direct traffic, and links from other sites were mostly stable over two years, and that search was the exception.</p>

<p>The content is changing too. The Pew Research Center checked a sample of 10,000 English-language web pages from July 2026 and found that <a href="https://www.pewresearch.org/data-labs/2026/08/20/how-much-of-the-internet-is-written-with-ai/">10% showed significant signs of AI authorship</a>. For pages published after ChatGPT came out, it was more than a third. This analytics page is one more example.</p>

<p>The bigger risk might come later. If publishing free pages no longer pays, fewer people might do it, and AI tools would then have less new information to draw from. It's too early to know whether that will happen.</p>

<h3 id="ai_strategy">How website strategies are changing</h3>

<p>Is the answer to get more newsletter subscribers, or to stop relying on organic search? It's a bit of both. Some of the best evidence comes from news publishers, who face the same problem on a larger scale. The Reuters Institute <a href="https://reutersinstitute.politics.ox.ac.uk/journalism-media-and-technology-trends-and-predictions-2026">surveyed 280 media leaders</a> about their plans for 2026. The scores below are the percentage who plan to do more of something minus the percentage who plan to do less.</p>

<ul>
  <li><b>Relying less on search.</b> Publishers expect search traffic to fall another 43% over three years, and they plan to put less effort into traditional search optimization (-25).</li>
  <li><b>Building a direct audience.</b> Newsletters, podcasts, events, and communities give people a way to come back without a search engine. Community-building efforts such as live events scored +75.</li>
  <li><b>Writing what a chatbot can't easily summarize.</b> Publishers plan more original reporting (+91), analysis (+82), and opinion (+55). They plan less service journalism (-42) and evergreen content (-32), which are the closest match to the lookup and tutorial pages that lost the most traffic here.</li>
  <li><b>Choosing social platforms more carefully.</b> YouTube scored +74 and LinkedIn scored +40, while X scored -52. A platform can change its algorithm at any time, though, so it's better for finding readers than for keeping them.</li>
  <li><b>Getting content into AI answers.</b> Distribution through AI platforms scored +61. This helps your ideas reach people, but it doesn't bring many visits. Chartbeat found that chatbots account for less than 1% of page views across its network.</li>
</ul>

<h3 id="ai_this_site">What this means for this site</h3>

<p>In some ways, I think this blog has survived because it has always been a side project. I sell some ad space, but I'm not trying to bring in visitors and convert them into paying customers. The blog's purpose is to reinforce my expertise and support my professional reputation. As such, it likely doesn't matter much that organic traffic is down, and getting that traffic back might not help me.</p>

<p>This is also why the move to LinkedIn is important. LinkedIn is a professional network, and this is a professional writing blog, so sharing posts there reinforces the purpose of the blog.</p>

<p>However, a reputation still depends on new people finding the work, and the number of returning readers has gone down along with search. A newsletter is probably the best way to keep readers, because no search engine or social platform sits in between, but it doesn't find new readers by itself. About 460 people reached the signup confirmation page in 2026, compared to 710 in 2025, so signups have been falling along with traffic. In other words, the site needs two things. It needs places where new people can discover it, such as LinkedIn, the podcast, talks, and links from other sites, and it needs a clear way for those people to subscribe once they arrive.</p>

<p>For 2027, the most useful number to watch might be new subscribers per month, which averaged about 40 in 2026. If that number goes up while search keeps falling, the strategy is working.</p>

<h2 id="analytical_posts">Previous posts analyzing site analytics</h2>
<p>For more details about analytics, see the following posts. These posts expand on audience interests and demographics.</p>
<ul>
   <li>2023 - <a href="/blog/site-analytics-for-2023">My site analytics for 2023</a></li>
   <li>2022 - <a href="/blog/site-analytics-2022">Meandering thoughts on my 2022 site analytics</a></li>
   <li>2021 — <a href="/blog/2021-site-analytics-reflections">Site analytics for 2021</a></li>
   <li>2020 — <a href="/blog/site-analytics-reflections/">Site analytics for 2020 – trends, reflections, and thoughts</a></li>
   <li>2019 — <a href="/blog/reflections-on-site-analytics-for-2019/">Reflections on my 2019 site analytics</a></li>
   <li>2018 — <a href="/2019/01/14/site-analytics-from-2018-59-percent-traffic-going-to-api-doc-site/">Site analytics from Jan 1 to Dec 31, 2018 – are more engineers writing docs now?</a></li>
   <li>2017 — <a href="/2018/01/11/comprehensive-metrics-for-idratherbewriting-in-2017">Unexpected realizations after a comprehensive review of my 2017 site metrics</a></li>
   <li>2016 — <a href="/2016/01/01/analyzing-top-posts-trends-on-idratherbewriting-blog/">Analyzing top posts on my blog during 2015 —- Deciding between brand versus readership</a></li>
   <li>2015 — <a href="/2015/01/05/top-10-posts-podcasts-tweets-of-2014-and-what-it-all-means/">Top 10 posts, podcasts, tweets of 2014 – and what it all means</a></li>
</ul>
{% include ads.html %}

<style>
/* Negative value styling */
.negative {
  font-size: 0.8em; /* Smaller font size */
  color: red; /* Green text color */
}

/* Positive value styling */
.positive {
  font-size: 0.8em; /* Smaller font size */
  color: green; /* Red text color */
}

.neutral {
  font-size: 0.8em;
}

 [data-bs-toggle="tooltip"] {
    font-style: italic;
    border-bottom: 1px dotted;
    color: #444;
  }
table thead>tr>th {
text-align: left;
text-transform: none;
}

table {
min-width: 80%;
}

/* Seven years of data is wider than the content column on smaller screens. */
.tableScroll {
  overflow-x: auto;
  margin-bottom: 20px;
}

.tableScroll table {
  /* table.scss sets `table-layout: fixed` globally, which forces every column to
     the same width and makes cells overlap once there are this many years.
     Sizing to content instead lets the container scroll. */
  table-layout: auto;
  width: max-content;
  min-width: 100%;
  white-space: nowrap;
}

/* Page titles need to wrap; only the short year values should stay on one line. */
.tableScroll.wrapText table {
  width: 100%;
  white-space: normal;
}

</style>
