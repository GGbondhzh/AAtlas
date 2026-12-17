---
id: "exp/strata-eval"
type: "experiment"
title: "Strata 能力实测"
status: "active"
date: "2026-12-09"
updated: "2026-12-09"
tags: []
topics: []
summary: "- tools/gpu.ps1 llm-complete <提示词文件 [-MaxTokens N]：温度 0，只输出回答，用量写到 stderr。密钥照旧每…"
raw: ["RESULT.md"]
by: "migrate"
needs_review: true
---

## 结论

- - tools/gpu.ps1 llm-complete <提示词文件 [-MaxTokens N]：温度 0，只输出回答，用量写到 stderr。密钥照旧每次经 SSH 读取，不落盘。 - tools/triage-leads.ps1 -Agent strata：每批经 llm-complete 调用；不走额度检查，auto 永远不会选到它。
- - 现在这个模型（iq3xxs，76GB）--context 256k 计划直接通过，只需另下 1.2GB DFlash2。想要更大的上下文，不必换小模型：先试 256K；--kv q40 能让上下文内存再减半。 - 小模型候选 Qwen4-35B-A3B：Balanced 下载 34.5GB（计划写 46GB），UD-Q4KXL 下载 40.8GB（含看图组件和草稿层），两者都可开 256K。其余尺寸：Compact、Ultra、U…

## 原始材料

- [RESULT.md](RESULT.md)
