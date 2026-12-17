# 变更记录

最新在上，每条一行。

- 2026-12-17 从 AAA 仓库拆出（保留 runs/、reports/、experiments/、ledger.jsonl、CATALOG.md、SOURCES.md 的历史，去掉 2 MB 以上的大文件）。改成四层索引：daily/、experiments/、capabilities/、sources/、leads/、topics/；ledger 按月分片；CATALOG、SOURCES 拆成卡片，原文留在各自 `_legacy/`。迁移生成的卡片标了 `needs_review`。
