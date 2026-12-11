# xinshu · 番茄新书连载与立项工作台

本仓库同时承载**现行长篇连载主线（主角陆衡，百万字以上男频悬疑无限流）**与**番茄新书立项工具包**。

## 一、现行连载主流程（陆衡新书 · 三对话闭环）

日常推进先看 [AGENTS.md](AGENTS.md)、[新书技能专题路由](专题路由.md)、[当前创作快照](当前创作快照.md) 与 [正式章节索引](正文/README.md)：

| 对话窗口 | 核心职责与读写边界 | 主管入口 |
| --- | --- | --- |
| **创作主对话** | 通读整场副本先交《底牌与承重墙卡》→ 按五章出「原书对照＋独立本书锚点」→ 中途改设定做**双向承重墙巡检** → 剥离原书发《单章开写交接包》与审稿；实时登记规划类 [FBK](docs/creative-feedback-log/README.md) / [SKL](docs/skill-change-log/README.md)，**不写小说正文、不直接改 `正文/`** | [专题路由](专题路由.md) · [情节规划](.agents/skills/xinshu-mystery-plot/SKILL.md) |
| **正文执笔对话** | 仅读正式前文、[当前创作快照](当前创作快照.md) 与剥离原书的交接包写单章完整净正文（或按指令只动指定范围定点改稿，不再输出《作者修改汇总》）；收到作者意见实时登记 [FBK](docs/creative-feedback-log/README.md) / [SKL](docs/skill-change-log/README.md) 并按时落实；用量快见底时按[额度应急机制](.agents/skills/xinshu-mystery-prose/references/web-task-fallback.md)打包专用指令壳转网页版 Task 顶班；**全程隔离参考书防写串** | [正文与审读](.agents/skills/xinshu-mystery-prose/SKILL.md) |
| **归档对话** | 接收正式定稿章节，保真写入 `正文/`（新章入库或同章替换），唯一重建 `正文/manifest.json`、`汇编/当前正文.md`、`当前创作快照.md` 与 `versions/`，回填已登记 FBK 的归档版本并做 GitHub 远端读回核验 | [正文章节归档](.agents/skills/xinshu-chapter-archive/SKILL.md) |

## 二、从零开书立项工具（扫榜 · 选题 · 书名包装）

开启下一本新书或单做立项调研时，可组合或单独调用以下三步：

| 入口 | 适合什么时候用 | 看什么结果 |
| --- | --- | --- |
| [xinshu-scan](.agents/skills/xinshu-scan/SKILL.md) | 查榜、换频道、比较两个大类 | 榜型和取样日、头部与首秀的区别、对标书、证据盲区 |
| [xinshu-idea](.agents/skills/xinshu-idea/SKILL.md) | 挑题材，或者开头漂亮却写不长 | 读者为什么点开、人物第一次要付什么代价、到第 20 章还在争什么，以及各卷的承接 |
| [xinshu-title](.agents/skills/xinshu-title/SKILL.md) | 有了故事，准备定书名和简介 | 候选名与近名、简介、前三章兑现书名的场景 |

[开书示例：冠军的绝招，是我陪他练的](examples/陪练开书卡.md) 展示立项三个环节怎样交接（职业高武候选案例，仅在另开立项时参考）。

## 三、选用哪些来源

优先从高星项目寻找已有实践，再阅读具体材料，逐项决定是否使用。下表星数按 2026-12-06 查看 GitHub 时的页面近似值记录，代表仓库受到的关注。某个类型能否在番茄起量，以该平台同期样本判断。

| 固定版本 | 当时星数 | 在本仓库的用途 |
| --- | ---: | --- |
| [lingfengQAQ/webnovel-writer](https://github.com/lingfengQAQ/webnovel-writer/tree/04e485d0d4d34524b83e219be5d0482557c53334) | 约 8,100 | 参考长篇总纲、分卷、时间线和伏笔管理的思路，独立编写适合立项阶段的检查。GPL-3.0 项目仅作链接参考。 |
| [PenglongHuang/chinese-novelist-skill](https://github.com/PenglongHuang/chinese-novelist-skill/tree/15b6100ceb38b0cda3c0b8fc8934fa68da520cc7) | 约 6,100 | 选入 MIT 章首与章末指南，把承诺、人物行动、章末后果接入书名检查。 |
| [Tomsawyerhu/Chinese-WebNovel-Skill](https://github.com/Tomsawyerhu/Chinese-WebNovel-Skill/tree/96709f477f4b59be856ebb10bec052dd0452b846) | 约 1,100 | 参考前置构思、开篇与卷纲之间的关系。该版本未见明确许可证，保留出处，项目中的练习题与表格独立编写。 |
| [tance-mang/chinese-webnovel-skills](https://github.com/tance-mang/chinese-webnovel-skills/tree/7e797ec9d4fcdd240db1039da8bea77beb86b5df) | 181 | MIT。选用中文网文题材、能力、读者期待和命名参考。 |
| [xiaomomini/fanqie-rank-scout](https://github.com/xiaomomini/fanqie-rank-scout/tree/57787110782bf5554cb819ec263809b67d081ce8) | 2 | MIT。提供番茄分类榜采集程序、测试与历史快照入口，可按日期复查数字。 |
| [tianyayu6/write-web-novels](https://github.com/tianyayu6/write-web-novels/tree/8c8b7cbec3d6b78e12edf98684dcd34c8f3e41e4) | 2 | MIT。补充平台简介、开篇与连载包装参考。 |

随附的第三方材料和许可存放在使用它们的技能目录。扫榜脚本使用 Python 标准库，从仓库根目录可运行离线测试：

```sh
python -m unittest discover -s .agents/skills/xinshu-scan/tests
```
