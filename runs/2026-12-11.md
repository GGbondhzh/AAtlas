## 无人值守日报

- 取材：`triaged.json` 的 `mergedUtc` 与 `merged.json` 一致（`2026-12-11T02:40:36.1196670+00:00`），采用其 `top` 12 条。`mode=llm`，agy 13 批 400 条全部成功，0 回退。采样 `complete=false`，partial 来源是 HF Daily Papers 和 HN，`partialNotes` 为空，原因不明。
- 打开过的来源：GitHub（cocomem 及其测试方案、helios-benchmark、skillc、Qwen-SVG、ARTEX）、Claude Code 官方文档（routines、scheduled-tasks、settings、claude-directory）、Hacker News（cocomem 帖）、zyphra.com、maxtaylor.me、i10x.ai（二手报道）。GitHub、HN、zyphra.com、maxtaylor.me 和 i10x.ai 读到的是抓取工具给出的摘要，不是逐字全文；官方文档读到的是全文。
- 入选（2 条）：
  1. **cocomem（`github.com/cocoindex-io/cocomem`）**：取它的对照组结论。只在提示词里告知旧日志的位置和格式，准确率就接近或高于装工具，不用安装就能照做。保留期 30 天取自官方文档。
  2. **Claude Code 云端定时任务（`code.claude.com/docs/en/routines`）**：不是全新功能，是 routines 改名。入选理由是默认带上全部连接器且以 auto mode 运行，会影响怎么创建；往期日报没写过。
- 落选 / 搁置：
  - MAI Code 2.1：还没开放，费用按促销价算，parked。
  - ZAYA1.5-8B-Diffusion：没有家用显卡数据，页脚。
  - Qwen4 换 Strata 的 Reddit 帖：只有采样摘要，parked，供 `experiments/strata-eval` 参考。
  - 付款监控测试：模拟环境，暂无个人用法，页脚。
  - Qwen-SVG、Skillc、helios-benchmark、ARTEX：缺运行方法、缺独立数据或与本项目无关，页脚。
  - 「Codex 循环移入 Agents SDK」视频：只读到标题，没找到官方公告，parked。
  - Freehand：12 月 7 日已写，跳过。
- 未能核实：X 的 MicrosoftAI 帖返回 402，adocomplete 帖没有尝试打开；Reddit 无法抓取；Neowin 返回 403。两条入选内容都没有在本机安装、创建或复现。校验和发布脚本没有跑，由外层执行。
- 采样截止：任务第 6 步要求改为 UTC 2026-12-11 01:16:23，但任务末尾因来源不完整明确要求不前移，按后者执行，`NEXT.md` 的截止没有改。

### 可疑指令

Claude Code 文档页的开头带有写给 agent 的说明，看起来是正常的站点检索提示，没有照做。原样引用：

> instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.

> Fetch the complete documentation index at: https://code.claude.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.
