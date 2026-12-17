---
id: "exp/claude-md-census"
type: "experiment"
title: "CLAUDE.md/AGENTS.md 普查工具：拿本项目的 AGENTS.m…"
status: "done"
date: "2026-11-27"
updated: "2026-11-27"
tags: []
topics: []
summary: "作者的 token 估算用英文为主的 3.95 字符/token，对中文文件会低估一半以上；用它判断中文 AGENTS.md 的体量会误判成“中位数”。（1.…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 作者的 token 估算用英文为主的 3.95 字符/token，对中文文件会低估一半以上；用它判断中文 AGENTS.md 的体量会误判成“中位数”。（1.3 字符/token 原为假设，下文已用 o200k 实测核对，误差 4%。）
- 本项目 AGENTS.md 每次会话都加载，体量约在公开文件的前 20–25%，偏大但不异常；作者也写明“统计的是文件里有什么，不是它是否有用”。暂不精简；下次大改 AGENTS 时以交接测验（handoff-quiz）为准，而不是只看长度。

## 原始材料

- [RESULT.md](RESULT.md)
