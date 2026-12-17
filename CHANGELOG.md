# 变更记录

最新在上，每条一行。

- 2026-12-17 `experiments/` 只保留 64 张 CARD.md 和索引，2,183 个原始材料文件（含 `.claude/`、`.agents/` 目录）移出仓库、改为只留本机，`.gitignore` 拦住以后再提交。
- 2026-12-17 加本地脱敏过滤器 `scripts/redact.py`（对照表 `.redact.local` 只留本机）；`--check` 改为按脱敏后内容扫描全部会提交的文本文件，新增飞书租户域名、令牌、App ID 和 Windows 路径规则；`experiments/`、`daily/` 中 142 个文件的本机主目录路径换成 `<HOME>`。
- 2026-12-17 从 AAA 仓库拆出（保留 runs/、reports/、experiments/、ledger.jsonl、CATALOG.md、SOURCES.md 的历史，去掉 2 MB 以上的大文件）。改成四层索引：daily/、experiments/、capabilities/、sources/、leads/、topics/；ledger 按月分片；CATALOG、SOURCES 拆成卡片，原文留在各自 `_legacy/`。迁移生成的卡片标了 `needs_review`。
