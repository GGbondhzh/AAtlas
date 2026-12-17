---
id: "exp/no-prose"
type: "experiment"
title: "pstack /no-prose 试用：把 AGENTS.md 里复述代码的段…"
status: "done"
date: "2026-12-04"
updated: "2026-12-04"
tags: []
topics: []
summary: "采用这个方法，不安装这个技能：「先改成检查，并验证检查能失败，再删文字」这一步今天直接找出了一处文档和代码不一致（手写名单漏掉的脚本），还给 AGENTS 腾…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 采用这个方法，不安装这个技能：「先改成检查，并验证检查能失败，再删文字」这一步今天直接找出了一处文档和代码不一致（手写名单漏掉的脚本），还给 AGENTS 腾出 333 字符。第 3 步完整的 A、B、C 三组、每组 3 次复跑、跨家评委，对本项目这种每条规则都要单独搭环境的情况太贵。改用本项目已有的做法：拿最可能出错的一段做小规模行为对照（同 handoff-quiz 的 lang-ab）。
- 可以接着做：AGENTS 里还有几处复述脚本行为的句子（如「技能本体只放 .agents/skills，链接不进 Git」，start.ps1 已经负责建链接），等下次 AGENTS 再接近上限时，用同样的流程处理。
- 撤回：revert 本次提交，experiments/no-prose/AGENTS.before.md 是改动前 AGENTS.md 的原样副本。

## 原始材料

- [RESULT.md](RESULT.md)
