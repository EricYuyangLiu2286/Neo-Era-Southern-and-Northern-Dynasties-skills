# 静态检查

> 何时读：改完脚本或本地化后、交付前自查。不必读：只查接口名（见 tools/lookup）。

| 脚本 | 用途 | 什么时候用 | 运行 |
|---|---|---|---|
| `international_org_check.py`（内部模块 `_international_org_structure.py`、`_international_org_boundaries.py`、`_international_org_inventory.py`、`_international_org_state.py`、`_international_org_preview.py`、`_international_org_tooltip.py`、`_international_org_nested_loc.py`、`_international_org_venue_timers.py`、`_international_org_setroot.py`、`_international_org_loc_context.py`、`_international_org_text_props.py`、`_international_org_observer.py`） | 输出定义、层间调用、议题接口、分发矩阵及二十四项结构门槛；第 14 关把组织的持久写入与 `references/international-org-state.md` 逐键比对；第 15 关找界面预览入口里同链先写后读；第 16 关找条件提示读不到的 hidden_trigger 内保存；第 17 关核对文书别名文件、事件生成区、选键效果文件与事件文字登记和槽位目录一致；第 18 关找经 Localize、SelectLocalization 键名参数、Localize(Concatenate(…))、GetCustom 取到、展开后读 SCOPE 的键；第 19 关找写在会场日志上的带期限变量；第 20 关找展开 data_binding 宏后不以 .MakeScope 结尾的 SetRoot 实参；第 21 关找本地化里的裸上下文（ROOT、SCOPE、JournalEntry、Country 等）在挂处没有本体先例的（挂处含自定义本地化行，按定义的 type 分格；自定义本地化行的裸上下文若是某处 X.…GetCustom('定义名') 调用的头 X，沿用调用处，不报），输出挂处表（每格一处本体出处）和按调用处放行的行；本体与 MOD 本地化按「行首任意空白、键名含 - 、行尾可带不含引号的注释」读，本体有不缩进的文件（如 ip4_misc_01、ip5_06、ip5_07）；第 22 关找既不是单个键也不是单个 [ ] 的 text（应改 raw_text），以及顺着类型和 using 模板算出 fontsize_min 不小于 fontsize 的文字框；第 23 关找把 GetPlayer 交给 scripted_gui 或 SetRoot、而值本身、所在元素的 visible 和上层容器的 visible 都没有观察者判（GetMetaPlayer.IsObserver 或 GetPlayer.IsValid）的界面属性，类型定义里的看每个使用处；第 24 关找 `localization/<语言>/replace/` 之外的 yml（作者 2026-11-22：MOD 本地化只放 replace），单列一关而不并进第 17 关，因为第 17 关只比对生成的别名文件，这一关管全部 yml | 新增议题或组织状态、改会议文字的取法、调整组织分层或核查快照时 | `python -B tools/check/international_org_check.py "<目录>"`；只读，Markdown 写标准输出。退出码 0 通过、1 有问题、2 输入无效。加 `--state-skeleton` 只按层打印抽出的键（键表六栏，后三栏留空）；`--state-table <文件>` 换一张键表比对；`--preview` 只跑第 15 关，`--tooltip` 只跑第 16 关，都连同提示打印。第 21、22 关读本体 gui、事件、日志与本地化（`--game`，默认 `tools/lib/catalog.py` 的 GAME）和 `logs/data_types`（`--data-types`，默认用户文档目录）。第 20–23 关只查组织命名的文件；`--paths <清单>`（一行一个相对路径）另加清单里的文件。每批跑结构检查时带 --paths，清单取本批改动的全部文件：`git diff --name-only <开工提交> HEAD > <清单>`。 |
| `international_org_doc_aliases.py` | 从会议事件文字登记（`common/customizable_localization/nesnd_org_registry.txt` 的九个选择器）和槽位目录（`common/scripted_effects/nesnd_org_text_payload.txt` 的 nesnd_org_text_catalogue）生成三处：文书别名文件 `localization/<语言>/replace/nesnd_<组织>_doc_l_<语言>.yml`、事件文件里「生成区开始／结束」之间按槽位号选键的行、选键效果文件 `common/scripted_effects/nesnd_<组织>_doc_select.txt`；结构检查第 17 关按同一规则核对 | 登记加议题或改了某行指向后；槽位目录加号后；新组织接入时 | `python -B tools/check/international_org_doc_aliases.py "<目录>" --org congress` 重写三处；加 `--check` 只核对不写，不一致退出 1 并列出差别。新组织的选择器写进同一登记文件（工具只取 `scope:<组织>_kind` 的行），`--registry` 只在登记放在别处时用；`--events`、`--select-effects` 指定事件和生成的效果文件。生成区标记由人写在事件的 first_valid 里，标记行可带「条件：<触发器文字>」，原样放进每行 trigger。写法见 references/international-org.md §16。 |
| `script_xcheck.py` | 按 1.15 script_docs 交叉检查一组文件：未知 trigger/effect、条件与效果混用、作用域不符、变量只写不读、引用未定义 | 一个新系统写完时 | `python tools/check/script_xcheck.py "common/**/nesnd_sha_*.txt" "events/nesnd_sha_*.txt"`（路径相对源目录） |
| `static_lints.py` | `replace`：`localization/<语言>/replace/` 之外有 yml 即报出并以退出码 1 结束（作者 2026-11-22）；`--root` 换扫描的 MOD 根（默认源目录）。扫缺 UTF-8 BOM、可见结局缺 `color`、会生成说明的条件里随遍历对象变化的 `any_*` 比较；`locsv`：本地化读取了 MOD 和原版都没有定义的脚本值；`pulseguards`：国家月脉冲子入口无 trigger、周期路径含恒假 else（按脚本节点追踪）；`deadhook`：挂在引擎从不触发的 on_action 上（如 `on_weekly_pulse_country`）的钩子；`tipctx`：经 `#tooltip:[X.GetTooltipTag],key` 打开的内层读了标签没传进来的对象（ROOT、SCOPE 等），也检查中英合写形式 `#tooltippable;tooltip:`。另查经 Localize、SelectLocalization、GetCustom 取到的键或其 `$键$` 内联文字读 SCOPE，或在国家悬停里写 `Country.MakeScope.ScriptValue`（2026-11-17 实机报错，见 lookup/journal-ui.md）。`anyeq` 是文本扫描，结果是风险清单 | 交付前；改了本地化里的动态读数时必跑 `locsv,tipctx` | `python tools/check/static_lints.py [--checks bom,color,anyeq,locsv,tipctx,deadhook] [--out <报告.json>]` |
| `toolkit_check.py` | 用 Paradox Modding Toolkit 的语言服务器检查指定文件，带“多一个右括号”的反例对照 | 改完脚本或本地化后 | `python tools/check/toolkit_check.py --out <报告目录> <MOD 相对路径>…` |
| `tiger_delta.py` | 对改动前备份和当前源目录各跑一次 vic3-tiger，只列改动文件新增的报错 | 交付前 | `python tools/check/tiger_delta.py --before <备份>/mod --out <报告目录>` |

### 第 1 关的具体议题旗标

从效果登记表的 `register` 行取得议题名。对 `common/scripted_triggers`、`common/script_values`、`common/scripted_effects` 下所有 `nesnd_org_*.txt` 和 `nesnd_congress*.txt` 逐处检查 `flag:<已登记议题>`，包括会议组织、外交、窗口与调参文件。三个目录各自的 `nesnd_org_registry.txt` 承担议题分发，由登记集合与叶契约检查核对。注释中的旗标不计。

历史具名转介仅限 `common/scripted_effects/nesnd_congress.txt` 内以下三处。豁免只认 `nesnd_org_file_referral`、`nesnd_org_register_pending`、`nesnd_org_agenda_candidates` 调用的直接 `KIND = flag:…` 实参，函数里的其他比较照常报出。

| 所属效果 | 允许的 KIND | 用途 |
|---|---|---|
| `nesnd_congress_request_peace` | `poland_land`、`poland_guarantee` | 波兰战后割地与保证转介 |
| `nesnd_congress_fill_docket` | `breach`、`admission` | 违约与入会的法定转介 |
| `nesnd_congress_default_motion` | `aid_economic`、`levy_raise` | 主席在议程空缺时提出经济援助或提高会费 |

外部检查器：

| 工具 | 位置 | 用途 |
|---|---|---|
| Paradox Modding Toolkit | VS Code 扩展 `jdeffner.px-toolkit`（语言服务器 `dist/server.js`） | 解析、作用域、本地化诊断；`toolkit_check.py` 自动找最新版本。`common/on_actions/` 下的文件会报 `wrong-on-action-folder`，这是 CK3 规则（要求单数 `on_action/`），维多利亚 3 原版就用复数目录，忽略即可 |
| vic3-tiger 1.19.0 | `WORK/tools/tiger-1.19.0/vic3-tiger.exe` | 静态检查；规则可能落后于新版本 |
| 按钮守卫回归 | `WORK/tools/check_button_guards_20261101.py` | 引用安全的回归断言，见 [script-safety.md](../../references/script-safety.md) |
| 本地化链接检查 | `WORK/tools/loc_link_check.py` | 本地化里的概念链接与函数是否存在；交付本地化前跑 |

坑：
- `script_xcheck.py` 对 `ai_chance` 里的 `base`、`trigger` 报“未知键”，是工具的已知误报。
- 静态检查通过不等于游戏内验证，交付写法见 [verification.md](../../references/verification.md) §3。
