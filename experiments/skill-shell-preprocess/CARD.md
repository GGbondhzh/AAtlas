---
id: "exp/skill-shell-preprocess"
type: "experiment"
title: "Claude Code 技能预执行语法 !command 对照实验"
status: "adopted"
date: "2026-12-06"
updated: "2026-12-06"
tags: []
topics: []
summary: "采用（Claude 专属）：新增 .claude/skills/aaa-brief/SKILL.md，在 Claude Code 交互会话输入 /aaa-br…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 采用（Claude 专属）：新增 .claude/skills/aaa-brief/SKILL.md，在 Claude Code 交互会话输入 /aaa-brief 即可 1 轮拿到 Git 状态、最近提交、账本简报和额度概览。
- 修改 .gitignore，把 .claude/skills/ 改为 .claude/skills/ 并放行 !.claude/skills/aaa-brief/，以便经 Git 同步到 Windows 与 macOS，同时继续忽略 tools/start.ps1 生成的共享技能符号链接。

## 当前决定

采用 Claude 专属项目技能（2026-12-06）

## 原始材料

- [RESULT.md](RESULT.md)
