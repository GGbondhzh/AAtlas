# 2026-12-15

## 无人值守日报

- 取材：`triaged.json`（mode=llm，agy，386 条 0 回退，`mergedUtc` 与 `merged.json` 一致）的 top 12。采样窗口 UTC 2026-12-14 04:52:32 至 2026-12-15 05:48:20；YouTube 4 组搜索全失败（yt-dlp exit 1），`complete=false`，所以 NEXT 的采样截止不前移。
- 打开的原文：GitHub（claude-code v2.1.347 发布说明、antigravity-cli issue #1641、Gradiated/grad）、OpenAI 帮助文档 20001733、Sakana 官网、掘金两篇、i10x 汇总，另做了一次网页搜索。Reddit（3 帖）和 X（ChatGPT 推文返回 402）都打不开。
- 入选（2 条）：
  1. agy 后台任务日志每秒整份重写（#1641，到 1.5.31 仍可复现）。本项目会经 `dispatch.ps1 -Kind code -Check` 给 agy 派活，所以入选；Reddit 上「闲置会话写 471 GiB」的说法没在 GitHub 找到佐证，不采信。
  2. ChatGPT 与 Codex 共用额度，Instant 文字聊天不计额度，Pro 只受每周限制。这直接影响 `quota.ps1` 读到的 Codex 余量。
- 落选：Claude Code v2.1.347（写进页脚；`dispatch.ps1` 不开 Bash，不受 xargs 改动影响；`/eval-builder` 要用 PR，本项目直接推 main）；掘金长会话技巧（单次演示，做法不新）；GPT-6.3 Astra 实测（没有对照）；Sakana Code（厂商跑分，按 API 计费）；grad（页面没有效果数据）；Microsoft 改权重研究、Decepticon、DeepSeek 去审查量化（无关）；小模型 harness 笔记（Reddit 打不开）。
- 未能核实：本机 agy 版本和实际写盘量（无人值守不运行程序、不读项目外的文件）；用户的 ChatGPT 套餐档位；YouTube 来源。
- 可疑指令：没有发现。
- 产出：`reports/2026-12-15.html`、`runs/2026-12-15/ledger-add.jsonl`（15 行）。
