---
id: "exp/pstack-more"
type: "experiment"
title: "pstack 原件实跑：tdd"
status: "done"
date: "2026-11-29"
updated: "2026-11-29"
tags: []
topics: []
summary: "2026-11-29（悉尼）。建议保留为试验件。用 pstack 的原件流程，在本项目的抖音批量读取脚本中复现了一个输入校验缺陷。原版因一条格式错误的 URL…"
raw: ["REPORT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 2026-11-29（悉尼）。建议保留为试验件。用 pstack 的原件流程，在本项目的抖音批量读取脚本中复现了一个输入校验缺陷。原版因一条格式错误的 URL 中断整批，修复副本会发出警告并继续读后面的帖子。
- git -c http.sslBackend=openssl ls-remote --symref https://github.com/cursor/plugins.git HEAD 返回 refs/heads/main，SHA 为 b7b93c36be9bcc36a74db438e0fd385d660bc559。这与 11 月 27 日固定的 SHA 完全相同，git diff --name-status b7b93c36be9b…

## 原始材料

- [REPORT.md](REPORT.md)
