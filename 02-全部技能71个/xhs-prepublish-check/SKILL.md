---
name: xhs-prepublish-check
description: "Open Skill for checking Xiaohongshu / RedNote publish readiness before posting: title click reason, cover recognition, first lines or first seconds, keyword placement, audience fit, and truthful content promise. Use when the user asks for Xiaohongshu pre-publish check, RedNote publish readiness, XHS content review, title cover check, 小红书发布前检查, 发前检查, 标题封面检查, 前三行检查. This Skill uses user-provided material and public-safe reasoning only; it does not publish automatically, scrape private data, copy creators, or promise growth."
---

# Xiaohongshu Pre-Publish Check

## Purpose

发布前检查一条小红书 / RedNote 内容的标题、封面、前三行、关键词和内容承诺是否能发。

This is a lightweight standalone open Skill. It turns a repeated creator task
into a clear Agent workflow with inputs, checks, output shape, and boundaries.

## Use This For

- publish readiness score
- top 3 problems
- exact edits
- final title, cover, or opening suggestion
- keyword placement notes
- after-publishing data to watch

## Do Not Use This For

- automatic publishing
- private account login
- private data extraction
- guaranteed traffic, growth, sales, or viral outcomes
- copying another creator's exact wording, identity, images, or claims
- making claims that the user's material does not support

## Inputs

- title
- cover image or cover copy
- first 3 lines or first 3 seconds
- body copy, script, or page text
- keywords if available
- content goal: saves, comments, follows, leads, or sales

If the input is incomplete, proceed with a first-pass version and mark
assumptions. Ask only the smallest necessary follow-up when the missing detail
would materially change the result.

## Workflow

Read `references/workflow-rules.md` when the task needs the full rule set.

- Check whether the title has a concrete click reason.
- Check whether the cover says one clear thing.
- Check whether the first 3 lines or first 3 seconds create context fast.
- Check body specificity and user promise.
- Check natural keyword placement.
- Return exact fixes and the data to watch after publishing.

## Output Contract

```markdown
## 1. Scope And Assumptions

## 2. Input Reading

## 3. Main Judgment

## 4. Working Table Or Checklist

## 5. Recommended Next Action

## 6. Boundaries
```

## Quality Bar

- Be specific and operational.
- Prefer a small usable output over a broad lecture.
- Explain why each recommendation fits the user's material.
- Mark weak evidence instead of pretending certainty.
- Do not promise results.
- Do not copy another creator's protected expression or personal story.

## Tone

Write in the user's language. For Chinese creator tasks, default to clear,
practical Chinese.

## Public Boundary

Keep examples generic. Do not include internal thread IDs, private file paths,
unpublished customer material, private account data, or internal product notes.

## 豆干AI 本地红线（2026-12-21 定，自动审核必查）

一号（豆干AI工坊，限流恢复期）：
- 文字层（封面/标题/文案/标签/口播/花字）无品牌词、无具体价格、无 image2.6、无「免费/无限」类词；价格只用软类比（奶茶钱/外卖钱等轮换）。
- 教程/实测对比框架；视频画面可以露品牌，价格数字须有画面实锤（⚡/账单/下拉选项），无实锤的数字改软说法。
- 必查：勾「AI生成」声明；置顶评论不放链接/入口引导；录屏画面无浏览器地址栏、余额、充值字样（含页面滚动后露出的提示条，逐帧扫）。
- 恢复判定：发后 2 小时播放个位数 = 仍受限，回报并建议换纯教程版。

二号（豆干说ai）：
- 标题 =「image2.6免费生成角色卡｜」+ 人设特点，≤20字；「免费」风险已提示，周复盘盯数据。
- 文案：人物简介短（每人2句）、剧情 2–3 句、结尾互动提问；不备置顶评论。
- 二创：人物/服装/动作/文案原创，可跟参考图文结构，不模仿原图内容。
