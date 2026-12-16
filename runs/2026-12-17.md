# 2026-12-17

## 无人值守日报

- 取材：`runs/2026-12-17/triaged.json`（mode=llm，agy，391 条 0 回退，`mergedUtc` 与 `merged.json` 一致）的 `top` 12 条，另看了 `merged.json` 里的 Claude Code 2.1.350、Codex 0.178.0、agy 1.5.32。采样窗口 UTC 2026-12-15 21:05:24 至 2026-12-16 21:12:12。
- 采集：YouTube partial（24 个视频读到 23 个，yt-dlp exit 1），complete=false，采样截止不前移。
- 打开的原文：Claude Code 官方文档（ship-command、model-config、env-vars、costs、tools-reference）、GitHub（claude-code 2.1.349 / 2.1.350、issue #113413、codex 0.178.0、agy 1.5.32、werk、SkillRefiner、vabs、screenleap-agent）、Hacker News（DeepSeek 测试讨论）、Hugging Face（hydra-1-flash）、Requesty、getcoai、Simon Willison 博客。网页都经 WebFetch 的小模型转述，引用的数字以原页为准。
- 入选：
  1. Claude Code 2.1.349：修复 MacBook 合盖后反复重发长请求、整夜耗额度。同时补上 12-16 留下的核实项：官方文档确认 2.1.334 起自带 1M 的模型默认 400K 窗口，约 367K 压缩；恢复已超过 400K 的会话、桌面端定时任务等情况是 1M。
  2. `/ship` 与 `/steward`：按官方文档写清提交范围、额度、公开仓库和凭据风险；结论是本项目不用。
- 落选：DeepSeek V4.1 Flash 1214 编码测试（单次运行、发布方卖路由、要按 API 付费）；V.A.B.S（58% 是和装满插件的配置比，比不装插件的 Claude Code 贵约 15%）；Werk（2 星、无效果数据）；SkillRefiner（要带成败标注的执行记录，已搁置）；Screenleap（主程序闭源）；Hydra 1 Flash（321B）；WordPress 迁移（单个自述案例）；Fly Sprites（没有配置和费用细节）；Codex 0.178.0、agy 1.5.32（不需要改做法）。
- 未能核实：Reddit（Meta Muse 拆解）和 X（`/ship` 演示帖，402）打不开；美国 SAFE AI Act 没有打开原帖，也没查法案原文。合盖耗额度和自动压缩都没有在本机测；没有查本机 Claude Code 版本。agy 1.5.32 的发布说明只看到转述，没有提到后台日志整份重写（issue #1641）的修复。
- 可疑指令：没有发现。
