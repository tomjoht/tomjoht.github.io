---
title: "AI courses hub"
permalink: ai/index.html
keywords:
sidebar: sidebar_ai
section: docapisai
last-modified: 2026-12-27
---

{% assign skillsCount = site.data.sidebar_skills.folders.first.folderitems | size %}
{% assign productSkillsCount = site.data.sidebar_skills.folders[1].folderitems | size %}
{% assign logsCount = site.data.sidebar_skills.folders[2].folderitems | size %}

This course covers how to use AI agents in documentation work. It has three chapters. The first is about building skills for your own writing tasks, the second is about skills and docs that help your users' agents, and the third is about using AI chat logs to find and fix problems in your docs. You can read the chapters in order or start with the one that fits what you're working on. The course tracks your progress, so you can leave and pick up where you left off.

<div class="courseTiles">

  <a class="courseTile" href="/ai/skills.html">
    <span class="courseTile-eyebrow">Chapter 1</span>
    <span class="courseTile-name">Agent skills</span>
    <span class="courseTile-desc">Build reusable instructions that an AI agent follows to handle repeatable documentation tasks.</span>
    <span class="courseTile-foot">
      <span class="courseTile-count">{{ skillsCount }} lessons</span>
      <span class="courseTile-go" aria-hidden="true">&rarr;</span>
    </span>
  </a>

  <a class="courseTile" href="/ai/product-skills.html">
    <span class="courseTile-eyebrow">Chapter 2</span>
    <span class="courseTile-name">Product skills</span>
    <span class="courseTile-desc">Help the AI agents your users work with find and use your product documentation.</span>
    <span class="courseTile-foot">
      <span class="courseTile-count">{{ productSkillsCount }} lessons</span>
      <span class="courseTile-go" aria-hidden="true">&rarr;</span>
    </span>
  </a>

  <a class="courseTile" href="/ai/from-logs-to-improvements.html">
    <span class="courseTile-eyebrow">Chapter 3</span>
    <span class="courseTile-name">Feedback loops for improving docs</span>
    <span class="courseTile-desc">Use AI chat logs to find where users get stuck, fix the docs, and check whether the fixes helped.</span>
    <span class="courseTile-foot">
      <span class="courseTile-count">{{ logsCount }} lessons</span>
      <span class="courseTile-go" aria-hidden="true">&rarr;</span>
    </span>
  </a>

</div>

## Agent skills

<p class="courseHub-meta">{{ skillsCount }} lessons</p>

A skill is a set of structured instructions that tells an AI agent how to do a specific task the same way every time. It consists of a `SKILL.md` file plus any supporting resources. Skills work well for recurring tasks, such as generating release notes or editing reference docs.

This chapter covers when a task is worth turning into a skill, how to structure and store skills, how to keep them modular, and how to test them. It includes a hands-on project in which you build a skill that edits Javadoc comments without changing any code. The last topic covers advanced patterns such as subagents and loops.

<a class="btn btn-primary courseHub-btn noCrossRef" href="/ai/skills.html">Start Agent skills &raquo;</a>

## Product skills

<p class="courseHub-meta">{{ productSkillsCount }} lessons</p>

Product skills are for the people who use your product. Developers increasingly work through AI coding agents, and a product skill can point those agents to the right docs. However, product skills also have problems, and in many cases improving the docs themselves might help more.

This chapter covers how product skills are built and distributed, what the research says about them, and the docs-first approach. It also explains how to make docs accessible to agents and what roles tech writers can play.

<a class="btn btn-primary courseHub-btn noCrossRef" href="/ai/product-skills.html">Start Product skills &raquo;</a>

## Feedback loops for improving docs {#feedback-loops}

<p class="courseHub-meta">{{ logsCount }} lessons</p>

When people use an AI assistant or coding agent with your product, the chat logs show where they get stuck. This chapter is a blueprint for a skill that reads those logs, finds the patterns, and proposes doc updates. You run it regularly, so each round of logs can show whether the earlier fixes helped.

The lessons follow the eight stages of the skill, from parsing the logs through testing the results and improving the skill itself.

<a class="btn btn-primary courseHub-btn noCrossRef" href="/ai/from-logs-to-improvements.html">Start Feedback loops for improving docs &raquo;</a>

## Also in this section

* **[AI Book Club](/ai-book-club/)** — an online book club for reading and discussing books about AI, with recordings, notes, and discussion threads from past sessions.
* **[AI category posts](/category-ai/)** — blog posts about AI and tech comm that don't belong to the course above.

{% include ads.html %}

<p class="courseHub-older"><small>Older courses: <a href="/ai/prompt-engineering.html">Prompt engineering for tech comm</a> (mostly 2024) and <a href="/ai/use-cases.html">Use cases for AI</a> (2023).</small></p>
