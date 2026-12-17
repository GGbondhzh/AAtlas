
## heartbeat breakpoint (12:35 Sydney)

- job `daily` (daily), agent agy, agent runs 1/2, failed ticks 1/3
- error: write: dispatch exit 4 (agy); log .agent/runs/2026-12-09-daily-1
- unfinished steps: write, verify, ledger, publish, commit, notify
- state: `.agent/state/2026-12-09.json`; the next tick resumes here

## 无人值守日报

- 取材：`triaged.json` 的 `mergedUtc` 与 `merged.json` 一致（2026-12-09T02:58:07Z），用其 `top` 12 条。但 `mode=rule-fallback`：agy 4 次调用全部 exit 3，0 条有效，400 条都是规则回退，逐条按原文独立判断。采样 `complete=false`，partial：HF Daily Papers、HN、Reddit、YouTube（`partialNotes`：r/ClaudeCode 第 9 页 422）。
- 打开的原文：claude.dev 博客（PR 每 45 天翻倍与代码审查）、claude.com 更新日志（密码学防护）、aisi.gov.uk（Kimi K3.1 Pro 网络靶场）、GitHub 仓库 NVlabs/nanolize、stablyai/orca、majbal87/silent-hill-rust-remaster，orca.dev、dial.rootatlas.dev，HN 帖 50810048（nanolize）。
- 入选：Anthropic 代码审查一文（作者自述）。理由：给出可直接写进审查提示词的做法（只看新增改动、同类合并、不报风格与既有问题），并提供「用真实出过的错当考题」的评测办法，可接到队列中核对员实验。
- 落选：密码学使用政策（官方，影响面极小，放页脚）；Orca（与本项目额度脚本重合，无人值守不安装，parked）；nanolize（重写本身花费未写、Claude 运行器要 bwrap、无第三方实测，parked）；AISI（只测网络攻防）；Silent Hill 仓库（README 无 agent 工作流）；Dial（只有宣传页）；Muse Ember 1.1、ai-engineering-from-scratch、离职随笔、atomailab 只看标题。
- 未能核实：Reddit 原帖、HF 论文页、YouTube 均未打开；Orca 额度数据怎么取、nanolize 能否在 macOS 跑都没在原文中找到。
- 没改采样截止：本轮 partial，按规则不前移。

## heartbeat breakpoint (14:29 Sydney)

- job `daily` (daily), agent claude, agent runs 2/2, failed ticks 2/3
- error: verify: fact-check dispatch exit 4 (agy); log .agent/runs/2026-12-09-daily-verify-2
- unfinished steps: write, verify, ledger, publish, commit, notify
- state: `.agent/state/2026-12-09.json`; the next tick resumes here only after a human clears attempts/failures in that file

## Strata 能力实测断点（有人值守，用户叫停休息）

- 已做：`gpu.ps1 llm-complete`、`triage-leads.ps1 -Agent strata`；12-08 triage 对照跑完（重合 6/12，1820 秒，6 次调用整批失败）；`strata launch --plan` 查了 256K 与 Qwen4-35B-A3B。
- 未做：失败原因排查、逐批进度输出、`eval.py` 七项能力测试、12-07 对照。详见 `experiments/strata-eval/RESULT.md`「断点与下一步」。
- Strata 仍在 Windows 上运行（用户在场时用 -Force 启动）。
