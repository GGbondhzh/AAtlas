# 数据格式（schema_version 1）

两种条目：**卡片**（L2，Markdown + 头部字段）和**线索**（L3，JSONL 一行一条）。索引（L0/L1）全部由 `scripts/build_index.py` 从卡片头部生成。

## 层级与上限

| 层 | 文件 | 上限（字符） | 谁写 |
| --- | --- | --- | --- |
| L0 | `INDEX.md`、`index.json` | 1,500 | 脚本 |
| L1 | `<领域>/INDEX.md`、`<领域>/_index/*.md`、`daily/YYYY/MM/INDEX.md`、对应 `index.json` | 3,000 | 脚本（超长自动按状态、月份、分页再分一层） |
| L2 | 卡片 | 正文 1,500；summary 80；title 40 | 产出结论的 agent，或派给小模型 |
| L3 | 全文、报告、原始 JSON、线索分片 | 不限 | 采集与实验 |

## 卡片位置

| 领域 | 卡片路径 | type |
| --- | --- | --- |
| daily | `daily/YYYY/MM/DD.md`，原文在 `daily/YYYY/MM/DD/`（`full.md`、`report.html`、`raw/`） | daily |
| experiments | `experiments/<名>/CARD.md`，原文 `RESULT.md` 等在同目录 | experiment |
| capabilities | `capabilities/<slug>.md` | capability |
| sources | `sources/<slug>.md` | source |
| topics | `topics/<slug>.md` | topic |

以 `_` 开头的目录（`_index/`、`_legacy/`）不是卡片。

## 卡片头部

每行 `键: 值`，值用 JSON 写（字符串加双引号，列表用 `[...]`）。

```markdown
---
id: "exp/x-sources-1206"            # 必填，全库唯一：daily/<日期>、exp/<目录名>、cap/<slug>、src/<slug>、topic/<slug>
type: "experiment"                  # 必填：daily | experiment | capability | source | topic
title: "X 聚合站盲评"               # 必填，≤40 字
status: "parked"                    # 必填：active | adopted | trial | manual | parked | blocked | rejected | done | stale
date: "2026-12-06"                  # 必填，产生日期
updated: "2026-12-11"               # 必填，最后实质更新
summary: "一句话结论，≤80 字"        # 必填，L1 索引直接用它
tags: ["x", "source"]
topics: ["x-data-source"]           # 归入哪些 topics/ 卡（填 slug）
reopen: "什么情况下重审"
raw: ["RESULT.md"]                  # L3 相对路径
supersedes: []                      # 被本卡取代的旧卡 id
by: "claude-opus"                   # 谁写的：模型名、脚本名或 human
needs_review: true                  # 迁移或小模型生成、还没人复核时填 true
---
```

状态含义：`active` 进行中 · `adopted` 采用 · `trial` 试用 · `manual` 只手动用 · `parked` 搁置备选 · `blocked` 被外部条件挡住 · `rejected` 不采用 · `done` 做完、无去留问题 · `stale` 超过 90 天未复核。

## 线索（`leads/YYYY/MM.jsonl`）

```json
{"id": "lead/1a2b3c4d5e", "date": "2026-12-14", "key": "gh:owner/repo", "url": "https://...", "source": "HN",
 "status": "read", "changed": "做了什么改动", "note": "一句话", "reopen": "可选", "via": "可选，来自哪条线索的 key",
 "topics": ["可选"], "by": "写入者"}
```

必填 `date url source status`。带 `verdict` 的行是做过实验的「候选」（agent 投来的可试用法），另须 `key title score`，可带 `ref learn solves saves cost ask card`；没做实验的候选只在本机 `inbox/picks.jsonl`，不入库。规则见 [inbox/README.md](inbox/README.md)，由 `build_index.py` 校验。`status`：seen | read | tried | adopted | parked | rejected | blocked。`id` = `lead/` + sha1(key) 前 10 位。只追加，不改旧行。

## 改 schema

1. 先在本文件写清改动和迁移方法，`schema_version` 加 1，同步改 `build_index.py` 里的 `SCHEMA_VERSION` 和校验。
2. 写一次性迁移，把现有卡片改到新格式，`--check` 通过。
3. CHANGELOG 记一行。这类改动要用户确认后才合并。
