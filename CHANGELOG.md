# 变更记录

最新在上，每条一行。

- 2026-12-18 加「候选」：agent 每天投来的可试用法（首个来源是 Muse 每日候选）只写进本机 `inbox/picks.jsonl`（gitignore），做完实验写成卡片后用 `--ledger` 写进 `leads/` 才提交；新增 `scripts/add_leads.py`、候选字段校验和本机候选页 `inbox/INDEX.md`；规范在 `inbox/README.md`。
- 2026-12-17 写入实验数据存放规则和脱敏入库规范（MAINTAINING.md：哪些进仓库、哪些只留本机；信息四类、占位符约定、agent 入库步骤）。`experiments/` 放回 87 份过程文稿（RESULT/REPORT/PREREG/TASK 等，已脱敏），日志和输出仍只留本机；travel-planner 的 RESULT.md 含私人行程，不放回。
- 2026-12-17 删掉已停用的旧仓库和 Windows 机器的相关信息：指向旧仓库的链接改成纯文字，本机日志路径去掉旧仓库前缀；删除 experiments/gpu-node、experiments/cross-platform 两张卡和 CATALOG 的「平台可用性」一节。
- 2026-12-17 `experiments/` 只保留 64 张 CARD.md 和索引，2,183 个原始材料文件（含 `.claude/`、`.agents/` 目录）移出仓库、改为只留本机，`.gitignore` 拦住以后再提交。
- 2026-12-17 加本地脱敏过滤器 `scripts/redact.py`（对照表 `.redact.local` 只留本机）；`--check` 改为按脱敏后内容扫描全部会提交的文本文件，新增飞书租户域名、令牌、App ID 和 Windows 路径规则；`experiments/`、`daily/` 中 142 个文件的本机主目录路径换成 `<HOME>`。
- 2026-12-17 从旧仓库拆出（保留 runs/、reports/、experiments/、ledger.jsonl、CATALOG.md、SOURCES.md 的历史，去掉 2 MB 以上的大文件）。改成四层索引：daily/、experiments/、capabilities/、sources/、leads/、topics/；ledger 按月分片；CATALOG、SOURCES 拆成卡片，原文留在各自 `_legacy/`。迁移生成的卡片标了 `needs_review`。
