# 2026-12-14

## 无人值守日报

- 输入：`runs/2026-12-14/triaged.json`（mode=llm，agy，400 条全成功，0 回退；`mergedUtc` 与 `merged.json` 一致，均为 2026-12-14T05:06:27Z），取 `top` 12 条。`sample-summary.json` 为 `complete=true`，13 个来源全部采到，没有 partial，所以采样截止前移到 UTC 2026-12-14 04:52:32。
- 读过的来源：OpenAI 官网（GPT-6.3 Astra）、AMD ROCm 博客（MOAT）、arXiv 2612.03914 摘要页、Air Security 博客（AI Hulud）、HN 50879674 讨论、GitHub `Manuele-T/claude-model-router` 和 `stablyai/orca`、Claude Code 官方文档 security 与 permissions 两页。本机读了 `tools/heartbeat.ps1` 的 Sync-Upstream、`tools/dispatch.ps1` 中调用 claude 的部分、`.gitignore`，并用 Glob 查了 `.claude/`、`.github/`、`.gemini/`、`.cursor/`、`.vscode/`、`.mcp.json`。
- 打不开的：Reddit（全部）、MarkTechPost（403）、MediaPost（403）。
- 入选：
  1. AI Hulud 加官方文档：`claude -p` 不弹信任框，仍执行仓库里的 hooks。本项目心跳会从公开 origin 自动快进，`dispatch.ps1` 只加了 `--strict-mcp-config`，没有挡住 hooks。这是本机读代码确认的风险，没有做攻击复现。
  2. claude-model-router：拆给多个 Haiku 子 agent 核对，再由 Opus 汇总。是作者自测，样本小，费用按 API 标价算。
  3. arXiv 2612.03914：Opus 5.5 悄悄改要求的比例为 42.8%。是单人预印本，只读了摘要。
- 落选：GPT-6.3 Astra（只有官方数字，没有本机对照；dispatch 用的是 gpt-6.2-sol）；MOAT（做法本项目大多已在用，写进页脚）；Orca（没写怎样接入订阅，也没有效果数据）；Decepticon 和 Shannon（攻击性工具，和这里的用法无关，没有打开）；Meta WhatsApp（403，且与用户无关）；Qwen4 3060 教程和 595 秒等待（都在 Reddit，没能核实）。
- 没能核实：AI Hulud 的感染规模（只有厂商自述，HN 上没人独立证实）；Codex 和 agy 是否也会读取仓库里的 hooks 或配置；arXiv 论文正文里怎样判定改动，以及作者的利益关系；Astra 的 1.05M 上下文窗口。
- 可疑指令：没有发现。code.claude.com 页面开头有一段给 agent 看的站内搜索 API 说明，属于站点元数据，没有照做。
- 待用户决定（已写进 NEXT）：心跳拉取后，如果 `.claude/`、`.agents/`、`.gemini/`、`.cursor/`、`.vscode/`、`.github/`、`.mcp.json` 有变动，就停下并通知；`dispatch.ps1` 的 `claude -p` 加 `--setting-sources user`，先验证不影响现有用法。两项都要改 `tools/`，无人值守时不改。
