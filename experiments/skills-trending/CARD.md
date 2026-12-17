---
id: "exp/skills-trending"
type: "experiment"
title: "采样补上 skills.sh 趋势榜"
status: "done"
date: "2026-11-29"
updated: "2026-11-29"
tags: []
topics: []
summary: "页面结构和使用条件由 agy 摸清（调研），Claude 复核：页面服务端渲染、内嵌 600 条 initialSkills；robots.txt 允许页面、…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 页面结构和使用条件由 agy 摸清（调研），Claude 复核：页面服务端渲染、内嵌 600 条 initialSkills；robots.txt 允许页面、禁止 /api/；/api/v1 要 Vercel 令牌。每天只取一次页面。
- - agy 按 TASK 实现 -SkillsTrending（low 失败一次，medium 通过，共约 4.6 分钟；验收脚本 accept.ps1 由主导写）。按来源仓库去重，标题带「+k more」，Project 在来源是 owner/repo 时指向 GitHub。 - Codex 独立审查（review，56 秒）：测试没覆盖转义；整页无有效行时会写空分片；真实页面若把数组拆进多个 push 块，手写扫描器会失败。前两条…

## 原始材料

- [RESULT.md](RESULT.md)
