---
name: xinshu-mystery-prose
description: 按创作主对话发来的独立《单章开写交接包》写中文男频悬疑无限流净正文，或按指令执行定点修订与局部审读。供正文执笔对话落笔及主对话审稿使用；执笔对话全程隔离参考书原稿与拆书对比稿防写串。要改谜底或人物决定时转回创作主对话讨论。
---

# 悬疑无限流的正文与审读

从上一章正式正文末段与当章《单章开写交接包》接下去。执笔对话仅读取已归档正式正文、[当前创作快照](../../../当前创作快照.md)、本技能及交接包，**绝不读取参考书原稿、带原书对照的拆书稿或 `references/sources.md`（外部出处索引仅供主对话复盘溯源，执笔勿点），防止他书人名、道具与句式串味**。**读写分流铁律**：写**新章首稿**时严禁读取 [`docs/arc-cards/`](../../../docs/arc-cards/README.md) 底牌卡以防提前泄底；与作者**审读、讨论或定点修改已归档旧章节**时，则**必须先读** [`docs/arc-cards/`](../../../docs/arc-cards/README.md) 对应场次底牌卡，执行[承重墙保护闸](references/review.md#load-bearing-gate)防误删后文伏笔。开场前想清楚谁在场、他相信什么、他凭什么迈出下一步；写到他看到、听到或误会了什么，让下一步动作显出变化。执笔落章与改稿时只输出完整净正文（不再附《作者修改汇总》）；平时收到作者具体修改意见时，按[创作反馈规范](../../../docs/creative-feedback-log/README.md)说一条记一条并按流程按时落实；定点改稿时严格只动指定范围，其余段落逐字不动；仅作审读时指出原句位置、具体读感和最小改法。

## 陆衡这本书的正文约定

新写正文默认一句一段，对白单独起行。环境、外貌和神态只留能触发判断或动作的细节。严守[刮定语四条硬红线](references/review.md#concrete-wording)：单名词前禁叠双定语（禁 `A、B的C` 长定语串），新怪物或新物件出场禁贴全身静态外貌单（硬度、盲区、材质拆进交手或触碰动作里逐拍露出），砍净评语词与不合现场光速的微距修饰，交稿前逐句刮除多余“的”字修饰。对白严守[交接包转口语红线与常驻角色声线卡](references/voice.md#anti-mechanical)（禁照抄交接包书面提纲词、禁“为什么不……反而……”机械反问接话）。近身死斗严守[近身搏杀与伤位物理守恒](references/dread.md#close-combat)；陆衡未强化阶段为现实顶级特种兵人体极限，肉身爆发力仅比邵平 `15 分` 基础身体强化差一线，既不写成文弱军师，也绝非手撕硬壳丧尸的超人类。遇到对峙、威胁、反呛或迫近的危险，让冲突尽早落到人物眼前要办的事上，沿用已归档开篇章节快切直给的节奏。全书体系表述统一使用“末日游戏”（游戏、玩家、任务、关卡、候场厅等，严禁出现“考试、死考、考生、考题、题面、考场、候考、考满、考过、交卷”），怪物统一称“丧尸”（严禁出现“异种”）；陆衡蒙冤入狱时长统一为“两年半”；暂不设单章字数硬指标。交稿前强制运行统一校验脚本 [`scripts/lint_chapter.py`](scripts/lint_chapter.py) 直至 `0 违规`。

按落笔位置查：[短段与对白分行](references/review.md#short-paragraphs) · [交接包转口语与声线卡](references/voice.md#anti-mechanical) · [近身搏杀与伤位守恒](references/dread.md#close-combat) · [环境、外貌和神态的取舍](references/dread.md#functional-detail) · [刮定语四条硬红线](references/review.md#concrete-wording) · [统一硬检脚本](references/review.md#automated-lint) · [对峙、反呛与危机的节奏](references/scene.md#conflict-pressure) · [额度应急转网页版 Task](references/web-task-fallback.md)。

## 额度应急模式（转交网页版 Task 顶班）

当反重力用量快见底、作者提示“额度快见底／转网页版 Task”时，执笔对话**立即停止在本地直接输出整章首稿或多章重写**（且严禁调用浏览器工具操控网页），改按[网页版 Task 应急顶班规范与专用指令壳](references/web-task-fallback.md)执行：只负责将当章交接包套入【网页版 Task 零掉质专用指令壳】输出给作者复制去网页版 `Task` 跑首稿；待作者粘回定稿净正文（及《本章作者反馈归档卡》）后，仅用本地脚本执行定点微调、反馈补记与就地归档推送。

## 按当前问题选一页

| 写到哪里卡住了 | 直接读 |
| --- | --- |
| 反重力额度快见底，需转交网页版 Task 写新章首稿或跑多章体检且不掉质量 | [额度应急机制与专用指令壳](references/web-task-fallback.md) |
| 台词像背提纲、接话老用反问句，或拿不准陆衡/邵平/周桐等六人开口分寸 | [交接包转口语与人物声线卡](references/voice.md#anti-mechanical) · [群像对白调度](references/voice.md#group-dialogue) |
| 近身死斗动作糊成一团、容易漏算断臂/伤手/拔枪占用，或同一种怪声再现 | [近身搏杀与伤位守恒](references/dread.md#close-combat) · [恐惧与现场动作](references/dread.md) |
| 证词是真的，谁把意思听错了？读者现在该知道屋里有什么吗？ | [视角与线索呈现](references/clue.md) |
| 一场摊牌两句就说完，大段对白却走不动；明牌后哪里略写、哪里值得扩写 | [悬疑重场的详略](references/scene.md) |
| 通关后该跟谁、章末总靠硬断、想安静收场并让下章接得上 | [静场与章末](references/ending.md) · [安静收章](references/ending.md#quiet-ending) |
| 同一幕要换人再讲；人物前史交代完毕，怎样接回眼下没答完的话 | [重写同一时刻与人物前史](references/reprise.md) |
| 交稿前跑统一硬检脚本、核对同物异名、判断一句主动辩白该不该删 | [统一硬检脚本](references/review.md#automated-lint) · [审读与局部修订](references/review.md) · [辨认失口和多余解释](references/review.md#unasked-denial) |

若作者说“读者猜不到”，先看交接包锚点已有的事实。已经有能分辨两种解释的证据，就改它出现时的站位、次序或措辞。仍缺能区分两者的事实，转回创作主对话查[情节的线索验证](../xinshu-mystery-plot/references/reveal.md)。

平时读一页就可动笔。两个办法都可用时，先问这段希望读者担心谁、等谁行动，根据答案选一个。
