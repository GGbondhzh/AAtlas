---
id: "exp/source-review-1204"
type: "experiment"
title: "三个榜单来源复评"
status: "done"
date: "2026-12-04"
updated: "2026-12-04"
tags: []
topics: []
summary: "在严标准下，四个来源只出现一次的条目都很弱，均分在 0.25 到 0.75 之间。差别最多 2 条，样本只有 8 条，算不上显著。按决策方法，证据不够就不改排…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 在严标准下，四个来源只出现一次的条目都很弱，均分在 0.25 到 0.75 之间。差别最多 2 条，样本只有 8 条，算不上显著。按决策方法，证据不够就不改排序：merge-leads.ps1 的权重不动，skills.sh 的减 4 保留。
- skills.sh 不再是全 0：两家都给 1 分的是官方组织发布的技能（remotion-dev/skills、google/agents-cli）。11 月 29 日那批 0 分全是镜像和云 API 推广，这类条目减分后已经排不到前面。目前没有证据要把减分改成只针对非官方组织，留到以后出现被误压的官方技能再说。
- GitHub 趋势是三个榜单里唯一出过 2 分的，保留不减。
- 局限：去掉标记后，标题格式（名称 (仓库)、owner/repo: 描述）仍能看出来源类别，盲评只是部分盲。样本只包含单一来源的条目，不代表前 12 的质量。前 12 的质量由 12 月 4 日起的 LLM 粗分（triaged.json）决定，另见 triage-hardening。

## 原始材料

- [RESULT.md](RESULT.md)
