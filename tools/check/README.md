# 静态检查

> 何时读：改完脚本或本地化后、交付前自查。不必读：只查接口名（见 tools/lookup）。

| 脚本 | 用途 | 什么时候用 | 运行 |
|---|---|---|---|
| `script_xcheck.py` | 按 1.15 script_docs 交叉检查一组文件：未知 trigger/effect、条件与效果混用、作用域不符、变量只写不读、引用未定义 | 一个新系统写完时 | `python tools/check/script_xcheck.py "common/**/nesnd_sha_*.txt" "events/nesnd_sha_*.txt"`（路径相对源目录） |
| `static_lints.py`（内部模块 `_international_org_nested_loc.py`：嵌套取到的键读 SCOPE 的扫描） | `replace`：查本地化 yml 的位置（规则见源目录 `AGENTS.md` 的项目约束），不合规则即报出并以退出码 1 结束；`--root` 换扫描的 MOD 根（默认源目录）。扫缺 UTF-8 BOM、可见结局缺 `color`、会生成说明的条件里随遍历对象变化的 `any_*` 比较；`locsv`：本地化读取了 MOD 和原版都没有定义的脚本值；`pulseguards`：国家月脉冲子入口无 trigger、周期路径含恒假 else（按脚本节点追踪）；`deadhook`：挂在引擎从不触发的 on_action 上（如 `on_weekly_pulse_country`）的钩子；`tipctx`：经 `#tooltip:[X.GetTooltipTag],key` 打开的内层读了标签没传进来的对象（ROOT、SCOPE 等），也检查中英合写形式 `#tooltippable;tooltip:`。另查经 Localize、SelectLocalization、GetCustom 取到的键或其 `$键$` 内联文字读 SCOPE，或在国家悬停里写 `Country.MakeScope.ScriptValue`（2026-11-17 实机报错，见 lookup/journal-ui.md）。`anyeq` 是文本扫描，结果是风险清单 | 交付前；改了本地化里的动态读数时必跑 `locsv,tipctx` | `python tools/check/static_lints.py [--checks bom,color,anyeq,locsv,tipctx,deadhook] [--out <报告.json>]` |
| `toolkit_check.py` | 用 Paradox Modding Toolkit 的语言服务器检查指定文件，带“多一个右括号”的反例对照 | 改完脚本或本地化后 | `python tools/check/toolkit_check.py --out <报告目录> <MOD 相对路径>…` |
| `tiger_delta.py` | 对改动前备份和当前源目录各跑一次 vic3-tiger，只列改动文件新增的报错 | 交付前 | `python tools/check/tiger_delta.py --before <备份>/mod --out <报告目录>` |

外部检查器：

| 工具 | 位置 | 用途 |
|---|---|---|
| Paradox Modding Toolkit | VS Code 扩展 `jdeffner.px-toolkit`（语言服务器 `dist/server.js`） | 解析、作用域、本地化诊断；`toolkit_check.py` 自动找最新版本。`common/on_actions/` 下的文件会报 `wrong-on-action-folder`，这是 CK3 规则（要求单数 `on_action/`），维多利亚 3 原版就用复数目录，忽略即可 |
| vic3-tiger 1.19.0 | `WORK/tools/tiger-1.19.0/vic3-tiger.exe` | 静态检查；规则可能落后于新版本 |
| 按钮守卫回归 | `WORK/tools/check_button_guards_20261101.py` | 引用安全的回归断言，见 [script-safety.md](../../references/script-safety.md) |
| 本地化链接检查 | `WORK/tools/loc_link_check.py` | 本地化里的概念链接与函数是否存在；交付本地化前跑 |

坑：
- `static_lints.py` 的 `args`（调用脚本效果、触发器时参数与定义里的 `$参数$` 不一致）、`province`（`random_province` 一类迭代器）、`rmmod`（`remove_modifier` 周围没有 `has_modifier` 把关）、`barclamp`（进度条读的变量改动后没有封顶）四项，2026-12-27 加，来由见 [verification.md](../../references/verification.md) §1.1。`rmmod`、`barclamp` 的命中是要人看的风险，不是定论：原版覆盖副本里照抄原版的行、用同名变量把关的移除、只会缩小的改动都会被列出。作者 2026-12-27：「检查结果仅代表受测条目代码无误，实际检查时要根据设计意图进行判断，并非A必然等于B，也不能机械规制所有设计必须按照受测条目设计。」
- `script_xcheck.py` 对 `ai_chance` 里的 `base`、`trigger` 报“未知键”，是工具的已知误报。
