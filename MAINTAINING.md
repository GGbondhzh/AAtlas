# 维护与迭代

目标：任何 agent 只读 L0 + L1 + 一张卡就能回答已有结论的问题。维护就是让卡片准确、索引短、过时内容有标记。

## 每次写入后（自动）

`python3 scripts/build_index.py` 重建索引；`--check` 校验字段、上限，并按脱敏后的内容扫描所有会提交的文本文件（含 `experiments/`、`daily/`）里的疑似密钥、本机路径和飞书租户信息。GitHub Actions 在每次推送后再跑一次 `--check`。

## 脱敏：入库规范

仓库是公开的。任何 agent 往这里写东西，都先按下表给信息分类，再决定怎么处理。

| 类别 | 例子 | 处理 |
| --- | --- | --- |
| 1. 密钥和登录凭据 | API key、token、cookie、App Secret、密码、验证码、登录状态 | 任何文件都不写，也不登记到对照表。日志里出现就删掉那一行，或写成 `<REDACTED>`。已经推上去的，先让用户作废并重新生成，再改历史。 |
| 2. 本机和账号标识 | 本机绝对路径、用户名、机器名、内网地址、飞书租户域名、文档或知识库 token、App ID、用户本人的邮箱和手机号 | 本机要保留完整值时，登记到 `.redact.local`，提交时会自动换成占位符。不需要的，直接写相对路径或占位符。 |
| 3. 用户的私人信息 | 行程（目的地、日期、住宿）、住址、健康、家庭、财务、用户档案 | 不进仓库。结论里用得到的，改写成不带个人细节的说法，例如「一次 3 日城市行程」。 |
| 4. 第三方公开内容 | 抓来的帖子、论文和榜单里的作者名、公开邮箱 | 这是数据，原样保留。不要据此去收集或拼凑某个人的信息。 |

占位符用尖括号加大写：`<HOME>`（本机主目录）、`<FEISHU_TENANT>`、`<FEISHU_DOC_TOKEN>`、`<EMAIL>`、`<HOST>`。一个真实值对应一个占位符，不同的值不要共用同一个占位符。

### 本机过滤器

1. 每台机器 clone 后执行一次 `python3 scripts/redact.py install`（只写本机 `.git/config`）。
2. 在仓库根目录建 `.redact.local`（已被 `.gitignore` 忽略，永远不提交），每行一条 `真实值 => 占位符`：

   ```
   你的租户.feishu.cn => <FEISHU_TENANT>.feishu.cn
   /Users/你的用户名 => <HOME>
   ```

3. 之后照常编辑和提交。`git add` 时真实值会换成占位符，所以 GitHub 上只有占位符。检出时占位符会换回真实值，本机文件保持完整。改了对照表后，执行 `git add --renormalize .`。

### agent 入库步骤

1. **先选材料。** `experiments/` 只提交 `CARD.md` 和过程文稿：`RESULT.md`、`REPORT.md`、`PREREG.md`、`TASK.md`、`JUDGE.md`、`SPEC.md`、`QUIZ.md`、`KEY.md`、`VERIFY.md`（`.gitignore` 按这份白名单放行）。日志、模型输出、JSONL、脚本、图片和第三方技能原文只留本机。别的目录照 AGENTS.md。
2. **再跑检查。** 执行 `python3 scripts/build_index.py --check`。它会先按 `.redact.local` 替换，再扫描所有会提交的文本文件。报错时，第 1 类删掉，第 2 类登记对照表或改写。不要为了通过检查去放宽规则，也不要往 `SECRET_OK` 里加真实值。
3. **最后人读一遍。** 检查拦不住第 3 类，也拦不住散在句子里的地点、日期和人名。提交前用 `git diff --cached` 自己过一遍，凡是关于用户本人的，都按第 3 类处理。
4. **遇到新的敏感样式**，在 `build_index.py` 的 `SECRET` 里加一条规则，并在本节补一行。这属于结构变更，提交到分支，等用户确认。
5. **拿不准就不提交**，先问用户。

历史提交里已有的内容，过滤器管不到。真要清掉，需要用户确认后用 `git filter-repo` 重写历史并强推。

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
