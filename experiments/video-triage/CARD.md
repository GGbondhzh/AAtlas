---
id: "exp/video-triage"
type: "experiment"
title: "读字幕再筛视频值不值得"
status: "done"
date: "2026-11-27"
updated: "2026-11-27"
tags: []
topics: []
summary: "不把“先读字幕”设为每日必做。 严标准下，读字幕比只看标题多 +3（Codex）和 +0（Claude），原标准下是 +2 和 −3，收益不稳定。成本是 49…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 不把“先读字幕”设为每日必做。 严标准下，读字幕比只看标题多 +3（Codex）和 +0（Claude），原标准下是 +2 和 −3，收益不稳定。成本是 49 条抓字幕约 9 分钟，加每位评委 1.5–2.5 分钟。保持现状：要引用某个视频时再用 read-video.ps1 读原文核对。
- 视频源整体产出低。 本周 49 条里只有 3 条两位都给 2 分；HN 窗口的 Score 前 12 有 7–8 条 2 分。merge-leads.ps1 把 youtube.com 记为二手来源并减 2 分，这个排序结果合理，不改。所有视频减分相同，所以组内顺序就等于采样顺序。
- 采用严标准写法。 写进 METHOD“盲评标准先写死相关性”。以后写评委提示词照 JUDGE-tx2.md。
- 局限：只有一周、一种语言；字幕截取丢了中段；评委没看画面，只读字幕。两位评委 Claude 偏严、Codex 偏松，计分时交叉评分只能部分抵消这种差异。

## 原始材料

- [RESULT.md](RESULT.md)
