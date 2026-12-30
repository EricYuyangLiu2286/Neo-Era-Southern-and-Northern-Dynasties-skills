# 文件归属和脚本写法

> 修改运行文件时按主题查。纯阅读、进度查询可跳过。源目录和 MOD 文件夹、部署及提交规则只见[项目入口](<D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-source/AGENTS.md>)。

- **MOD 的本地化 yml 只放 `localization/simp_chinese/replace/` 与 `localization/english/replace/`**，新建、改名、生成都一样；不在 replace 之外建 yml（作者 2026-11-22）。`static_lints.py` 的 replace 项和源目录 `deploy.bat check` 都会拦。
- **严格限制新建文件（作者 2026-12-08）。** 源目录运行文件里的新内容（含 REPLACE 覆盖）一律写进已有文件，归类照原版同一文件夹：原版按内容包归一个文件的（国家定义、成形、国旗、动态国名、外交博弈、`history/global`、on_actions、脚本值、触发、效果、静态修正、进度条），一条大线只一个文件（美洲是 `nesnd_americas.txt`）；按主题分的（日志、事件、按钮、本地化）写进本主题已有的文件；法律一个法律组一个文件。
  - 只三种情形可新建：① 原版文件的同名副本，只用于不支持 `INJECT:`/`REPLACE:` 的文件夹，或原版条目读入即报错、`REPLACE:` 挡不住的情形（见 script-safety.md §2）；② 作者交办的全新内容线，该文件夹还没有它的文件，只建一个，名字照原版分类取；③ 工具整份生成的文件。拿不准就写进已有文件。不为条目、议题、子主题、一批新键、修复或批次建文件，不拆已有文件。
  - 同一 on_action 的挂钩合进已有那一行，`history/global` 写进已有的 `GLOBAL` 块。给执行者的任务写明放进哪个已有文件；审查时新增文件逐个对照三种情形，不合的并回去。
- **改原版条目用关键字，严禁为改一个条目把原版整个文件搬进来（作者 2026-12-19）。**
  - 支持关键字的文件夹（wiki 列表见 [script-safety.md](script-safety.md) §2），改原版条目一律在 MOD 已有文件里用 `INJECT_OR_CREATE:`、`REPLACE_OR_CREATE:`、`TRY_INJECT:`、`TRY_REPLACE:`、`INJECT:`、`REPLACE:`。这也是引擎处理的先后顺序，文件名只在同种关键字之间决胜；写 `REPLACE:` 的文件按文件名要排在定义该条目的原版文件之后。
  - 只加内容用 INJECT 类，块里只写新增的部分，不抄原版的键值；删改原版内容才用 REPLACE 类，只覆盖那一个条目。
  - 不支持关键字的文件夹按各自规则，见 [script-safety.md](script-safety.md) §2。整文件覆盖是最后手段，交付说明要写明为什么别的办法不行。
  - 给执行者的任务写明这条；审查时新出现的原版同名文件一律退回重做。

## 常用判断

1. **只做被要求的事。** 发现相关问题就列出来问，不顺手扩展成新系统、新事件、新修正或救档分支。
2. **兜底用最小原生守卫：** `?=`、`exists`、`limit`、一个 `hidden invalid_outcome`、`can_revolution_inherit`、`transferable`。只有作者要求、或真实对局出过错的情形，才新增事件、修正或状态变量。对照表见 [content-design.md](content-design.md) §4。
3. **逻辑写在用它的地方。** 只用一次的条件和效果写在日志、按钮或事件里。scripted trigger/effect/value 只在两处以上复用、或需要参数（如原版 `je_tsarpoints_add_partial = { PROGRESS_BAR = … }`）时提取。
4. **引擎行为不确定时**，查 GAME 同类实例和 script_docs 导出（[verification.md](verification.md) §1）。仍无法确定，就写最简单的实现并在交付说明里标出，不为每种可能各搭一层保护。
5. **失败是玩法。** 作者接受战败、失国、短缺和破产；判断的是事件顺序和胜负条件是否按设计发生，不替玩家保证成功。

纠正问题时回到证据，核对同类位置和引用。找不到相关事实时可查 [主题](../lookup/topics.md)、[工具](tools.md) 和工作台同类资料，区分实证和推断。
