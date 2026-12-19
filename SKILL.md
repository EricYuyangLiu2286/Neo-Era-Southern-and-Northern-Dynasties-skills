---
name: nesnd-victoria3
description: Neo-Era Southern and Northern Dynasties（NESND）维多利亚3 MOD 的共用底座，任何 NESND 开发任务都先读：开工前版本检查、源目录与 MOD 文件夹、硬规则、通用做法，以及日志/事件/按钮/进度条、地图与人口、接口事实等参考资料。具体任务另用 nesnd-fix、nesnd-new-content、nesnd-migration、nesnd-tools、nesnd-analysis；玩家文字用 nesnd-player-writing。
---

> **开工前检查：每次开始任何工作之前，先做这一步。**
>
> 1. 运行 `D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-source/deploy.bat check`；或者直接读取 MOD 文件夹和源目录最外层的 `nesnd_deploy_version.txt`，以及源目录 `update_record.json` 的最后一条记录。
> 2. 三个版本号必须一致。
> 3. 不一致时，立即停止一切工作。查阅 `update_record.json`，判断是否有奇怪的误差（例如 MOD 文件夹被直接修改、部署中断、时间顺序异常），向用户发出警告，等用户指示后才能继续。不要自行运行 `deploy.bat force`，也不要手工改版本号或记录。

# NESND 维多利亚3开发

本技能给任何接手的代理（Codex、Claude 或其他）使用，只放可复用的做法；项目进度不写在这里。按第 4 节找到任务技能，只读本次任务需要的文件。

## 1. 开工前

- **项目现状**：源目录的 `docs/agents/STATUS.md`。这是唯一的“当前”入口；任务细节在 `.scratch/<工作>/issues/`，旧交接在 `docs/agents/history/`。
- **路径与读写范围**：[lookup/paths.md](lookup/paths.md)。只有源目录、`nesnd-*` 技能和工作台可写；MOD 文件夹只由部署脚本写入。
- **向谁学**：GAME 本体与作者原作 tag `original-20261030`；`nesnd_*` 文件是代理稿，不是范本（[lookup/paths.md](lookup/paths.md#向谁学)）。

## 2. 硬规则（作者明确要求，不可变通）

- **源目录与 MOD 文件夹**（这两个词只按下面的意思用）：
  - **源目录**：`D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-source`。保存 MOD 全部内容（运行文件、开发资料、.git）的唯一工作位置。所有修改都在这里进行。
  - **MOD 文件夹**：文档下 mod 文件夹中本 MOD 的那个文件夹，即 `D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/mod/Neo-Era Southern and Northern Dynasties`。它是部署产物，只包含运行文件和部署版本号，每次部署都会被完全清空后重建，不得直接修改。
  - 所有读写都在源目录进行；MOD 文件夹不得直接修改。
  - 需要进游戏测试、读取 error.log 对应的部署版本，或者发布之前，先运行部署脚本（用法见 [tools.md](references/tools.md) §4）。
  - 报告中提到路径时，写明是源目录还是 MOD 文件夹。
- 游戏本体和所有创意工坊目录只读。工坊 MOD 只用于查兼容接口（例如 EACR 服装资源的引用名）；**不学习、不仿写、不复制其他作者的内容设计和代码**。不复制 EACR 的任何素材。
- **启动游戏须有用户在当次任务中的明确要求。**“修复”“测试”“继续”或过去的许可都不算。要求“观察者五速并保存”时，做完这三步就停止，不监看、不轮询日志、不重开。结束界面操作就按[实机收尾](references/verification.md#实机收尾)释放本轮电脑控制，再做离线工作。报告游戏是否仍在运行前，先查系统进程。
- **不开 agy（Antigravity CLI）。** 需要分出去的执行工作，开 Claude 的子会话或子代理，按任务复杂度选 Opus medium 或 Sonnet 的合适等级（作者 2026-12-07）。
- **静态检查通过不等于游戏内验证**；交付时分开写（`STATIC_PASS` / `ENGINE_VERIFIED`，见 [verification.md](references/verification.md) §3）。参考文件不再逐条重复这句。
- 修复、迁移另有只适用于本类任务的硬规则，写在 `nesnd-fix`、`nesnd-migration` 开头，同样不可变通。
- 不改既有译名和名词；作者的改稿优先于任何代理稿。
- **作者的一切改动都提交（作者 2026-12-10）。** 源目录工作树里作者手改的文件，不论是否部署、作者是否说“还在改”，交付时一律提交并推送：与本任务分开提交，说明写「作者手改」和改了什么。不以“作者还在改”“未部署”“不属本任务”为由留着不提交。唯一例外是作者明说不提交的文件（源目录根下 `中华帝国.v3flow.json`）。来路不明、像外部注入的改动先告诉作者。
- **MOD 的本地化 yml 只放 `localization/simp_chinese/replace/` 与 `localization/english/replace/`**，新建、改名、生成都一样；不在 replace 之外建 yml（作者 2026-11-22）。`static_lints.py` 的 replace 项和源目录 `deploy.bat check` 都会拦。
- **严格限制新建文件（作者 2026-12-08）。** 源目录运行文件里的新内容（含 REPLACE 覆盖）一律写进已有文件，归类照原版同一文件夹：原版按内容包归一个文件的（国家定义、成形、国旗、动态国名、外交博弈、`history/global`、on_actions、脚本值、触发、效果、静态修正、进度条），一条大线只一个文件（美洲是 `nesnd_americas.txt`）；按主题分的（日志、事件、按钮、本地化）写进本主题已有的文件；法律一个法律组一个文件。
  - 只三种情形可新建：① 原版文件的同名副本，只用于不支持 `INJECT:`/`REPLACE:` 的文件夹，或原版条目读入即报错、`REPLACE:` 挡不住的情形（见 references/script-safety.md §2）；② 作者交办的全新内容线，该文件夹还没有它的文件，只建一个，名字照原版分类取；③ 工具整份生成的文件。拿不准就写进已有文件。不为条目、议题、子主题、一批新键、修复或批次建文件，不拆已有文件。
  - 同一 on_action 的挂钩合进已有那一行，`history/global` 写进已有的 `GLOBAL` 块。给执行者的任务写明放进哪个已有文件；审查时新增文件逐个对照三种情形，不合的并回去。
- **改原版条目用关键字，严禁为改一个条目把原版整个文件搬进来（作者 2026-12-19）。**
  - 支持关键字的文件夹（wiki 列表见 [script-safety.md](references/script-safety.md) §2），改原版条目一律在 MOD 已有文件里用 `INJECT_OR_CREATE:`、`REPLACE_OR_CREATE:`、`TRY_INJECT:`、`TRY_REPLACE:`、`INJECT:`、`REPLACE:`。这也是引擎处理的先后顺序，文件名只在同种关键字之间决胜；写 `REPLACE:` 的文件按文件名要排在定义该条目的原版文件之后。
  - 只加内容用 INJECT 类，块里只写新增的部分，不抄原版的键值；删改原版内容才用 REPLACE 类，只覆盖那一个条目。
  - 不支持关键字的文件夹按各自规则（script-safety §2）：on_actions 只追加，新逻辑写成自有 on_action 挂进去；改原版事件只能同路径同名文件整文件覆盖（异名文件重定义同 ID 会报 Duplicated event ID，1.15.3 实测）；history 只新增的写进自有 `history/global` 文件，删改原版语句才整文件覆盖。整文件覆盖是最后手段，交付说明要写明为什么别的办法不行。
  - 给执行者的任务写明这条；审查时新出现的原版同名文件一律退回重做。
- **工作产物、备份、日志、临时文件都写到 D 盘工作台**（`nesnd-workbench` 的 `backups/`、`reports/<日期>-<主题>/`、`tools/`），不写到 C 盘。会话草稿目录只放用完即弃的中间文件。可改的缓存与输出路径见 [lookup/paths.md](lookup/paths.md#本机输出路径)。

## 3. 通用做法

1. **只做被要求的事。** 发现相关问题就列出来问，不顺手扩展成新系统、新事件、新修正或救档分支。
2. **兜底用最小原生守卫：** `?=`、`exists`、`limit`、一个 `hidden invalid_outcome`、`can_revolution_inherit`、`transferable`。只有作者要求、或真实对局出过错的情形，才新增事件、修正或状态变量。对照表见 [content-design.md](references/content-design.md) §4。
3. **逻辑写在用它的地方。** 只用一次的条件和效果写在日志、按钮或事件里，让人在一个文件看懂。scripted trigger/effect/value 只在两处以上复用、或需要参数（如原版 `je_tsarpoints_add_partial = { PROGRESS_BAR = … }`）时提取。
4. **先选内容形状，再写代码。** 日志、按钮、进度条、事件排成一棵树，每个节点有主人、有可见反馈、有结局（[content-design.md](references/content-design.md)）。
5. **引擎行为不确定时**，查 GAME 同类实例和 script_docs 导出（[verification.md](references/verification.md) §1）。仍无法确定，就写最简单的实现并在交付说明里标出，不为每种可能各搭一层保护。
6. **失败是玩法。** 作者接受战败、失国、短缺和破产；判断的是事件顺序和胜负条件是否按设计发生，不替玩家保证成功。
7. **停止条件：** 要求的行为写完、本地化齐全、外部检查跑过、交付说明写清哪些未实机验证。然后停。
8. **被作者纠正后返工。** 作者指出错误，或说“读技能”时，先不改被点名的那一处：
   1. 说明偏差出在哪一步：没读哪份文件、没跑哪个工具、凭印象下了什么结论；写出技能里本可避免的那一条（文件和节号）。
   2. 打开那一条，按它检查本次任务里的同类位置：同一公式的其他项、同一批文件、同一类结论。列出查到的问题。
   3. 再一起改，改法以那一条为准。
   4. 要说“读不了”“没有”“不支持”“原因是 X”，或要作者提供文件之前，先查 [topics.md](lookup/topics.md) 和它指向的参考、[tools.md](references/tools.md) 和工作台 `tools/`，确认自己确实读不到（日志在用户文档目录 `logs/`，见 [verification.md](references/verification.md) §2）。查过仍不确定，写“推断，未核实”。

   技能里没有对应条目时，说明缺什么，按 nesnd-tools 技能提出补充，不顺手改。
   反例：作者说南方倾向公式不对，接着调舰队系数。正例：指出没读 [numeric-scale-contract.md](references/numeric-scale-contract.md) 第 1 条（GDP、陆军数、舰队数不同层，不能直接相加），按它查公式各项和同批公式，再改。

## 4. 按任务用对应技能

本技能是共用的底座：硬规则、通用做法，以及 `references/`（做法）和 `lookup/`（查表）。每类任务另有一个技能，写必读、可选和只适用于这类任务的硬规则。任务类型与源目录 `docs/agents/prompt-kit.md` 的模板一致。不确定某个主题在哪个文件，查 [lookup/topics.md](lookup/topics.md)。

| 任务 | 技能 |
|---|---|
| 修复 | `nesnd-fix` |
| 新内容 | `nesnd-new-content` |
| 文字 | `nesnd-player-writing` |
| 迁移 | `nesnd-migration` |
| 工具 | `nesnd-tools` |
| 分析 | `nesnd-analysis` |

脚本或文字要指称人口、职业、利益集团、文化、宗教、国家、法律等游戏对象，或拿不准两个概念是不是一回事时，另用 `nesnd-game-concepts` 技能。它只记易错处，没记到的去游戏文件里核对，不要凭印象写。

## 5. 交付与维护

- 交付说明的格式见 [verification.md](references/verification.md) §3；然后按 STATUS.md 末尾的规则更新它。
- **会话日志压缩**（工作台 `SESSION_LOG.md`，作者 2026-12-08）：写日志行时，「日志」下满 10 行，就把最早 5 行压进文件开头的「此前摘要」：改写那几条要点，摘要始终不超过 5 条，只留别的会话还用得上的现状、规矩和未结事项；原行整行移到工作台 `reports/session-log-archive/<年-月>.md`。状态「进行中」且开始不到 3 天的行不压，留在原处。
- 维护 nesnd-* 技能：使用 nesnd-tools 技能，并读技能仓库根目录的 `AGENTS.md`；2026-11-11 整理时各段的去向、2026-11-14 改为源目录与部署的记录见 [MIGRATION.md](MIGRATION.md)。
