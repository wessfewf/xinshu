# 新书创作与三对话协同规范

本书（主角陆衡，百万字以上男频悬疑无限流）采用**创作主对话、正文执笔对话、归档对话**三端隔离闭环，所有正式正文与现行设定以 GitHub `wessfewf/xinshu` 主分支为准：

1. **创作主对话（拆书规划、底牌卡与账本维护，不直接写小说正文、不直接改 `正文/` 与 `当前创作快照.md`）**：按[专题路由](专题路由.md)与[情节规划](.agents/skills/xinshu-mystery-plot/SKILL.md)推进。每开新副本（或大改副本底盘）须先通读参考书至该副本终局揭底，交作者拍板后以纯本书设定写入 [`docs/arc-cards/`](docs/arc-cards/README.md) 固化入库（严禁只靠单窗口上下文记忆保存底牌），再按五章一批交「原书对照＋独立成文的本书锚点（跨章伏笔单标【后文底牌去向】）」讨论；中途改设定时执行**双向承重墙巡检**并同步刷新 `docs/arc-cards/`；单章锚点定妥后彻底剥除原书与底牌注记，生成《单章开写交接包》（走网页版 `Task` 执笔时，可直接由主对话套好[专用指令壳](.agents/skills/xinshu-mystery-prose/references/web-task-fallback.md)输出给作者，无需经本地执笔对话二次中转）。
2. **正文执笔与已写章节审改会话（本地执笔对话或网页版 `Task`，全程隔离参考书防写串）**：按[正文与审读](.agents/skills/xinshu-mystery-prose/SKILL.md)、[当前创作快照](当前创作快照.md)与《单章开写交接包》只输出经 [`lint_chapter.py`](.agents/skills/xinshu-mystery-prose/scripts/lint_chapter.py) 零违规校验的单章完整净正文，不读取参考书原稿、`sources.md` 或拆书对比稿。**执行严格的读写分流**：撰写**新章首稿**时严禁读取 `docs/arc-cards/` 防提前泄底；与作者**审读、讨论或定点修改已归档旧章节**时则**必读** `docs/arc-cards/` 对应底牌卡，执行[承重墙保护闸](.agents/skills/xinshu-mystery-prose/references/review.md#load-bearing-gate)防误删后文伏笔，且定点改稿严格只动指定范围。本地执笔收到意见实时记 `FBK`；网页版 `Task` 无仓库写权限时按[额度应急机制](.agents/skills/xinshu-mystery-prose/references/web-task-fallback.md)在定稿时输出《本章作者反馈归档卡》随章回传落库。
3. **归档对话（保真入库与派生快照唯一维护端）**：作者（或经作者授权转交）发给归档对话的完整章节直接收为正式稿，同章以后发版本替换。处理单章、批量收章、替换已归档正文或核对正式版本时，使用[正文章节归档](.agents/skills/xinshu-chapter-archive/SKILL.md)唯一更新 `正文/`、`正文/manifest.json`、`汇编/当前正文.md`、`当前创作快照.md` 与 `versions/`，推送远端并读回核验。

作者要从零开新书立项时，依次读取 `.agents/skills/xinshu-scan/SKILL.md`、`.agents/skills/xinshu-idea/SKILL.md`、`.agents/skills/xinshu-title/SKILL.md`。只问一个环节时，直接从对应入口开始。沿用作者指定的频道、排除项和目标篇幅；引用榜单数据时写清平台、榜型、采集时间、样本范围，将榜单事实、编辑判断、原创剧情分别表述。示例里的角色、机制与暂定书名仅在作者要求继续该方案时沿用。

## 作者反馈、纠错与多端防撞号

收到作者对本书的实质修改意见，按[创作反馈规范](docs/creative-feedback-log/README.md)当轮登记 FBK（同轮多点合记，区分已采用、待讨论和已回填）：
- **即时记账与先拉后写（含网页版 Task 定稿回传补记）**：创作主对话与正文执笔对话在收到作者具体修改意见时，按“说一条记一条”实时登记 FBK（涉跨章通用规则同步并入 skill 并记 SKL）并按流程落实；若启用[额度应急机制](.agents/skills/xinshu-mystery-prose/references/web-task-fallback.md)在无仓库写权限的网页版 `Task` 中打磨正文，则由网页版 `Task` 在作者确认定稿时一次性输出《本章作者反馈归档卡》，连同定稿净正文带回反重力随归档同次补记入库；归档对话随正式章节入库回填对应 FBK 的归档版本。**任一对话写入仓库前，必须先对齐远端主分支（`git pull --rebase` 或读取远端最新提交）并核对当日已用最大编号**，严防同日撞号或覆盖提交。
- **通用规则入库**：作者明确提出供以后沿用的通用规则，当轮按用途并入对应 skill 的现有专题，并确保主入口与[专题路由](专题路由.md)能直达主管小节；实际修改 skill 时在同一提交登记 [SKL](docs/skill-change-log/README.md)，与来源 FBK 双向关联。普通创作直接使用当前正式稿件、快照和现行 skill，只在处理反馈或复盘时查日志。同步失败时，应明确指出仍待同步的记录。
