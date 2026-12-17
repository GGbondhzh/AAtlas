# 维护与迭代

目标：任何 agent 只读 L0 + L1 + 一张卡就能回答已有结论的问题。维护就是让卡片准确、索引短、过时内容有标记。

## 每次写入后（自动）

`python3 scripts/build_index.py` 重建索引；`--check` 校验字段、上限、疑似密钥和本机路径。GitHub Actions 在每次推送后再跑一次 `--check`。

## 每周整理（可派给小模型）

每项都是独立的小任务：给小模型一张卡或一组卡的路径加本文件的验收标准，不需要给它整个仓库。

| 任务 | 输入 | 验收 |
| --- | --- | --- |
| 复核迁移卡片 | `needs_review: true` 的卡 + 它的 raw | summary 写结论而不是起因；status 与原文一致；改完删掉 `needs_review`；`--check` 通过 |
| 标记过时 | `updated` 早于 90 天的 adopted/trial/manual 卡 | 改成 `stale` 或补一条新证据并更新 `updated` |
| 合并重复 | 同一 topics 下标题相近的卡 | 留一张，其余 `supersedes` 指过去并改 `rejected` |
| 线索升卡 | 同一 key 被反复 `tried`/`adopted` 的线索 | 写成 experiment 或 capability 卡，线索加 `topics` |
| 更新主题卡 | 新卡的 `topics` 字段指向的 topic | 主题卡「现状」反映新结论，正文仍 ≤1,500 字 |

小模型的输出必须过 `--check`，不过就退回，不要由编排 agent 重读原文代劳。

## 什么时候加新领域或新主题

- 某类问题反复出现、要跨 3 张以上卡片才能回答 → 加一张 `topics/` 卡。
- 某类内容不属于现有 6 个领域且会持续产生 → 在 `build_index.py` 的 `DOMAINS` 加一项，SCHEMA 写清卡片位置，CHANGELOG 记一行。这属于结构变更，要用户确认。

## 迭代原则

1. 可以改模板、目录、生成方式，但每次改动在 CHANGELOG 留一行并写依据（链接到实验卡）。
2. 改 `SCHEMA.md`、`scripts/build_index.py`、`AGENTS.md` 要用户确认后再合并。
3. 说明文件与实际不符时，以实际为准并修正文档。
4. 上限是为了省上下文：内容放不下就再分一层，不要调大上限。
