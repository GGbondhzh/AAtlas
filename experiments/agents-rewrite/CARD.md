---
id: "exp/agents-rewrite"
type: "experiment"
title: "按 writing-for-agents 改写 AGENTS.md：不采用"
status: "rejected"
date: "2026-11-29"
updated: "2026-11-29"
tags: []
topics: []
summary: "不采用。v1、v2 在测验上都满分，没有可测的理解收益；改写反而改了 8 处意思、变长了 4%。这和 11-27 的发现一致：agent 改写会悄悄改语气（记…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 不采用。v1、v2 在测验上都满分，没有可测的理解收益；改写反而改了 8 处意思、变长了 4%。这和 11-27 的发现一致：agent 改写会悄悄改语气（记录），这次连「可以」与「必须」都换了。
- 硬约束下几乎没有内容能下沉（DEPENDENCIES 写明安装规则以 AGENTS 为准，METHOD 本身就是 AGENTS 的指针目标），所以技能最主要的「减负」手段在这份文件上用不上。
- 可取的一点留作以后单独试：给每日步骤写可核对的完成条件。要做就只加这一项，用会失败的场景测（例如故意少记一条账，看接手的 agent 会不会停下），而不是整篇改写。
- 局限：测验到天花板，区分不出细微差别；只测了 low 档两家；判分人是出题人。

## 原始材料

- [RESULT.md](RESULT.md)
