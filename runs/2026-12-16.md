# 2026-12-16

## 无人值守日报

- 取材：`runs/2026-12-16/triaged.json`（mode=llm，agy，400 条 0 回退，`mergedUtc` 与 `merged.json` 一致），用其 `top` 12 条。采样窗口 UTC 2026-12-14 04:52:32 至 2026-12-15 21:05:24，13 个来源全部采到，complete=true。
- 打开的原文：Anthropic 官网（scaling-agents）、GitHub（claude-code issue #116934、CHANGELOG 2.1.340–2.1.348、Hachimi 仓库）、METR 博客、DeepSeek API 更新页、Latent Space（Skydive）。Reddit（www 与 old 都被拒）和 The New Stack（403）打不开。
- 入选：
  1. Anthropic「Evidence from scaling agents」：逐句核对了「四个 Opus 5 约 1.4 倍、单个 Opus 5.5 约 1.9 倍」「准备期加人难提速」「约三分之一输出用于检查」「61,435 次许可请求」。跟本项目派活方式直接相关。
  2. Claude Code issue #116934：VS Code 扩展 2.1.346（Windows）工具结果变成 3–7 倍，回退 2.1.339 恢复；写明只限 Windows + VS Code，CLI 和 macOS 没有报告。
- 落选：ChatGPT/Codex 共用额度（上期已写）；METR 监测研究（没有可操作结论）；DeepSeek V4.1 Flash 1214（厂商跑分，接口不变）；Skydive（套餐和地区受限，数字是厂商自报）；Hachimi（1 星，无评测）；AgentWAF、DeskDive（没打开，相关性低）；DeepSWE 自测（Reddit 打不开）。
- 未能核实：Reddit 的 1M vs 400k 压缩成本帖、97.6% 重读帖、350% token 帖，都只看到标题和摘要；Claude Code 2.1.334 起默认约 400K 压缩只见于第三方文章，官方文档没核实。
- 可疑指令：没有发现。
