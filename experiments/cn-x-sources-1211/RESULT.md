# X 与中文平台免登录入口普查（2026-12-11）

起因：X 只靠 AIHOT 转手，xfeed 和 X榜单 被 Cloudflare 挡；中文平台里只有 V2EX 进了每日采样。要找能每天免登录、稳定读取的入口，按可行性和价值排序，挑最好的先接进来。

## 做法

所有入口都用 Mac 上的内置浏览器直接打开，**不登录、不过验证**。之所以没用 curl，是因为本轮的云端容器和本机 VM 都连不了这些站。读到 JSON 或 RSS 后，在同一个源下用 `fetch` 再看几个相邻接口。浏览器能读到，不等于脚本直连也能读到，最后的差别靠 Mac 上 pwsh 实跑来确认（见文末）。

## 结果（按「能不能每天稳定采 × 对本站有没有用」排序）

| 排名 | 平台 / 入口 | 免登录实测 | 价值判断 | 去留 |
| ---: | --- | --- | --- | --- |
| 1 | 掘金「人工智能」热榜 `api.juejin.cn/content_api/v1/content/article_rank?category_id=6809637773935378440&type=hot` | GET 200，`err_no=0`，20 条，含标题、作者、阅读与点赞数；`ctime` 恒为 0（没有发布时间） | 当天榜上有「agent swarm 调度 20 个 codex 做 rust 重写」「Agent Harness 架构演进（Pi、OpenCode）」「Strata 与 llama.cpp 实测只快 4%」等中文一手实践，主题对口 | **接入**：`discover.ps1 -Juejin` |
| 2 | linux.do `/latest.rss`、`/top.rss?period=daily` | 两个 RSS 都是 200；JSON（`/top.json`）在浏览器里也弹 Cloudflare 质询；robots 禁止 `/c/*.rss`（分版块 RSS），允许全站 RSS；`Content-Signal: ai-train=no, use=reference` | 开发调优版几乎全是 Claude Code、Codex、Qwen4 本地部署实测。但最新 30 条只覆盖约 1 小时，每日热门混着生日和抽奖帖 | 暂不接：pwsh 用项目 UA 直连 403，curl 同 UA 为 200，要不要改走 curl 等用户决定（见 [follow-builders-1211](../follow-builders-1211/RESULT.md)） |
| 3 | follow-builders `feed-x.json`（raw.githubusercontent） | 200；`generatedAt` 2026-12-11 06:35Z，回看 24 小时，16 个账号 34 帖（bcherny、claudeai、steipete、thsottiaux 等） | 唯一能稳定拿到的 X 一手原帖。11-26 盲评低于关键词组（[runs/2026-11-26](../../daily/2026/11/26/full.md)），当时还没有 triage 语义粗分 | 重评后维持手动（见 [follow-builders-1211](../follow-builders-1211/RESULT.md)） |
| 4 | 量子位 RSS `www.qbitai.com/feed` | 200，近一天约 10 条 | 行业新闻，偏融资、发布会，实操少 | 可以往 feeds.json 加一行，先不加 |
| 5 | Bluesky `public.api.bsky.app` | `searchPosts` 403（不登录不给搜）；`getAuthorFeed`、`getFeed`（自定义 feed）200 | 「AI/ML Feed: Blend」抽查 8 条大多是吐槽和闲聊 | 不接 |
| — | X：nitter.net / xcancel / fxtwitter | nitter.net 410；xcancel 451（停服）；fxtwitter `/2/profile/<名>/statuses` 500 或 404，`/2/search` 503（"X/Twitter search is unavailable due to current API limitations"）；只剩单帖与资料接口能用 | — | 不可用 |
| — | 微博 `weibo.com/ajax/side/hotSearch` | 403 | — | 不可用 |
| — | 知乎 `api/v3/feed/topstory/hot-lists/total` | 401 | — | 不可用 |
| — | 公众号 | 未实测。已知做法（WeWe RSS、wechat2rss）都要微信读书登录或付费；这条是推测 | — | 不可用 |

抖音（搜索页弹验证码）、B 站（字幕要登录）、小红书（xhs-reader 要扫码登录）沿用之前的结论，见 NEXT「已知缺口」和 [travel-planner](../travel-planner/RESULT.md)。

## 接入：`-Juejin`

- 分支写在 `tools/discover.ps1` 里，按 Trendshift 的方式处理成**快照源**：榜单没有发布时间，所以统一打采集时刻的时间戳并截到窗口内，保持榜单顺序。标题格式是 `<标题> (<作者>) [Juejin #名次]`，链接 `https://juejin.cn/post/<id>`，摘要取 `brief`（热榜接口一般为空）。`err_no` 不为 0 或一条都解析不出时，这个源记为失败，不影响其他源。分类可以用 `-JuejinCategory` 换（必须是纯数字）。
- `merge-leads.ps1`、`triage-leads.ps1`：标题去后缀的正则认得 `Juejin #N`；平台名记为 `juejin`，按经验类（experience）归轨；分层抽样时排在 V2EX 后面。没有放进 triage 的 `snapSources`，因为那份名单是给仓库榜单降权用的，掘金的条目是文章，不是仓库。
- `heartbeat.ps1` 的每日采样加上 `Juejin = $true`。
- 测试：`test-discover.ps1` 新增一个用例（按名次排序、跳过坏行、时间戳落在窗口内、`err_no` 和空榜都只告警）。和同时进行的重试改动合在一起是 33/33，只算 HEAD 加本次改动是 30/30（容器里的 pwsh 7.5.4）。
- 注意：热榜是快照，没有历史数据，漏采的日子补不回来。默认每源每天 12 条，所以 20 条里只进前 12。

## 撤回

`git revert` 本次提交即可。心跳去掉 `Juejin = $true` 后，会立刻停止采样。
