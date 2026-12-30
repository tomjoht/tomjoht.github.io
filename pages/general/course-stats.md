---
title: Course stats
permalink: /course-stats/
type: page
last-modified: 2026-12-29
---

This report looks at how the [API documentation course](/learnapidoc/) and the [AI courses](/ai/) are doing, why people still buy the PDF, and [what to do next](#strategies).

The numbers for 2026 go through December 28. They leave out visits from China and Singapore, because most of that traffic looks like bots, so they don't match the totals on the [Site analytics](/analytics/) page. For more details, see [Where the numbers come from](#method).

This report is AI-generated. Claude put it together from Google Analytics, YouTube Analytics, and screenshots of my Buy Me a Coffee sales.
{: .aiNote}

{{site.data.alerts.note}}There are five reports about this site's audience. This page covers the courses. The <a href="/analytics/">Site analytics</a> page covers people who visit the site, the <a href="/newsletter-stats/">Newsletter stats</a> page covers the email newsletter, the <a href="/podcast-stats/">Podcast stats</a> page covers the podcast, and the <a href="/agent-traffic/">Agent traffic report</a> covers AI agents, crawlers, and other bots.{{site.data.alerts.end}}

* TOC
{:toc}

## Main findings {#findings}

People still spend much more time on the API course than on the AI courses:

<div class="trafficGraphic">
  <p class="trafficTitle"><b>Time spent on the courses in 2026: 2,467 hours</b></p>
  <p class="chartKey"><span><span class="swatch people"></span>API lessons: 1,627 hours</span><span><span class="swatch unclear"></span>API workshop videos: 612 hours</span><span><span class="swatch scanner"></span>AI lessons: 228 hours</span></p>
  <div class="trafficBar" role="img" aria-label="Bar showing time spent on the courses: API lessons 66%, API workshop videos 25%, AI lessons 9%.">
    <span class="seg people" style="flex-grow: 1627">66%</span>
    <span class="seg unclear" style="flex-grow: 612">25%</span>
    <span class="seg scanner" style="flex-grow: 228">9%</span>
  </div>
  <p class="trafficCaption">The lessons are pages on this site, and the videos are recordings of older workshops on YouTube.</p>
</div>

The following are the main findings:

* **The API course has lost most of its traffic.** It had 111,492 page views in 2026, which is 92% fewer than in 2021. Even so, it still accounts for 27% of the site's page views and 43% of its reading time.
* **The remaining readers are more committed.** Returning readers account for 74% of the reading time on the API course, up from 49% in 2023.
* **PDF sales peaked after traffic did.** The course had the most page views from 2019 to 2021. The PDF went on sale at the end of 2021, and it earned the most in 2024. It still sells about four or five copies a month.
* **The AI courses haven't caught on in the same way.** Together they had 21,223 page views in 2026, which is 19% of the API course's total.
* **Individual posts about AI do better than AI lessons.** One [introductory post about skills](/blog/all-about-skills-intro) got 3,188 page views, while the entire 11-page course on skills got 4,819.

## The API course {#api}

### Page views by year {#api_years}

<div class="trafficGraphic">
  <p class="trafficTitle"><b>Page views for the API course each year</b></p>
  <div class="hbars years">
    <div class="hbar"><span class="hbarName">2018</span><span class="pairTrack"><span class="pairBar context" style="width: 50.3%"></span>916,043</span></div>
    <div class="hbar"><span class="hbarName">2019</span><span class="pairTrack"><span class="pairBar context" style="width: 78.0%"></span>1,421,657</span></div>
    <div class="hbar"><span class="hbarName">2020</span><span class="pairTrack"><span class="pairBar context" style="width: 74.7%"></span>1,361,078</span></div>
    <div class="hbar"><span class="hbarName">2021</span><span class="pairTrack"><span class="pairBar context" style="width: 77.8%"></span>1,417,883</span></div>
    <div class="hbar"><span class="hbarName">2022</span><span class="pairTrack"><span class="pairBar focus" style="width: 57.0%"></span>1,039,367</span></div>
    <div class="hbar"><span class="hbarName">2023</span><span class="pairTrack"><span class="pairBar focus" style="width: 32.9%"></span>599,568</span></div>
    <div class="hbar"><span class="hbarName">2024</span><span class="pairTrack"><span class="pairBar focus" style="width: 14.4%"></span>262,542</span></div>
    <div class="hbar"><span class="hbarName">2025</span><span class="pairTrack"><span class="pairBar focus" style="width: 8.7%"></span>158,029</span></div>
    <div class="hbar"><span class="hbarName">2026</span><span class="pairTrack"><span class="pairBar focus" style="width: 6.1%"></span>111,492</span></div>
  </div>

  <p class="trafficCaption">The gray years come from my earlier <a href="/blog/reflections-on-site-analytics-for-2019/">analytics posts</a>, which used an older version of Google Analytics that counts a little differently.</p>
</div>

Traffic was highest from 2019 to 2021, and it was already falling before ChatGPT came out at the end of November 2022. The largest drops came after that, in 2023 and 2024.

### How this compares with Stack Overflow {#stackoverflow}

Stack Overflow is a useful comparison because developers used it in a similar way, to look up answers to technical questions. The following graphic sets both to 100 in 2021 and shows how much remained each year:

<div class="trafficGraphic">
  <p class="trafficTitle"><b>API course and Stack Overflow, where 2021 is 100</b></p>
  <p class="chartKey"><span><span class="swatch focus"></span>Page views for the API course</span><span><span class="swatch context"></span>New questions on Stack Overflow</span></p>
  <svg class="lineChart small" viewBox="0 14 520 232" role="img" aria-label="Line chart. 2021: course 100, Stack Overflow 100; 2022: course 73, Stack Overflow 87; 2023: course 42, Stack Overflow 51; 2024: course 19, Stack Overflow 26; 2025: course 11, Stack Overflow 7; 2026: course 8, Stack Overflow 1.">
    <line class="grid" x1="46" x2="480" y1="220" y2="220"/><text class="ax" x="40" y="224" text-anchor="end">0</text>
    <line class="grid" x1="46" x2="480" y1="172" y2="172"/><text class="ax" x="40" y="176" text-anchor="end">25</text>
    <line class="grid" x1="46" x2="480" y1="125" y2="125"/><text class="ax" x="40" y="129" text-anchor="end">50</text>
    <line class="grid" x1="46" x2="480" y1="78" y2="78"/><text class="ax" x="40" y="82" text-anchor="end">75</text>
    <line class="grid" x1="46" x2="480" y1="30" y2="30"/><text class="ax" x="40" y="34" text-anchor="end">100</text>
    <path class="ln context" d="M70,30.0 L142,54.7 L214,122.5 L286,170.7 L358,206.5 L430,217.4"/>
    <path class="ln focus" d="M70,30.0 L142,80.7 L214,139.7 L286,184.8 L358,198.8 L430,205.1"/>
    <circle class="dot context" cx="70" cy="30.0" r="4.5"/>
    <circle class="dot context" cx="142" cy="54.7" r="4.5"/><text class="lab" x="142" y="44.7" text-anchor="middle">87</text>
    <circle class="dot context" cx="214" cy="122.5" r="4.5"/><text class="lab" x="214" y="112.5" text-anchor="middle">51</text>
    <circle class="dot context" cx="286" cy="170.7" r="4.5"/><text class="lab" x="286" y="160.7" text-anchor="middle">26</text>
    <circle class="dot context" cx="358" cy="206.5" r="4.5"/><text class="lab" x="347" y="214.5" text-anchor="end">7</text>
    <circle class="dot context" cx="430" cy="217.4" r="4.5"/><text class="lab" x="442" y="221.9">1</text>
    <circle class="dot focus" cx="70" cy="30.0" r="4.5"/>
    <circle class="dot focus" cx="142" cy="80.7" r="4.5"/><text class="lab" x="142" y="98.7" text-anchor="middle">73</text>
    <circle class="dot focus" cx="214" cy="139.7" r="4.5"/><text class="lab" x="214" y="157.7" text-anchor="middle">42</text>
    <circle class="dot focus" cx="286" cy="184.8" r="4.5"/><text class="lab" x="286" y="202.8" text-anchor="middle">19</text>
    <circle class="dot focus" cx="358" cy="198.8" r="4.5"/><text class="lab" x="358" y="188.8" text-anchor="middle">11</text>
    <circle class="dot focus" cx="430" cy="205.1" r="4.5"/><text class="lab" x="442" y="209.6">8</text>
    <text class="ax" x="70" y="240" text-anchor="middle">2021</text>
    <text class="ax" x="142" y="240" text-anchor="middle">2022</text>
    <text class="ax" x="214" y="240" text-anchor="middle">2023</text>
    <text class="ax" x="286" y="240" text-anchor="middle">2024</text>
    <text class="ax" x="358" y="240" text-anchor="middle">2025</text>
    <text class="ax" x="430" y="240" text-anchor="middle">2026</text>
  </svg>
</div>

Page views for the API course fell 92% from 2021 to 2026, and new questions on Stack Overflow fell 99%. Asking a question isn't the same as viewing a page, so the comparison is only approximate. However, the similar timing suggests that the main cause was a change in how people look up technical information, rather than something wrong with the course.

### Which lessons kept their readers {#lessons}

The lessons that people used to look up a specific answer lost almost all of their traffic. The lessons that introduce the subject lost much less:

<div class="tableScroll">
<table class="agentTable">
  <thead>
    <tr><th><b>Lesson</b></th><th><b>2023</b></th><th><b>2026</b></th><th><b>Share that remains</b></th></tr>
  </thead>
  <tbody>
    <tr><td><a href="/learnapidoc/docapis_access_json_values.html">Access the JSON values</a></td><td>36,090</td><td>1,334</td><td class="barCell"><span class="agentBar" style="width: 2.3%"></span>4%</td></tr>
    <tr><td><a href="/learnapidoc/pubapis_swagger.html">Swagger UI tutorial</a></td><td>50,672</td><td>2,237</td><td class="barCell"><span class="agentBar" style="width: 2.7%"></span>4%</td></tr>
    <tr><td><a href="/learnapidoc/docapis_doc_parameters.html">Parameters</a></td><td>44,058</td><td>2,090</td><td class="barCell"><span class="agentBar" style="width: 2.9%"></span>5%</td></tr>
    <tr><td><a href="/learnapidoc/docapis_install_curl.html">Install curl</a></td><td>15,361</td><td>916</td><td class="barCell"><span class="agentBar" style="width: 3.7%"></span>6%</td></tr>
    <tr><td><a href="/learnapidoc/docapis_introtoapis.html">Chapter 1: Introduction to REST APIs</a></td><td>10,998</td><td>3,340</td><td class="barCell"><span class="agentBar" style="width: 18.8%"></span>30%</td></tr>
    <tr><td><a href="/learnapidoc/">Course home page</a></td><td>49,686</td><td>22,024</td><td class="barCell"><span class="agentBar" style="width: 27.5%"></span>44%</td></tr>
    <tr><td><a href="/learnapidoc/docapis_what_is_a_rest_api.html">What is a REST API?</a></td><td>5,518</td><td>2,674</td><td class="barCell"><span class="agentBar" style="width: 30.0%"></span>48%</td></tr>
    <tr><td><a href="/learnapidoc/docapis_intro_to_rest_api_doc.html">Introduction to REST API documentation</a></td><td>3,200</td><td>2,885</td><td class="barCell"><span class="agentBar" style="width: 55.9%"></span>90%</td></tr>
  </tbody>
</table>
</div>

An AI tool can explain how to install curl or read a JSON value in a few seconds. Someone who wants to learn API documentation from the beginning still seems to want a course.

### Who still reads the course {#readers}

<div class="trafficGraphic">
  <p class="trafficTitle"><b>API course readers, 2023 and 2026</b></p>
  <div class="pairs">
    <div class="pair"><p class="pairTitle"><b>Readers</b></p><div class="pairRow"><span class="pairName">2023</span><span class="pairTrack"><span class="pairBar context" style="width: 72.0%"></span>307,503</span></div><div class="pairRow"><span class="pairName">2026</span><span class="pairTrack"><span class="pairBar focus" style="width: 9.0%"></span>38,402</span></div></div>
    <div class="pair"><p class="pairTitle"><b>Reading time for each reader</b></p><div class="pairRow"><span class="pairName">2023</span><span class="pairTrack"><span class="pairBar context" style="width: 39.2%"></span>1.4 min</span></div><div class="pairRow"><span class="pairName">2026</span><span class="pairTrack"><span class="pairBar focus" style="width: 72.0%"></span>2.5 min</span></div></div>
    <div class="pair"><p class="pairTitle"><b>Reading time that comes from returning readers</b></p><div class="pairRow"><span class="pairName">2023</span><span class="pairTrack"><span class="pairBar context" style="width: 47.8%"></span>49%</span></div><div class="pairRow"><span class="pairName">2026</span><span class="pairTrack"><span class="pairBar focus" style="width: 72.0%"></span>74%</span></div></div>
    <div class="pair"><p class="pairTitle"><b>Visits that come from search engines</b></p><div class="pairRow"><span class="pairName">2023</span><span class="pairTrack"><span class="pairBar context" style="width: 72.0%"></span>82%</span></div><div class="pairRow"><span class="pairName">2026</span><span class="pairTrack"><span class="pairBar focus" style="width: 33.2%"></span>38%</span></div></div>
  </div>
</div>

There are far fewer readers now, but each one stays longer. The 6,731 returning readers are only 18% of the total, and they account for most of the reading time. AI assistants such as ChatGPT sent about 1,500 visits in 2026, which doesn't come close to replacing the visits lost from Google.

## PDF sales {#pdf}

The [PDF version of the course](/learnapidoc/download.html) costs $20, and it has sold 338 copies since December 29, 2021. Buy Me a Coffee doesn't provide sales by month, so the following graphic uses the payouts to my bank account to estimate the trend:

<div class="trafficGraphic">
  <p class="trafficTitle"><b>Average payout for each month</b></p>
  <svg class="lineChart small" viewBox="0 14 520 178" role="img" aria-label="Step chart of average monthly payouts from Buy Me a Coffee between August 2022 and November 2026. The average was 141 dollars a month in 2023, 192 in 2024, 105 in 2025, and 109 in 2026.">
    <line class="grid" x1="46" x2="480" y1="170" y2="170"/><text class="ax" x="40" y="174" text-anchor="end">$0</text>
    <line class="grid" x1="46" x2="480" y1="142" y2="142"/><text class="ax" x="40" y="146" text-anchor="end">$50</text>
    <line class="grid" x1="46" x2="480" y1="114" y2="114"/><text class="ax" x="40" y="118" text-anchor="end">$100</text>
    <line class="grid" x1="46" x2="480" y1="86" y2="86"/><text class="ax" x="40" y="90" text-anchor="end">$150</text>
    <line class="grid" x1="46" x2="480" y1="58" y2="58"/><text class="ax" x="40" y="62" text-anchor="end">$200</text>
    <line class="grid" x1="46" x2="480" y1="30" y2="30"/><text class="ax" x="40" y="34" text-anchor="end">$250</text>
    <line class="grid" style="stroke: #8c8c8c; stroke-dasharray: 3 3" x1="134.3" x2="134.3" y1="30" y2="170"/>
    <path d="M50.0,170 L50.0,132.9 L78.8,132.9 L78.8,144.4 L117.6,144.4 L117.6,100.6 L146.6,100.6 L146.6,41.9 L191.6,41.9 L191.6,71.8 L211.7,71.8 L211.7,53.2 L246.2,53.2 L246.2,67.7 L261.0,67.7 L261.0,52.9 L275.5,52.9 L275.5,103.3 L285.7,103.3 L285.7,92.4 L300.5,92.4 L300.5,92.4 L321.0,92.4 L321.0,118.2 L356.8,118.2 L356.8,128.3 L385.6,128.3 L385.6,109.6 L417.0,109.6 L417.0,91.1 L433.7,91.1 L433.7,131.0 L450.7,131.0 L450.7,97.6 L464.7,97.6 L464.7,170 Z" style="fill: #257de0; opacity: .18"/>
    <path class="ln focus" d="M50.0,132.9 L78.8,132.9 L78.8,144.4 L117.6,144.4 L117.6,100.6 L146.6,100.6 L146.6,41.9 L191.6,41.9 L191.6,71.8 L211.7,71.8 L211.7,53.2 L246.2,53.2 L246.2,67.7 L261.0,67.7 L261.0,52.9 L275.5,52.9 L275.5,103.3 L285.7,103.3 L285.7,92.4 L300.5,92.4 L300.5,92.4 L321.0,92.4 L321.0,118.2 L356.8,118.2 L356.8,128.3 L385.6,128.3 L385.6,109.6 L417.0,109.6 L417.0,91.1 L433.7,91.1 L433.7,131.0 L450.7,131.0 L450.7,97.6 L464.7,97.6"/>
    <text class="ax" x="129" y="40" text-anchor="end">PDF link</text>
    <text class="ax" x="129" y="54" text-anchor="end">added</text>
    <text class="ax" x="87" y="186" text-anchor="middle">2023</text>
    <text class="ax" x="185" y="186" text-anchor="middle">2024</text>
    <text class="ax" x="284" y="186" text-anchor="middle">2025</text>
    <text class="ax" x="382" y="186" text-anchor="middle">2026</text>
  </svg>
  <p class="trafficTitle" style="margin-top: 22px"><b>Clicks on the PDF link each month</b></p>
  <svg class="lineChart small" viewBox="0 14 520 158" role="img" aria-label="Line chart of monthly clicks on the PDF link, from 621 in July 2023 and a high of 716 in August 2023 to 81 in December 2026.">
    <line class="grid" x1="46" x2="480" y1="150" y2="150"/><text class="ax" x="40" y="154" text-anchor="end">0</text>
    <line class="grid" x1="46" x2="480" y1="120" y2="120"/><text class="ax" x="40" y="124" text-anchor="end">200</text>
    <line class="grid" x1="46" x2="480" y1="90" y2="90"/><text class="ax" x="40" y="94" text-anchor="end">400</text>
    <line class="grid" x1="46" x2="480" y1="60" y2="60"/><text class="ax" x="40" y="64" text-anchor="end">600</text>
    <line class="grid" x1="46" x2="480" y1="30" y2="30"/><text class="ax" x="40" y="34" text-anchor="end">800</text>
    <path class="ln focus" d="M139.6,56.8 L148.0,42.6 L156.3,52.2 L164.4,66.4 L172.7,72.9 L180.8,87.8 L189.1,74.1 L197.5,65.2 L205.3,86.4 L213.6,92.8 L221.7,91.2 L230.0,100.2 L238.1,90.9 L246.5,97.9 L254.8,96.8 L262.9,93.9 L271.2,111.5 L279.3,113.7 L287.6,108.0 L296.0,112.2 L303.5,116.2 L311.8,110.0 L319.9,117.8 L328.2,120.0 L336.3,119.0 L344.7,123.2 L353.0,121.7 L361.1,123.5 L369.4,126.6 L377.5,124.5 L385.8,122.8 L394.2,127.0 L401.7,120.8 L410.0,127.7 L418.1,128.7 L426.5,127.2 L434.5,129.4 L442.9,127.7 L451.2,126.5 L459.3,133.2 L467.6,136.7 L475.7,137.8"/>
    <circle class="dot focus" cx="148.0" cy="42.6" r="4.5"/><text class="lab" x="158.0" y="33.6" text-anchor="start">716</text>
    <circle class="dot focus" cx="475.7" cy="137.8" r="4.5"/><text class="lab" x="475.7" y="128.8" text-anchor="middle">81</text>
    <text class="ax" x="87" y="166" text-anchor="middle">2023</text>
    <text class="ax" x="185" y="166" text-anchor="middle">2024</text>
    <text class="ax" x="284" y="166" text-anchor="middle">2025</text>
    <text class="ax" x="382" y="166" text-anchor="middle">2026</text>
  </svg>
  <p class="trafficCaption">Payouts are after fees, and they include donations. Each step covers the time between two payouts, because the exact date of each sale isn't available. Clicks were tracked separately for the PDF starting in July 2023.</p>
</div>

Payouts averaged $141 a month in 2023, $192 in 2024, $105 in 2025, and $109 in 2026. The increase started around the time that a link to the PDF was [added to each chapter](/blog/chapter-pdfs-for-api-doc-course) in June 2023, so the link probably mattered more than the amount of traffic. Since 2024, clicks on the PDF link have fallen by 63%, but payouts have fallen by only 43%. In other words, the people who click now are probably more likely to buy.

### How many readers buy the PDF {#funnel}

<div class="trafficGraphic">
  <p class="trafficTitle"><b>From reading the course to buying the PDF, 2026</b></p>
  <div class="hbars">
    <div class="hbar"><span class="hbarName">Read the API course</span><span class="pairTrack"><span class="pairBar focus" style="width: 80.00%"></span>38,402</span></div>
    <div class="hbar"><span class="hbarName">Saw the page that sells the PDF</span><span class="pairTrack"><span class="pairBar focus" style="width: 3.31%"></span>1,588</span></div>
    <div class="hbar"><span class="hbarName">Bought the PDF (estimate)</span><span class="pairTrack"><span class="pairBar focus" style="width: 0.11%"></span>50 to 60</span></div>
  </div>
</div>

About 3% to 4% of the people who saw the sales page bought the PDF. For comparison, online stores tracked by IRP Commerce converted [2.12% of visits](https://www.irpcommerce.com/en/gb/ecommercemarketdata.aspx) into sales in November 2026. That number counts visits to a whole store rather than people on one product page, so it's only a rough comparison. The bigger limit is that few of the course's readers ever see the sales page.

### Why people still buy it {#why_buy}

The sales data doesn't include reasons, but there are a few likely explanations:

* **The buyers are probably learners.** People who only wanted a quick answer have mostly left, and the people who remain are the ones most likely to want the whole course in one file.
* **The course isn't as dated as it might seem.** It was reviewed in October 2026, and 127 of its 171 pages have been updated this year. The basics of REST APIs also haven't changed much. However, only about 25 pages mention AI, which is the largest gap.
* **The PDF works well with AI tools.** The download includes a separate file for each chapter, and these files are easy to upload to Claude or ChatGPT.

## The AI courses {#ai}

The AI section has five courses:

<div class="tableScroll">
<table class="agentTable">
  <thead>
    <tr><th><b>Course</b></th><th><b>Pages</b></th><th><b>Started</b></th><th><b>Readers</b></th><th><b>Hours read</b></th><th><b>Page views in 2026</b></th></tr>
  </thead>
  <tbody>
    <tr><td><a href="/ai/skills.html">Agent skills</a></td><td>11</td><td style="white-space: nowrap">Jul 2026</td><td>1,899</td><td>60</td><td class="barCell"><span class="agentBar" style="width: 35.3%"></span>4,819</td></tr>
    <tr><td><a href="/ai/product-skills.html">Product skills</a></td><td>10</td><td style="white-space: nowrap">Aug 2026</td><td>615</td><td>19</td><td class="barCell"><span class="agentBar" style="width: 10.7%"></span>1,460</td></tr>
    <tr><td><a href="/ai/from-logs-to-improvements.html">Feedback loops for improving docs</a></td><td>9</td><td style="white-space: nowrap">Oct 2026</td><td>112</td><td>1</td><td class="barCell"><span class="agentBar" style="width: 1.6%"></span>216</td></tr>
    <tr><td><a href="/ai/prompt-engineering.html">Prompt engineering for tech comm</a></td><td>17</td><td style="white-space: nowrap">Feb 2024</td><td>4,078</td><td>62</td><td class="barCell"><span class="agentBar" style="width: 62.0%"></span>8,453</td></tr>
    <tr><td><a href="/ai/use-cases.html">Use cases for AI</a></td><td>11</td><td style="white-space: nowrap">Jan 2024</td><td>1,579</td><td>74</td><td class="barCell"><span class="agentBar" style="width: 30.0%"></span>4,092</td></tr>
  </tbody>
</table>
</div>

A reader who opened more than one course is counted in each one. Without the duplicates, the AI courses had 8,181 readers in 2026, compared to 38,402 for the API course.

### API course and AI courses by year {#ai_years}

<div class="trafficGraphic">
  <p class="trafficTitle"><b>Page views each year: API course and AI courses</b></p>
  <p class="chartKey"><span><span class="swatch context"></span>API course</span><span><span class="swatch focus"></span>AI courses</span></p>
  <div class="pairs three">
    <div class="pair"><p class="pairTitle"><b>2024</b></p><div class="pairRow"><span class="pairName">API</span><span class="pairTrack"><span class="pairBar context" style="width: 70.0%"></span>262,542</span></div><div class="pairRow"><span class="pairName">AI</span><span class="pairTrack"><span class="pairBar focus" style="width: 7.8%"></span>29,359</span></div></div>
    <div class="pair"><p class="pairTitle"><b>2025</b></p><div class="pairRow"><span class="pairName">API</span><span class="pairTrack"><span class="pairBar context" style="width: 42.1%"></span>158,029</span></div><div class="pairRow"><span class="pairName">AI</span><span class="pairTrack"><span class="pairBar focus" style="width: 5.6%"></span>20,851</span></div></div>
    <div class="pair"><p class="pairTitle"><b>2026</b></p><div class="pairRow"><span class="pairName">API</span><span class="pairTrack"><span class="pairBar context" style="width: 29.7%"></span>111,492</span></div><div class="pairRow"><span class="pairName">AI</span><span class="pairTrack"><span class="pairBar focus" style="width: 5.7%"></span>21,223</span></div></div>
  </div>
</div>

The gap is closing, but only because the API course is shrinking. The AI courses had 29,359 page views in 2024 and 21,223 in 2026, even with three new courses added in 2026.

### What happens after a course launches {#launch}

<div class="trafficGraphic">
  <p class="trafficTitle"><b>Page views for the AI courses each month</b></p>
  <p class="chartKey"><span><span class="swatch context"></span>Older courses: prompt engineering and use cases</span><span><span class="swatch focus"></span>Newer courses: skills and feedback loops</span></p>
  <svg class="lineChart small" viewBox="0 14 520 232" role="img" aria-label="Column chart of monthly page views for the AI courses. The older courses peaked at 3,949 in 3/2024 and had 1,513 in December 2026. The new course peaked at 2,424 in August 2026 and had 534 in December.">
    <line class="grid" x1="46" x2="480" y1="220" y2="220"/><text class="ax" x="40" y="224" text-anchor="end">0</text>
    <line class="grid" x1="46" x2="480" y1="172" y2="172"/><text class="ax" x="40" y="176" text-anchor="end">1,000</text>
    <line class="grid" x1="46" x2="480" y1="125" y2="125"/><text class="ax" x="40" y="129" text-anchor="end">2,000</text>
    <line class="grid" x1="46" x2="480" y1="78" y2="78"/><text class="ax" x="40" y="82" text-anchor="end">3,000</text>
    <line class="grid" x1="46" x2="480" y1="30" y2="30"/><text class="ax" x="40" y="34" text-anchor="end">4,000</text>
    <rect class="col context" x="50.0" y="209.1" width="9.5" height="10.9"><title>01/2024: 229 for the older courses</title></rect>
    <rect class="col context" x="62.1" y="143.1" width="9.5" height="76.9"><title>02/2024: 1,620 for the older courses</title></rect>
    <rect class="col context" x="74.2" y="32.4" width="9.5" height="187.6"><title>03/2024: 3,949 for the older courses</title></rect>
    <rect class="col context" x="86.3" y="52.6" width="9.5" height="167.4"><title>04/2024: 3,524 for the older courses</title></rect>
    <rect class="col context" x="98.4" y="117.4" width="9.5" height="102.6"><title>05/2024: 2,159 for the older courses</title></rect>
    <rect class="col context" x="110.5" y="74.6" width="9.5" height="145.4"><title>06/2024: 3,062 for the older courses</title></rect>
    <rect class="col context" x="122.6" y="113.2" width="9.5" height="106.8"><title>07/2024: 2,248 for the older courses</title></rect>
    <rect class="col context" x="134.7" y="142.2" width="9.5" height="77.8"><title>08/2024: 1,637 for the older courses</title></rect>
    <rect class="col context" x="146.8" y="150.6" width="9.5" height="69.4"><title>09/2024: 1,461 for the older courses</title></rect>
    <rect class="col context" x="158.9" y="114.7" width="9.5" height="105.3"><title>10/2024: 2,217 for the older courses</title></rect>
    <rect class="col context" x="171.0" y="91.9" width="9.5" height="128.1"><title>11/2024: 2,696 for the older courses</title></rect>
    <rect class="col context" x="183.1" y="128.9" width="9.5" height="91.1"><title>12/2024: 1,918 for the older courses</title></rect>
    <rect class="col context" x="195.2" y="77.5" width="9.5" height="142.5"><title>01/2025: 3,001 for the older courses</title></rect>
    <rect class="col context" x="207.3" y="93.5" width="9.5" height="126.5"><title>02/2025: 2,663 for the older courses</title></rect>
    <rect class="col context" x="219.4" y="131.6" width="9.5" height="88.4"><title>03/2025: 1,862 for the older courses</title></rect>
    <rect class="col context" x="231.5" y="156.2" width="9.5" height="63.8"><title>04/2025: 1,343 for the older courses</title></rect>
    <rect class="col context" x="243.6" y="156.6" width="9.5" height="63.4"><title>05/2025: 1,335 for the older courses</title></rect>
    <rect class="col context" x="255.7" y="151.3" width="9.5" height="68.7"><title>06/2025: 1,446 for the older courses</title></rect>
    <rect class="col context" x="267.8" y="162.6" width="9.5" height="57.4"><title>07/2025: 1,208 for the older courses</title></rect>
    <rect class="col context" x="279.9" y="160.8" width="9.5" height="59.2"><title>08/2025: 1,246 for the older courses</title></rect>
    <rect class="col context" x="292.0" y="167.0" width="9.5" height="53.0"><title>09/2025: 1,116 for the older courses</title></rect>
    <rect class="col context" x="304.1" y="160.5" width="9.5" height="59.5"><title>10/2025: 1,252 for the older courses</title></rect>
    <rect class="col context" x="316.2" y="173.1" width="9.5" height="46.9"><title>11/2025: 987 for the older courses</title></rect>
    <rect class="col context" x="328.3" y="171.5" width="9.5" height="48.5"><title>12/2025: 1,021 for the older courses</title></rect>
    <rect class="col context" x="340.4" y="159.2" width="9.5" height="60.8"><title>01/2026: 1,281 for the older courses</title></rect>
    <rect class="col context" x="352.5" y="164.1" width="9.5" height="55.9"><title>02/2026: 1,177 for the older courses</title></rect>
    <rect class="col context" x="364.6" y="154.3" width="9.5" height="65.7"><title>03/2026: 1,383 for the older courses</title></rect>
    <rect class="col context" x="376.7" y="175.3" width="9.5" height="44.7"><title>04/2026: 941 for the older courses</title></rect>
    <rect class="col context" x="388.8" y="179.3" width="9.5" height="40.7"><title>05/2026: 856 for the older courses</title></rect>
    <rect class="col context" x="400.9" y="172.0" width="9.5" height="48.0"><title>06/2026: 1,011 for the older courses</title></rect>
    <rect class="col context" x="413.0" y="178.3" width="9.5" height="41.7"><title>07/2026: 878 for the older courses</title></rect><rect class="col focus" x="413.0" y="171.0" width="9.5" height="6.3"><title>07/2026: 132 for the new course</title></rect>
    <rect class="col context" x="425.1" y="173.9" width="9.5" height="46.1"><title>08/2026: 971 for the older courses</title></rect><rect class="col focus" x="425.1" y="57.7" width="9.5" height="115.1"><title>08/2026: 2,424 for the new course</title></rect>
    <rect class="col context" x="437.2" y="181.0" width="9.5" height="39.0"><title>09/2026: 821 for the older courses</title></rect><rect class="col focus" x="437.2" y="142.4" width="9.5" height="37.6"><title>09/2026: 791 for the new course</title></rect>
    <rect class="col context" x="449.3" y="178.0" width="9.5" height="42.0"><title>10/2026: 885 for the older courses</title></rect><rect class="col focus" x="449.3" y="109.6" width="9.5" height="67.4"><title>10/2026: 1,419 for the new course</title></rect>
    <rect class="col context" x="461.4" y="180.7" width="9.5" height="39.3"><title>11/2026: 828 for the older courses</title></rect><rect class="col focus" x="461.4" y="122.9" width="9.5" height="56.8"><title>11/2026: 1,195 for the new course</title></rect>
    <rect class="col context" x="473.5" y="148.1" width="9.5" height="71.9"><title>12/2026: 1,513 for the older courses</title></rect><rect class="col focus" x="473.5" y="121.8" width="9.5" height="25.4"><title>12/2026: 534 for the new course</title></rect>
    <text class="ax" x="116" y="240" text-anchor="middle">2024</text>
    <text class="ax" x="261" y="240" text-anchor="middle">2025</text>
    <text class="ax" x="406" y="240" text-anchor="middle">2026</text>
  </svg>
</div>

The new courses had 2,424 page views in August 2026, when the skills course was announced, and 534 in December. The prompt engineering course followed the same pattern in 2024. Each launch brings in the people who already follow the site, and then not many new readers arrive.

### Why the AI courses haven't taken off {#why_ai}

The quality of the lessons might not be the reason. The AI courses started without several things that helped the API course grow:

* **Search traffic.** Search engines sent 82% of the API course's visits in 2023. They sent only 27% of visits to the AI courses in 2026.
* **Videos.** Recordings of the API workshops still got 612 hours of watch time in 2026, even though they date from 2017 to 2020. That's more than twice the reading time for all the AI lessons. The AI courses have no workshops or videos.
* **A less crowded subject.** AI is covered all over the internet. When the API course started, there was much less available about how to write API documentation.
* **A stable subject.** A lesson about REST APIs stays useful for years, while a lesson about prompts can be out of date in months. The prompt engineering course has lost more than half of its page views since 2024.
* **Links from the API course.** Only eight of the 171 API pages link to an AI lesson in the text, and only about 370 page views of the AI lessons came from an API page.

## Where the numbers come from {#method}

* **Google Analytics.** Page views, readers, and reading time come from Google Analytics. The numbers from 2023 on leave out visits from China and Singapore, because most of that traffic looks like bots. The page views for 2018 through 2021 come from my earlier analytics posts. In 2022 the site moved to a new version of Google Analytics, so some of the change from 2021 to 2022 might come from the switch.
* **YouTube Analytics.** The watch time covers the recordings of the API workshops on my channel.
* **Buy Me a Coffee.** The number of copies sold comes from the shop page. The estimate of 50 to 60 copies in 2026 is based on payouts, minus an allowance for fees and donations.
* **Stack Overflow.** The number of new questions each year comes from the [Stack Exchange API](https://api.stackexchange.com/docs/questions), and it doesn't include deleted questions.

## Recommended strategies {#strategies}

The API course grew because a lot of people were searching for technical answers, and those searches have mostly moved to AI tools. A new course probably can't repeat that growth, no matter how good it is. The following recommendations focus on what still works.

### Keep the API course, and maintain it for learners {#keep_api}

The API course still accounts for 43% of the reading time on the site, so it's worth keeping. Spend the time on the pages that learners use, such as the course home page, the chapter introductions, and the conceptual lessons. The lookup lessons, such as the ones about curl and JSON, only need fixes when something is wrong.

### Add one page about AI to the API course {#add_ai}

The API course doesn't need an overhaul. So much has changed that a full update would really be a different course, and the readers who remain spend much of their time on the fundamentals. A better use of time is one new page that explains how AI agents use API documentation and links to the posts and lessons that already cover it. A few of the existing lessons could link to that page too.

Keep writing about agents in posts. There's interest in the topic, since the post on [chunking content for MCP](/blog/chunking-content-for-mcp-ingestion-agent-readability) got 6,178 page views in 2026, more than four of the five AI courses. If enough of these posts do well, they could become a short course of their own.

### Make small changes to how the PDF is sold {#sell_pdf}

The following changes are easy to make:

* Change the button text. A "Download PDF" button is already at the top of nearly every lesson, but it doesn't say what the PDF is. Something like "Get the whole course as a PDF ($20)" would be clearer.
* Mention on the sales page that the chapter files can be uploaded to AI tools.
* Ask buyers one question after they pay, such as "What made you decide to buy the PDF?" The answers would explain more than any of the numbers here.
* Try a price of $25 or $30 for a few months. With about four or five sales a month, a small change in sales won't mean much, so look at the total income over the whole period.

The PDF earns about $1,000 a year, so none of these changes will turn it into a large source of income.

### Publish AI lessons as posts first {#posts_first}

Posts reach more people than lessons do, because they go out in the newsletter and on LinkedIn. Publish each new topic as a post, and add the ones that people read to a course later. This also avoids writing a 10-page course before knowing whether anyone wants it.

### Teach the AI material live, and record it {#workshop}

The API course grew alongside workshops, and the recordings still get watched years later. One workshop on a topic such as building skills would show whether people want the material, and the recording could go on YouTube, where the [podcast is growing](/podcast-stats/#youtube).

### How to tell if it's working {#measure}

Page views will probably keep falling, so they aren't the best measure of the courses. Check the following numbers every few months instead:

<div class="tableScroll">
<table class="agentTable">
  <thead>
    <tr><th><b>What to check</b></th><th><b>Now</b></th><th><b>A good sign</b></th></tr>
  </thead>
  <tbody>
    <tr><td>PDF copies sold each month</td><td>About four or five</td><td>Six or more</td></tr>
    <tr><td>Reading time from returning readers, API course</td><td>1,207 hours a year</td><td>Holds steady</td></tr>
    <tr><td>Hours read, AI courses</td><td>228 a year</td><td>Goes up between launches, not only during them</td></tr>
    <tr><td>AI lesson views that come from API lessons</td><td>About 370 a year</td><td>Doubles after more links are added</td></tr>
    <tr><td>Workshop or course videos, hours watched</td><td>612 a year, all from the older API workshops</td><td>New recordings make up part of the total</td></tr>
  </tbody>
</table>
</div>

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
.tableScroll table.agentTable,
.trafficGraphic table.agentTable {
  table-layout: auto;
  width: 100%;
}

.tableScroll table.sendTable {
  min-width: 720px;
  font-size: 0.9em;
}

.sendTable td:first-child {
  white-space: nowrap;
}

.postTable td:first-child {
  width: 55%;
}

.trafficGraphic {
  border: 1px solid #ddd;
  border-radius: 6px;
  padding: 20px;
  margin: 20px 0 30px;
}

.trafficGraphic table.agentTable {
  margin: 18px 0 12px;
}

.trafficGraphic .trafficTitle {
  margin: 0 0 12px;
}

.trafficGraphic .trafficCaption {
  margin: 12px 0 0;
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
  height: 28px;
}

.trafficBar .seg {
  flex-basis: 0;
  min-width: 0;
  border-radius: 4px;
  font-size: 13px;
  font-weight: 600;
  line-height: 28px;
  text-align: center;
  color: #0b0b0b;
}

.trafficBar .seg.scanner {
  color: #fff;
}

.swatch {
  display: inline-block;
  width: 12px;
  height: 12px;
  margin-right: 8px;
  border-radius: 3px;
}

/* People are orange, as in the agent traffic report. Software is blue. */
.seg.people, .swatch.people { background: #f47230; }
.seg.unclear, .swatch.unclear { background: #84b9f3; }
.seg.scanner, .swatch.scanner { background: #1757ac; }
.seg.none, .swatch.none { background: #d9d9d9; }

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

.lineChart {
  display: block;
  width: 100%;
  height: auto;
}

.lineChart .grid { stroke: #e6e6e6; stroke-width: 1; }
.lineChart .ax { fill: #666; font-size: 12px; }
.lineChart .lab { fill: #333; font-size: 13px; font-weight: 600; }
.lineChart .ln { fill: none; stroke-width: 2; stroke-linejoin: round; stroke-linecap: round; }
.lineChart .dot { stroke: #fff; stroke-width: 2; }
.lineChart .ln.rep { stroke: #1757ac; }
.lineChart .ln.conf { stroke: #f47230; }
.lineChart .dot.rep { fill: #1757ac; }
.lineChart .dot.conf { fill: #f47230; }

details {
  margin-bottom: 20px;
}

details summary {
  cursor: pointer;
  font-weight: 600;
  margin-bottom: 10px;
}

/* Blue is the subject of a chart, and gray is what it's compared with. */
.pairBar.focus, .swatch.focus { background: #257de0; }
.pairBar.context, .swatch.context { background: #8c8c8c; }
.lineChart .ln.focus { stroke: #257de0; }
.lineChart .ln.context { stroke: #8c8c8c; }
.lineChart .dot.focus, .lineChart .col.focus { fill: #257de0; }
.lineChart .dot.context, .lineChart .col.context { fill: #8c8c8c; }
.lineChart.small { max-width: 640px; }

.chartKey {
  margin: 0 0 12px;
  font-size: 0.9em;
}

.chartKey > span {
  margin-right: 18px;
  white-space: nowrap;
}

.pairs {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(270px, 1fr));
  gap: 20px 28px;
}

.pairs .pairTitle {
  margin: 0 0 6px;
  font-size: 0.95em;
}

.pairRow, .hbar {
  display: flex;
  align-items: center;
  margin-bottom: 5px;
  font-size: 0.85em;
  line-height: 1.35;
}

.pairName { flex: 0 0 90px; }
.hbarName { flex: 0 0 46%; padding-right: 12px; }
.years .hbarName { flex-basis: 48px; }
.hbarDate { color: #666; white-space: nowrap; }

.pairTrack {
  flex: 1 1 auto;
  display: flex;
  align-items: center;
  min-width: 0;
}

.pairBar {
  flex: 0 1 auto;
  height: 14px;
  min-width: 2px;
  margin-right: 8px;
  border-radius: 0 4px 4px 0;
}

.pairBar.flat {
  margin-right: 2px;
  border-radius: 0;
}

.recipeTable td:first-child { width: 12%; }
.recipeTable td:nth-child(2) { width: 38%; }

.pairs.three { grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); }
.pairs.three .pairName { flex-basis: 32px; }
</style>
