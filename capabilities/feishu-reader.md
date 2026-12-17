---
id: "cap/feishu-reader"
type: "capability"
title: "读飞书文档 · feishu-reader"
status: "adopted"
date: "2026-12-02"
updated: "2026-12-02"
tags: ["cap"]
topics: []
summary: "采用项目技能 + 脚本 tools/feishu/（2026-12-02，用户自带）"
reopen: "令牌失效、飞书 API 改版，或要导出电子表格、多维表格时。"
raw: ["_legacy/CATALOG.md"]
by: "migrate"
needs_review: true
---

## 当前决定

采用项目技能 + 脚本 tools/feishu/（2026-12-02，用户自带）

## 依据

用户在 Mac 桌面上用过后移入本项目，脚本按字节复制。飞书开放平台用户授权（只读权限：文档、知识库、画板、媒体下载），只用 Python 标准库。`feishu_export.py` 从一个链接起按 `--depth` 递归导出 docx 和指向 docx 的知识库节点为 Markdown（表格、高亮块、引用、待办都转写；电子表格、多维表格只记链接）；`obsidian_export.py` 按知识库原层级导出到 Obsidian 仓库，下载图片和画板，站内链接改成双链。桌面上那次运行：递归导出 25 篇；Obsidian 导出 29 页、48 张画板、134 条站内链接，无错误（`obsidian_report.json`）。用户不要保留旧导出，只要流程：桌面带来的 25 篇导出已删，技能让 agent 把导出写到临时目录（仓库公开，`tools/feishu/export/` 也在 .gitignore）。同日 Claude 冒烟：用已存令牌 `--depth 0` 导出 1 页，1.3 秒。Codex、agy 未测。

## 何时重审

令牌失效、飞书 API 改版，或要导出电子表格、多维表格时。

来源：[CATALOG 原表](_legacy/CATALOG.md)
