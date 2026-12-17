---
id: "exp/last30days"
type: "experiment"
title: "last30days 原件实操与七天采样"
status: "parked"
date: "2026-11-27"
updated: "2026-11-27"
tags: []
topics: []
summary: "2026-11-27（悉尼）。建议先试接入发现模式的公开 Reddit 归档补源，保持为可选项。 它补出了 GigaChat 4 的公开权重和 Google …"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- 2026-11-27（悉尼）。建议先试接入发现模式的公开 Reddit 归档补源，保持为可选项。 它补出了 GigaChat 4 的公开权重和 Google Cogentic 的论文发布线索。普通主题检索的窗口前 12 条补测全来自 HN，其中 Harny v2.0.0 和 Juraj 的延迟归因方法值得看。本站采样因 PowerShell 7 入口无法启动而跳过，两组独有线索和命中率的差值尚无法判定。
- - 固定提交 为 ed7ec6752b766ea3eb62239b374900764e9b5453，提交于 2026-11-25，项目版本 4.6.0。原件在 src，以 detached HEAD 固定，检出树干净。默认 Git Schannel 报 SECENOCREDENTIALS，改用 Git 自带且验证证书的 OpenSSL 后克隆成功，整次成功调用约 3.3 秒。 - 项目依赖 要求 Python ≥3.12，运行时依赖为…

## 当前决定

不整体接入，只借发现模式的 Reddit 公共归档思路。Codex 原件实操：免费免密钥，单次 5–17 秒；普通主题检索同窗盲评不如本站（10 对 18，发现模式未参赛）；其 Reddit 归档思路已接入本站 -Reddit。实测记录

## 原始材料

- [RESULT.md](RESULT.md)
