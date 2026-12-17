---
id: "exp/douyin-hotlist"
type: "experiment"
title: "三条抖音热榜：21 个项目的取舍"
status: "adopted"
date: "2026-11-29"
updated: "2026-11-29"
tags: []
topics: ["chinese-platforms"]
summary: "Codex（-Web，low）查 8 个、agy（low）查 9 个原作：Codex 报告 · agy 报告。Claude 用 GitHub API 逐个复核…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- Codex（-Web，low）查 8 个、agy（low）查 9 个原作：Codex 报告 · agy 报告。Claude 用 GitHub API 逐个复核存在性、星数、创建日期、许可证和当前 HEAD。两家给的仓库全部存在；agy 的星数多是区间或「数千」，已按 API 实数入账。Codex 自报 GitHub API 在沙箱里 TLS 失败，改读网页缓存，所以它写的「最近提交」是旧快照，以下 HEAD 以 API 为准。
- 下载的四个仓库在 vendor/（被 Git 忽略，约 29 MB），按上面的提交号 git clone --depth 1 后核对 git rev-parse HEAD 即可恢复。

## 当前决定

采用项目脚本（2026-11-29）

## 原始材料

- [RESULT.md](RESULT.md)
