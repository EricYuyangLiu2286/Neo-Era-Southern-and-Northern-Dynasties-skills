# 检查、日志、备份与交付

> 何时读：每次交付前；写完脚本跑外部检查时；读 error.log 时；实质修改前做备份时。不必读：纯设计讨论。

## 1. 检查顺序

1. **写之前**：在 GAME 找到同类实例，读它的调用者、effect/trigger 和本地化。接口名以用户文档目录 `docs/effects.log`、`triggers.log`、`modifiers.log`、`on_actions.log`、`event_targets.log`、`custom_localization.log` 为准（当前版本的 script_docs 导出；游戏更新后请作者重新导出）。
2. **写之后，游戏外**：
   - Paradox Modding Toolkit（VS Code 扩展 `JDeffner.px-toolkit`，或命令行 `px-lsp`）：解析、作用域补全、括号/BOM/本地化头/缺失事件诊断，集成 vic3-tiger，有按触发顺序排列的事件图和本地化覆盖视图。它的规则可能落后于最新游戏版本，报错先对照 GAME 再判断。
   - 本技能 `tools/lib/pdx.py`（保序解析，保留重复键）、`tools/lookup/audit.py`（GAME+MOD 数据图）、`tools/lib/catalog.py find <名称>`（定位符号的真实路径与行号）。
   - 交付前跑 `tools/check/static_lints.py`，扫三类 Toolkit 查不出、只在加载或显示时报错的问题：缺 UTF-8 BOM、可见结局缺 `color`、会生成说明的条件里有随遍历对象变化的 `any_*` 比较（规则见 [journal-display.md](journal-display.md)）。它还查本地化位置，规则见源目录 `AGENTS.md` 的项目约束。
   - 查一个具体问题就写一个小检查，不建通用模拟器。为一个内容估算概率和数值时，按 [tools/simulate](../tools/simulate/README.md) 为它单写一个模拟，放在该任务的报告目录。
   - 声称某些对象相互连接时（结构梳理、调用链），做两项防幻觉检查：随机抽若干条边回原文件逐行核对；反向检查——每个对象的 id 在原文中的每处出现，都能由一条边或定义解释。内容树报告自带这两项，见 nesnd-analysis 技能的 `references/content-tree.md`。
3. **游戏内**：只在用户当次明确要求时启动（见源目录 AGENTS.md）。通常由作者自己测试，代理读作者留下的日志。

现成的检查脚本（Toolkit 语言服务器、Tiger 前后对比、按 script_docs 交叉检查）见 [tools.md](tools.md)。

## 1.1 检查通过后仍漏掉过的写法〔1.15.3；2026-12-27 一局 error.log 与当日修复的实例〕

这些都在「静态检查通过」之后才被作者或日志发现。交付前逐条过；每条是会出错的写法、正确写法、怎样查。第 1、5、7、8 条已进 `tools/check/static_lints.py`（`args`、`province`、`rmmod`、`barclamp`）。

作者 2026-12-27：「检查结果仅代表受测条目代码无误，实际检查时要根据设计意图进行判断，并非A必然等于B，也不能机械规制所有设计必须按照受测条目设计。」

1. **带参数的脚本效果或触发器，调用处多传了正文没有用到的参数。** 整段编译失败，调用等于什么都没做；启动时报 `Compiling source for <名字> failed for unknown arguments`。改正文里的 `$参数$` 后，同步改每一处调用。查：`static_lints.py` 的 `args`；启动段 error.log 搜这句。
2. **日志开启当刻完成条件就成立。** 开启即结束。`immediate` 里给日志设「已开启」变量，完成条件先读它（成例：`ce_cne_land_draft.txt` 的 `nesnd_cne_urban_provinces`）。查：逐本日志问「刚开启时每个结局的条件是真是假」。
3. **判本国身份只写 `c:TAG ?= this`。** 改号后恒假。写 `OR = { c:TAG ?= this was_formed_from = TAG }`。拿 `c:TAG = { … }` 当作用域发事件、加修正的，改号后对象不存在，要另用 `random_country` 加同样的条件。查：`grep -n "c:[A-Z0-9]* ?= \(this\|root\)"`，逐处看有没有 `was_formed_from`。
4. **某个结局分支漏写办结变量。** 日志的显示与开启条件再次成立，反复重开。同一本日志的每个结局、每条收尾路径都写同一个办结变量。查：列出这本日志全部结局和收尾效果，逐个找这个变量。
5. **从州作用域用 `random_province`、`every_province`。** 报 `Wrong scope for effect: state, expected province`，后面读这个省份的条件恒假。要记住一块地，记地域（`state_region`），之后用 `any_scope_state` 取回当时的地区；确实要省份时照原版写死编号（`p:xRRGGBB`，例：GAME `00_sepoy_mutiny_scripted_effects.txt`）。查：`static_lints.py` 的 `province`。
6. **决议、按钮用「信众或文化占人口几成」作条件。** 已灭亡的国家没有人口，这类条件判成立，电脑照点：设国教报 `Country … doesn't exist`，其余效果照常执行（利益集团被改名，复国后没有领袖）。给 `is_shown` 或 `visible` 加 `total_population > 0`。查：`grep -rn "religion_percent_country\|culture_percent_country" common/decisions common/scripted_buttons`。
7. **`remove_modifier` 前没有判 `has_modifier`。** 没有这个修正时报 `Timed modifier … not found`，显示结局效果时每次都报。写 `if = { limit = { has_modifier = X } remove_modifier = X }`。查：`static_lints.py` 的 `rmmod`；先移除再加同名修正来重置期限的写法同样要判。
8. **改了进度变量没有封顶就 `set_bar_progress`。** 超过上限报 `Trying to set a progress bar value higher than its max value`。每次 `change_variable` 后跟 `clamp_variable`，或在统一刷新进度条的效果里封顶。查：`static_lints.py` 的 `barclamp`，每个变量一行，列出没有紧跟封顶的改动和现有的封顶处；它不跟调用顺序，另有效果先封顶再设进度条的不算错。
9. **比较一个可能失效的链接用了 `=`。** 流亡角色的母国、已灭亡国家的首都等会失效，报 `Event target link … returned an invalid object`。比较写 `link ?= 对象`，进入作用域写 `link ?= { … }`（原版例：`home_country ?= {`）。
10. **按钮的可点条件与效果里的把关条件不一致。** 可见、可点，点了没有效果。效果里再判一次的条件必须与 `possible` 用同一个触发器。
11. **一个事件有几种情形，引文或提示只写了一种。** 另一种情形下文字与事实相反。正文、引文按情形分键（`first_valid`），逐种情形对一遍脚本；效果在弹出前已发生的，选项下逐条写出实际效果，一条一件事，不写「协议生效」这类空话。

## 2. 读日志

- 位置：用户文档目录 `logs/`。`error.log`、`debug.log`、`game.log` 会轮转为 `.1` 到 `.5`；先按修改时间确认哪一份对应哪次运行，再复制整组到工作台 `reports/<日期>/logs/` 后分析，不在原处清空。
- 刷屏时，同一次运行内几秒钟就会把 error.log 轮转五次，早期内容丢失。作者报告后立即复制整组，并记下 `system.log` 的启动时间，区分本次与上次运行。game.log 覆盖整次运行，但不记条件说明类的错误。
- `tools/logs-saves/log_report.py <日志目录> --out <报告.json>` 按内容归组，并保留原文位置。
- 实际时间换算游戏日期：`dedicated_server.log` 的 `[时:分:秒] … Processing Tick: 年.月.日` 行，暂停与恢复也有记录。用它判断报错发生在哪个游戏日期，和某个事件的先后关系。
- 打开存档或读档界面时，游戏会读存档文件夹里其他 MOD 和旧版本的存档，产生 `Failed to read key reference`、`Failed to find type '1' in '1.13'`、`MISSING_DLC_ENTRY`、旧国旗纹章等报错，与本 MOD 无关。
- game.log 的 `<国名> already has a journal entry of type <键>`：见 [journal-display.md](journal-display.md) §4。
- 问“某件事发生过没有”时，存档比日志可靠。明文存档（或 Rakaly 解码）里各国已结束日志的记录有类型、日期和结局说明键。存档不保留已灭亡国家，结束的战争记录里也没有交战方。
- 先修本 MOD 脚本引起的错误和每帧刷屏的根因。总错误数包含原版和其他 MOD 的错误，不等于本 MOD 的错误数。

## 3. 交付时怎么写

- `STATIC_PASS`：只有游戏外检查。`ENGINE_VERIFIED`：在指定版本的游戏中看到了该行为，写明场景。
- 正式包只含玩法与必要资源。QA 浮层、测试事件、测试存档和验证脚本留在工作台。发布即从启动器上传 MOD 文件夹；上传前仅按本会话许可部署，部署白名单保证 MOD 文件夹里只有运行文件。

## 4. 备份与版本

- 作者规则：本地只保留约三份完整源码，即原始版、本轮修改前、当前版；历史由 Git 保存。
- 实质修改前用 `tools/upkeep/backup.py --status pre-change` 备份到工作台 `backups/`；交付后清理多余的中间副本，清理前确认作者的改稿已进 Git。
- 备份清理规则（作者 2026-12-08）：
  - 技能大改前的 `pre-change-*` 备份在核对通过并提交进技能仓库 Git 后，**只保留最新一份**，旧备份删掉（历史在 Git 中）。
  - 内容线或专项任务修改结束并已提交进源目录 Git 后，其 `backups/` 与 `reports/` 下的 `before/`、`after/`、`git archive` 整树快照不再保留，报告只留对照的 Git 提交号与检查输出。
  - 删除前确认备份里不含未入 Git 的作者改稿或工作台独有文件。
- Git 仓库就在源目录里。MOD 文件夹是部署产物，不再与 Git 逐文件合并；仅按源目录 AGENTS.md 的会话许可运行部署脚本（[tools/deploy](../tools/deploy/README.md)）。
- 远端：`EricYuyangLiu2286/Neo-Era-Southern-and-Northern-Dynasties`。提交到 `main` 后直接推送到远端 `origin/main`（作者 2026-12-09）。

只备份将要改动的部分（例如技能目录、`AGENTS.md`、`docs/agents/`）时，用 `tools/upkeep/backup.py --paths <文件或目录>…`；路径须在源目录或技能目录内，备份目录同样带 SHA-256 清单。
