# 从学习到设计：一条内容线的顶层设计

> 何时读：要给一条牵涉多方、多份日志的内容线做设计或重做之前，例如一个地区、一组国家的关系线，或作者说「想清各方怎么做」「要顶层设计」。
> 不必读：单个报错修复、只改文字、只调数值。
> 本流程以 2026-11-24 印度线重做为原型。实例目录：工作台 `reports/2026-11-24-expansion-journal-patterns/`、`reports/2026-11-24-india-design-review/`。

## 1. 学同类写法，记成体系笔记

- 范围：原版的同类日志全部，加上工坊同类 MOD 的日志。工坊只研究方法、记录方法，不复制（技能 §2）。
- 笔记存工作台 `references/<主题>/笔记.md`。

## 2. 盘点现有内容

现有内容只看代码，不看交接说明。
- v3tree 建索引，列每份日志的持有、完成、失败条件、按钮、进度条、事件。
- 用脚本抽出每份日志的全部 outcome 块，看效果栏里实际写了什么。

## 3. 追出处：哪些是作者定的

- 从对话记录里只抽人打的字：`"type":"user"`，且不是工具结果、跨会话消息或系统提醒。按关键词筛，原文照录，写明时间。
- 对话记录在哪里：
  - Claude 会话：`C:/Users/Eric Liu/.claude/projects/<项目文件夹>/*.jsonl`，文件很大，用脚本只抽人打的字；
  - Codex 会话：`C:/Users/Eric Liu/.codex/sessions/<年>/<月>/<日>/`；
  - 桌面版可以用会话管理的 `search_session_transcripts` 按关键词搜。

## 3.5 设定素材取证

| 素材 | 位置与读法 |
|---|---|
| 世界观、制度、人物（技能内） | nesnd-victoria3 技能的 `lookup/canon/`：narrative-context.md、north-south-institutions.md、worldbook.json、character-book.json |
| 列传的设定 | beiming-biography 技能的 `references/world-canon.md` |
| 人物列传、PPT | 文案目录 `D:/Users/Eric Liu/OneDrive/文档/文案-EMP2286/Modings/北明战国世/` 下的北明人物列传.docx、北明ppet.pptx，用 beiming-biography 技能的 `scripts/extract_ooxml.py` 提取文字 |
| 局势图 | 文案目录 `Modings/` 下的各年代地图。先缩小或按图例裁切，照抄图例，不凭颜色猜归属 |
| 旧项目 | 文案目录 `Modings/` 下的旧 HOI4、EU4、V3 项目，只取设定，不取代码 |

- 说法互相冲突时不调和，列给作者定。
- 年代不同的设定不能直接套用到开局。

## 4. 对照复盘

下结论前先查原版。原版通用的文化少数运动不锁国家，一直有效。

## 5. 顶层设计

结局规则见 `content-design.md` §3「结局要有后果」。

## 6. 分批写提示词

- 只写前一两批。后面的批次等前一批复审后再写。
- 被后来的设计取代的提示词，内容并入新批次，原文件删除。

## 7. 执行与复审的节奏

- 作者要求定时时，用一次性定时任务新开会话执行，例如一小时后开始。主会话用每小时一次的检查看进度。两次检查至少隔 30 分钟，没交付就只记一行，不催、不轮询。
- 交付后按 nesnd-analysis 技能的 `references/batch-review.md` 复审。通过才排下一批，有问题就写修复提示词。
- 调度和每次检查记在一份调度记录里（批次表加检查表）。
