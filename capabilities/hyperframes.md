---
id: "cap/hyperframes"
type: "capability"
title: "HTML 创作与 MP4 导出 · HyperFrames 0.9.96"
status: "parked"
date: "2026-11-24"
updated: "2026-12-06"
tags: ["cap"]
topics: []
summary: "备选"
reopen: "需要纯 HTML 工作流时再比。"
raw: ["_legacy/CATALOG.md"]
by: "migrate"
needs_review: true
---

## 当前决定

备选

## 依据

Codex 同题实测通过：一个 HTML 用 `data-start`/`data-duration` 表达切点，改标题时画面标题与网页 `<title>` 各改一行，渲染约 8.5 秒；浏览器 284 MB + FFmpeg + 102 MB npm。Codex 沙箱里 Chrome GPU 进程崩溃，靠单进程启动参数才出片；Claude 在普通 shell 复测不加参数、硬件 GPU 出片（CLI 5.9 秒）。[实测记录](../experiments/video-hyperframes/RESULT.md)

## 何时重审

需要纯 HTML 工作流时再比。

来源：[CATALOG 原表](_legacy/CATALOG.md)
