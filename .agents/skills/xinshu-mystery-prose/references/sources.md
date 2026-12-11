# 方法出处（仅主对话与复盘可读 · 执笔勿点）

> **隔离红线**：本页集中收纳本技能早期提炼外部作品与开源项目的溯源索引，**仅供创作主对话方法复盘或作者查证来源时读取**。正文执笔对话及网页版 `Task` 执笔会话在写稿、改稿期间**严禁读取本页或点击页内外部精读链接**，防止他书人名、物件与意象进入上下文造成串味；执笔所需的全部正反例证已在本技能其余参考页内统一替换为《陆衡》第 1—10 章正式定稿。

章位按用户提供文件的顺序。《十日终焉》共1,490条，顺序1359收正篇，1360是感言，其后为人物番外。《诡舍》共1,041条，848是无编号的副本杂谈，1003是原标1002的正篇结尾，1004是感言，1041停在番外的一次进村。连续全文精读与逐条行号都可从[两书研读目录](../../../../研读目录.md)查，也可以直接按顺序查[《十日终焉》定位表](../../../../研读/章节定位.tsv)和[《诡舍》定位表](../../../../诡舍研读/章节定位.tsv)。

## 当场看见的事与后来才说明的事

| 专题 | 适合对照的两种写法 |
| --- | --- |
| 线索显露 | 地兔听到低语、看到墙字，仍认错房间，复盘才知道错误从哪里开始。另一种做法是提前让读者看见新娘进的是谁的房间，主角留到天亮才查。见[《十日终焉》497—503](../../../../十日终焉全文精读/0376起.md)与[《诡舍》575—578](../../../../诡舍全文精读/0521起.md)。 |
| 恐惧与动作 | 异响移向隔壁，可让人终于敢走；不知异响来自哪里，可让人现场找东西核声，选定下一处查找。见[《诡舍》8—9](../../../../诡舍全文精读/0001起.md)与[685—687](../../../../诡舍全文精读/0521起.md)。 |
| 群像对白 | 一个参与者打断轮流发言，给别人想出一种新解；代理争论走不下去时，把选择交还真正要行动的人。见[《十日终焉》3](../../../../十日终焉全文精读/0001起.md)与[742—743](../../../../十日终焉全文精读/0376起.md)。 |
| 告别与回忆 | 两人同在，应雄用接受披风对姐姐的安慰作答；两人不能同时出现，夫妻分别在账本作答。见[《十日终焉》727—731](../../../../十日终焉全文精读/0376起.md)与[《诡舍》599、605—608](../../../../诡舍全文精读/0521起.md)。 |

正文技能写的是可以独立用于新场面的做法。要核某条结论往后到底兑现了多少，另查[《十日终焉》跨批复核](../../../../研读/跨批复核.md)或[《诡舍》跨批复核](../../../../诡舍研读/跨批复核.md)。

## GitHub 专项取用

- 《倚天·宋青书》保留叙述距离的检查；《江照夜·日月同天》取现代人物在不同关系中的措辞和区分亲见、听说的写法。两者的项目人设和句式属于各自作品。母版是独立仓库，《日月同天》内也有项目采用母版的说明；两处同源的规则查一次即可。[宋青书叙述专项](https://github.com/wessfewf/songqingshu2/blob/f755c18c8ea94536c3d211fa95d348230552904a/.agents/skills/yitian-jinyong-style/SKILL.md) · [江照夜与母版](https://github.com/wessfewf/urban-high-martial-webnovel/blob/cf24c6cd1742148b6e4d58d3e011e99d3ee4a8f2/docs/PROSE_MOTHER.md) · [母版信息规则](https://github.com/wessfewf/muban/blob/dbb6e6990e482e029153bc27a7cf217523506cad/versions/0.3.0/modules/information.md)
- 现代汉语对白可按说话目的和两人关系校准。长篇若已经有分章文件和人物档案，可以按人名、别名、口头禅定位待看的章节，再回正文核实。[现代汉语对白校准](https://github.com/HZ-KMNO/web-novel-writing-guidance-skill/blob/24dd6d40099c97c3120dc37942e8dc99263c0259/references/modern-chinese-speech-calibration.md) · [chinese-novelist-skill 跨章统计](https://github.com/PenglongHuang/chinese-novelist-skill/blob/15b6100ceb38b0cda3c0b8fc8934fa68da520cc7/scripts/visual/analysis.mjs)
- lieflat-less-ai-tone 的成稿审读会引用可定位的原句、解释影响、展示修改前后差异。本包把这项意见写成小说审读里的局部比对，示例和处理条件均由本包编写，可直接对现稿使用。若另行采用该工具的公开版开展商业写作，其仓库列有单独的授权说明。[lieflat-less-ai-tone 的审读流程与授权说明](https://github.com/larashero3-dotcom/lieflat-less-ai-tone/blob/fe77df00a27cf94428632ad449a4aecdcb83db41/SKILL.md)

## 重场、章末与台词审读

下表的链接固定到 2026 年 12 月 8 日检视的版本。星数按整个仓库计。取表、剧场选座和排练室的短例均为本包原创。

| 借鉴的项目 | 本包具体取了什么 |
| --- | --- |
| oh-story-claudecode · 9,229 星 | 它把重场里人物接收信息、受阻、揭晓后再反应的次序，从拆书带到执笔。本包在[重场详略](scene.md)按读者已经知道多少，决定是让误会先促成人物行动，还是把篇幅留给知情后的决定。[上游重场与单元交接说明](https://github.com/zenstory-ai/oh-story-claudecode/blob/305561ae8650007a51c39936c8a0fcd731111504/.agents/notes/implemented/feature/2026-12-04-in-scene-information-progression-and-unit-handoff.md) |
| InkOS · 11,664 星 | 把篇幅分给值得展开的行动和后果，对话里的回答要对听者产生作用。引入[重场详略](scene.md)后，缺字数先找哪一次犹豫被写跳了，超长先找解释或对白在哪儿重复，具体改动限定在失衡的场面。[上游场景、对白与篇幅](https://github.com/Narcooo/inkos/blob/21bc2d2a9cde9cdbb31a40b970cd96229d35cf71/packages/core/skills/inkos-long-writing/references/scene-dialogue-and-length-budget.md) |
| chinese-novelist-skill · 6,132 星 | 此前采用其跨章统计，这次另取章末的回声和留白。写进[静场与章末](ending.md)时，给每种收法配了成立条件和下章的接法。本章该给的答案可以先给足。[上游悬念方法](https://github.com/PenglongHuang/chinese-novelist-skill/blob/15b6100ceb38b0cda3c0b8fc8934fa68da520cc7/references/guides/hook-techniques.md) |
| humanizer · 78,118 星 | 它提醒编辑留心一段话有没有回应凭空出现的反对意见。本包把这个判断用于[小说审读](review.md)，遇到无人发问的辩白，先核作者旧稿是否残留了解释，再看是否恰好写出了证人的失口。[上游原规则](https://github.com/blader/humanizer/blob/a32f24407364c74c812b43c15926d638bee1e072/SKILL.md) |
