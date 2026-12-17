---
id: "cap/remotion"
type: "capability"
title: "Agent 创作和渲染视频 · Remotion 4.0.547"
status: "active"
date: "2026-11-27"
updated: "2026-11-27"
tags: ["cap"]
topics: []
summary: "首选（按需在项目里装）"
reopen: "要做视频时。已复测：无头 Claude 用 PowerShell(npx remotion:) 规则全程自己改字、渲染、验收（32.6 秒）。"
raw: ["_legacy/CATALOG.md"]
by: "migrate"
needs_review: true
---

## 当前决定

首选（按需在项目里装）

## 依据

2026-11-27 同题实测通过：`create-video --blank --skills` 一条命令带 14 个官方技能；无头 Claude Code 读技能一次写对布局和 2 秒切点；改标题一行，二次渲染 3.5 秒；依赖 654 MB（含无头 Chrome）。技能只装在试验项目 `experiments/video-remotion/film/`，未装进本站加载目录。[实测记录](../experiments/video-remotion/RESULT.md)

## 何时重审

要做视频时。已复测：无头 Claude 用 PowerShell(npx remotion:) 规则全程自己改字、渲染、验收（32.6 秒）。

来源：[CATALOG 原表](_legacy/CATALOG.md)
