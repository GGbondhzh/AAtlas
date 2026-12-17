---
id: "exp/github-trending"
type: "experiment"
title: "采样补上 GitHub 趋势榜"
status: "done"
date: "2026-11-29"
updated: "2026-11-29"
tags: []
topics: []
summary: "第三条帖子的项目（ANR、openfilm、VoiceStudio、nectarlink、rea）是更早某周的飙升榜，今天的快照已经看不到。快照类来源只有每天…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 第三条帖子的项目（ANR、openfilm、VoiceStudio、nectarlink、rea）是更早某周的飙升榜，今天的快照已经看不到。快照类来源只有每天采样、存分片，才能积累出历史。
- tools/discover.ps1 加 -GitHubTrending（-GitHubTrendingSince 可选期），写 discover-github-trending.json。Codex 按 TASK 实现，验收脚本 accept.ps1 由主导写（两种 shell 下跑测试 + 联网冒烟），low 档一次通过（102 秒）。之后：

## 原始材料

- [RESULT.md](RESULT.md)
