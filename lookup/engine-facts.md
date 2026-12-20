# 已核实的接口事实

> 何时读：用到下列接口、修相关报错，或版本迁移逐条复核时。不必读：一般设计与写作。

每条标出版本状态：〔1.15.0 已核〕表示 2026-11-11 在本机 1.15.0 GAME 或 script_docs 导出中找到同样写法；〔1.13.11，1.15.0 未复核〕表示仍是旧版本证据，用前先查当前 GAME。行号会随版本变化，以对象名为准。

## 外交、战争与条约

〔1.15.0 已核：`GAME/common/diplomatic_catalysts/01_event_catalysts.txt:24、30` 仍用 `"relations(scope:target_country)"`〕

关系数值的保存scope参数用`"relations(scope:target_country)" >= relations_threshold:cordial`，精确实例在GAME `events/diplomatic_events.txt:49`、`common/diplomatic_catalysts/01_event_catalysts.txt:24`。简单`relations:root`不能机械拼成`relations:scope:xxx`；后者在2026-10-31 run143454真实引擎报Unknown trigger type三次，而Tiger未报。须用当前实际参数语法并再冷启动。

〔1.15.0 已核：`00_carlist_war.txt:9` 仍用 `annex_as_civil_war = yes`；1.15 的 `effects.log` 另列 `## annex_as_civil_war`（581 行），`create_diplomatic_play` 说明仍写旧名（959 行）〕

2026-10-31 CNE改革复核：本机导出的 `effects.log` 在 `create_diplomatic_play` 说明中写 `handle_annexation_as_civil_war`，实际 `GAME/common/history/diplomatic_plays/00_carlist_war.txt:9`、`common/on_actions/00_code_on_actions.txt:5220` 使用 `annex_as_civil_war = yes`；Tiger也将前者指出为文档错名。新脚本以实际源码后者为候选，并单独真实触发博弈验证，不能把文档列出视为引擎已经接受。

〔部分核：1.15.0 `on_enemy_capitulated_notification` 在 `00_code_on_actions.txt:2297`，原文行号已变；其余 1.13.11，未复核〕

- `on_wargoal_enforced`的root是执行要求的国家，`scope:target`是被执行者；它不覆盖没有针对性要求的支援国败退。补查原生`on_enemy_capitulated_notification`：00_code_on_actions.txt:4217→messages/00_messages.txt:70→interfaces_l_english.yml:9318–9319显示root国家、scope:target敌国。只记录目标明确的败退，不能用recently_lost_war推断输给谁。该链证实对象语义；AI/零要求分发顺序仍需实测，勿把源码推断写成引擎通过。

〔1.13.11，1.15.0 未复核〕

政变成功检测读实际效果：1.13.11中je_ip4_coup.on_complete先弹事件，ip4_coup_victory_effect的government分支才给国家modifier_government_recently_couped；modifier_successful_coup加在IG。不要把JE进度达标、show_as_tooltip或政变开始当作已成功。新改革登记既有政变修正基线，避免旧档误触；成功/失败共用实际结果谓词，防同帧双结算。

条约预检与创建的商品字段（`good` / `goods`）见[原生条约、供给和援助](native-treaty-aid.md)，1.15.0 已核。

### 战争目标被作废：先查 settings，再查 valid〔1.15.1，2026-11-18 存档证据；去掉设置后的效果待实机确认。`war_goal_types.md` 的引文 1.15.3 已核（文件未改）〕

- 现象：议和界面“索取的战争目标”里少了一方的目标。解码存档（tools/logs-saves 的 Rakaly）后，在 `war_goal_manager` 里找到该 `type`，会看到 `status=discarded`。目标一旦作废就不会恢复，复测必须重新开战。
- 作废有两层检查。一层是脚本 `valid`；另一层是引擎按 `settings` 做的代码检查（GAME `common/war_goal_types/war_goal_types.md`：valid 是 “in addition to some basic validation code-side”）。代码检查不过，`valid` 写得再宽也照样作废。所以先核对 settings 里每一项都与原版同类目标一致，再去查 valid。
- `country_creation` 表示“这个目标会建立一个现在还不存在的国家”。原版里目标类型是国家、又带这一项的只有 `liberate_country`，它的目标是尚未建立的国家。不能把它当作“兑现时会分出新国”的说明标签，加在指向现存国家的目标上。`conflicts_with_*` 和 `validate_conflicts_*` 同理，只照抄原版同一 kind 用的那几项。
- 反例：`wg_nesnd_japan_reorganization` 是 `kind = custom`，目标是存活的日本，却带了 `country_creation` 和三项冲突设置。存档里它的 `target.other=18`，即日本本身被当成了“要建立的国家”。1839.4 和 1844 两局都是开战即作废；前两次修复只改了 valid（2026-11-17 改靖难入口，2026-11-18 把 valid 放宽到只剩“吴对存活的日本”），新开战后目标仍被作废。
- 正例：靠 `on_enforced` 用 `create_country` 建国的自定义目标，`settings = { require_target_be_part_of_war }` 就够了，与 `nesnd_kr_restoration` 相同。

新建外交行动要在源目录 `gfx/interface/icons/lens_toolbar_icons/` 放一张与行动键同名的 `<键>.dds`：外交透镜的按钮按键名找图，行动里的 `texture` 只用于悬停提示，缺图时按钮显示粉脸。写了 `show_in_lens = no` 的不用。证据：作者截图与 error.log `Could not find texture … lens_toolbar_icons/da_nesnd_south_concede_autonomy.dds`，1.15.3，2026-12-13。

## 按钮、事件与 AI 权重

〔1.15.0 已核：`07_meiji_buttons.txt:87、211、295` 仍为 script value 形状；`00_colonial_administration_buttons.txt:40` 现为 `value = 100`（旧文写 0）〕

`common/scripted_buttons/scripted_buttons.md` 仍示范 `ai_chance = { base = ... }`，但当前 `07_meiji_buttons.txt:87`、`:211`、`:295` 使用 script-value 形状 `ai_chance = { value = 10 if = { limit = { ... } add = 5 } }`，新按钮依据后者。事件 option 的 `ai_chance` 仍是 `base`/`modifier` 形状，两者不能互相移植。事件 modifier 的 trigger 里出现动态 add，不证明外层 AI 权重接受动态值。2026-10-31 Tiger 检出按钮的 base 写法为 unknown token。来源：GAME/common/scripted_buttons/00_scripted_buttons.txt、当前 events 语料，任务34 A2/B2。改写时要保持概率，就读取改前改后两份 AST，枚举相关条件组合核对等价，不默改权重。真实按钮执行另行验收。

〔1.13.11，1.15.0 未复核（事件 option 的 `modifier` 计数需重做）〕

本机1.13.11原版events根目录实际149个ai_chance.modifier全部使用add，其中146个显式trigger块（如events/1848.txt:45起）。本项目新事件用 `ai_chance = { base = 50 modifier = { add = 50 trigger = { 条件 } } }`；把权重按实际国家条件逐支计算，不把按钮script_value的`if/limit/value`语法与事件modifier混为一类。不要依据别的P社游戏假定factor行为；当前未单独证明factor不支持，选择已证实原版用法并实测。亲善/敌对条件互斥时，50的×2/×0意图可分别写+50/−50。

〔1.13.11（2026-11-03 观察者日志），1.15.0 未复核〕

角色当前IG由 `owner.ig:...` 取得；`ig:`只支持country/political_movement，不能直接从character调用。人物转国后应指向转国后的owner。比较法律对象时两端均用law；只有明确比较law_type才取`.type`。JE在immediate保存的事件链scope不自动成为全局AI法案评估scope；固定法案目标可直接比较当前law的type。
事件先声明 `type = country_event` 等类型，再声明 `cancellation_trigger`；当前引擎按读取顺序解析取消条件，反序会报 invalid event type（20261103观察者日志）。同一事件的cancellation_trigger只定义一次，按完整OR语义合并所有取消理由；缺对象先分支判定，再检查人物存活。避免将原本可重复的option/modifier与本应单一的条件字段混为一类。全局on_action调用country效果时不要把全局root当当前country，需在country入口明确保存行动者。
以上修正以1.13.11 event_targets/effects及原版调用链查证，26处人物IG、Donghak三scope、法国取消条件的定位见 WORK/reports/integrity-recheck-20261102/tiger-source-review.json。

## 覆盖原版的加载实测〔1.15.3，2026-12-19 部署后 error.log〕

- **异名文件不能重定义原版事件 ID。** 在 `events/` 根下的自有文件（文件名排在原版全部 events 文件之前）里重写与原版同 ID 的事件，每个 ID 报一条：`[jomini_eventmanager.cpp:440]: Duplicated event ID 'crime_events.11' found. New Location: 'events/00_nesnd_vanilla_events.txt:7241', Previous Location: 'events/crime_events.txt:280'`。原版文件（含子文件夹里的）先登记，MOD 异名文件不论排在哪里都是 New Location；两份哪份生效未核实。wiki「Mod compatibility」说事件「先加载的生效」，与此不符。改或删原版事件用同路径同名文件整文件覆盖。
- **`REPLACE:` 挡不住原版定义读入时的报错。** 删掉日志同名副本、改由 `REPLACE:` 覆盖条目后，原版文件被读入，条目里 `on_monthly_pulse`/`on_yearly_pulse` 的 `random_events` 指向 MOD 已删的事件，读入时就报：`[jomini_onaction.cpp:181]: OnAction on_monthly_pulse is trying to add unknown random event with ID [ep2_meiji_pulse.1] at: common/journal_entries/00_meiji_restoration.txt:115`，以及 `'ep2_meiji_pulse.1' does not have a valid namespace`。这类原版文件要保留同名副本。
- **`REPLACE:` 在下列 15 个文件夹实测可用**（整条替换，无相关报错）：achievements、buildings、character_interactions、country_creation、country_formation、decisions、diplomatic_actions、dynamic_country_names、flag_definitions、journal_entries、objectives、power_bloc_names、scripted_buttons、scripted_effects、scripted_triggers（均在 `common/` 下）。按钮、脚本效果里引用 MOD 已删事件的原版条目，被 `REPLACE:` 盖住后不报错（与上一条的 on_*_pulse 登记不同）。

## 加载期要求与说明的数据上下文

〔1.15.1 已核：2026-11-12 本机 error.log 与 GAME 源码；本节引用的 GAME 行（`ai_regional_objectives_l_english.yml:5`、`agitators_4_l_simp_chinese.yml:238`、`00_tutorial.txt:871`、`ip2_misc_01_l_english.yml:497`）1.15.3 已核（文件未改），报错行为未在 1.15.2、1.15.3 复测〕

- 数据函数的单引号参数中引用本地化键须写 `$键|q$`。写成 `$键$` 会在游戏加载时报 `missing required quote-escaping`。〔报错 1.15.1 已核；本体写法 1.15.3 已核〕本体 `localization/english/ai_regional_objectives_l_english.yml:5` 用 `Concept('concept_claim', '$concept_claims|q$')`；字面文字可直接写在单引号内，见 `localization/simp_chinese/agitators_4_l_simp_chinese.yml:238` 的 `Concept('concept_pop', '人群')`。工作台 `tools/loc_link_check.py` 目前不检查该转义。
- `variable_list_size`：script_docs 写 `{ name = X target >= Y }`，引擎读不进 `target`（`Failed to read 'target' for 'variable_list_size'`），条件结果不可靠。另一个已启用 MOD 写 `value <= 15`，本 MOD 已改为 `value = …`，是否生效以下次 error.log 为准。
- `.type` 能从建筑、法律等多种对象取类型（`docs/event_targets.log` 的 `### type`）。写成 `currently_enacting_law.type = { is_same_law_group_as = … }` 时，引擎按 building_type 解析，报 `Inconsistent trigger scopes (building_type vs. law_type)`。把 `.type` 放到被比较的一边：`law_type:law_tenant_farmers = { is_same_law_group_as = root.currently_enacting_law.type }`（GAME `00_tutorial.txt:871`）。
- 事件正文没有 Date 上下文，`[Date.GetString]` 报 `No context supplied … 'Date'`。原版只在代码提供日期的冷却提示里用它，事件正文用 `[TimeKeeper.GetCurrentDate.GetString]`（GAME `ip2_misc_01_l_english.yml:497` 等）。
- 新增文化必须同时定义 6 个静态修正，否则加载报 `Missing expected culture static modifier`：`<文化>_standard_of_living_modifier_positive/negative`（`state_<文化>_standard_of_living_add = 1`）、`<文化>_cultural_acceptance_modifier_*`（`country_<文化>_cultural_acceptance_add`）、`<文化>_fervor_target_modifier_*`（`country_fervor_target_<文化>_add`）。格式照 GAME `07_culture_standard_of_living.txt`、`10_culture_cultural_acceptance_modifiers.txt`，不配本地化。本 MOD 例：`common/static_modifiers/nesnd_regional_communities.txt`。
- 社会阶层和等级制的 `pop_criteria` 里解析不了 `cu:` 链接（`this = cu:manchu` 报 `Invalid right side during comparison 'cu'`，一次读档 1,600 多条）。按人口的文化键判断用 `has_pop_culture = manchu`，原版说明 `common/social_classes/readme.md` 的写法是 `has_pop_religion = catholic`。每个受等级制管辖的人口必须恰好落入一个阶层，判断失败可能崩溃或损坏存档（同一 readme）。
- 一国可以同时处在多个外交博弈中，已有博弈或战争不会阻止 `create_diplomatic_play` 再建一个（作者 2026-11-17 确认）。不要把“博弈建不起来”当作某个流程卡住的原因。
- 脚本与本地化缺 UTF-8 BOM 时，加载报 `should be in utf8-bom encoding`（仍会读取）。原版纹章文件 BOM 混用，引擎不报。
- `INJECT:` 注入 `modifier` 块时，同名数值与原版相加，不替换原版，所以只写差值。〔1.15.3 实机提示，作者 2026-12-12〕依据：原版 `decree_road_maintenance`（`common/decrees/00_decree.txt` 第 10–16 行）是 1／20／0.10，注入 1／30／0.10 后，游戏内法令提示显示 +2／+50／+20%。要把上限改成 30，就注入 `state_infrastructure_from_population_max_add = 10`（NESND `common/decrees/nesnd_decree_road_maintenance.txt`）。只对 `modifier` 块成立，别的块没有验证。
- 可见结局缺 `color`、日志类型写了 `possible`（任何条件）就挡住 `add_journal_entry`：见 [journal-display.md §4](../references/journal-display.md)。

### 名单长度、效果期限和窗口容器〔实机行为 1.15.2；引用的本体行 1.15.3 已核〕

- `variable_list_size`、`global_variable_list_size` 和 `local_variable_list_size` 的比较项写 `value`，保留所需比较符。例为 `variable_list_size = { name = nesnd_restoration_enemy_land value = var:nesnd_restoration_land_count }`。同版实机对全局、局部名单分别报 `Failed to read 'target' for 'global_variable_list_size'` 和 `Failed to read 'target' for 'local_variable_list_size'`。triggers.log 的 `target` 与引擎不符。可核正式源提交 3cb9862 的 common/scripted_triggers/nesnd_american_restoration.txt 第 184 行、common/scripted_effects/nesnd_europe_america.txt 第 142 行。
- `set_variable`、`trigger_event` 等效果的期限写数字或已定义的脚本数值名。本体 common/journal_entries/06_lusosphere.txt 第 226 行为 `set_variable = { name = completed_uk_var days = short_modifier_time }`。期限直接写块式算式时报 `error reading time duration (list end expected)`，写变量引用时报 `Named value not found: global_var:nesnd_congress_interval: global_var:nesnd_congress_interval`。固定算式可提为命名脚本数值；有限的可选年数可在分支中分别写数字。
- GUI 的 `container` 或 `flowcontainer` 不能直接以 `hbox` 或 `vbox` 为子控件。实机原文为 `A (flow)container (gui/nesnd_congress_window.gui:151) can't have an hbox/vbox (gui/nesnd_congress_window.gui:168) as a direct child.` 动态名单可参照本体 gui/add_wargoal_panel.gui 第 32–35 行的 `dynamicgridbox`，以及已实机显示的选国名单（副本提交 41cf249，gui/nesnd_congress_window.gui 第 473–480 行）。逐项布局放在 `item` 内。

## 人物、IG 与文化

〔1.15.0 已核：`ig_clout`、`ig_approval` 在 triggers.log:8546–8553；`building_barrack` 在 `05_military.txt:3`〕

IG判定用当前script_docs的 `ig_clout` / `ig_approval`；不能将scope列表中的简名误当trigger。文化数据使用 `heritage` / `language` / `traditions`，特质查询用 `has_discrimination_trait`。营房标准键是 `building_barrack`，历史复数别名需确认解析后再统计。

〔部分核：1.15.0 triggers.log 仍分列 `has_role`、`has_role_of_type`（8204–8211）；其余 1.13.11〕

角色类型与角色数据库ID也不能互换：本机原生`add_character_role = general`使用类型，而`has_role = character_role_general`查询具体角色；`has_role_of_type`另有其职责。查实际执行脚本与数据库，不以README中的简称示例推断查询接受别名。来源：GAME/common/scripted_effects/00_victoria_ep2_scripted_effects.txt及common/character_roles/00_auto_assigned_roles.txt；本轮错误筛选使真实将领未被分配到新军队，见WORK/reports/canon-route-execution-20261104的A2验证。建筑、人物、法律等引用须按所用字段解析到有效定义，不仅检查文本外形。
跨 `create_country.on_created` 回调不假定外层root或saved scope自动可用：对固定国家先exists再进入c:TAG；遍历内确需回到调用country时按实际scope栈用prev，不能把全局history或after-lobby的none root当country。原版链条、错误名纠正与最终检查见 WORK/reports/qin-persia-20261102/native-political-contracts.md、source-name-corrections.json。

〔1.15.0 已核：`ideology_jingoist_leader` 在 `common/ideologies/01_character_ideologies.txt`〕

- `create_character.ideology` 查询角色意识形态数据库的 `character_ideology = yes`，不能使用同名近似的IG意识形态；例如角色使用 `ideology_jingoist_leader`。

〔MOD 事实，2026-11-05〕

“马 马”已由原生角色字段证明是随机名池组合，不是作者模板。随机名字修订改`common/cultures/CE_cultures.txt`对应名池和独立`nesnd_given_*`键，不全局重译Ma；混合文化保留其其他片段，固定历史人物和旧存档已保存的名字不自动变化。单字名或名姓同字并非语言上必错，是否回避是本项目命名设计。完整溯源与候选见WORK/plans/two-empires/32-names-and-test-harness.md。

### 独特 DNA 人物〔1.13.11，1.15.0 未复核〕

链条：`common/dna_data/ce_*.txt` 中唯一 DNA key → `common/character_templates/ce_*.txt` 中 `dna = ce_person_dna` → `common/history/characters/...` 的 `create_character = { template = ce_person }`，或已证实的事件生成调用。

先读 GAME `character_templates/00_default_template.txt`、`country_afg.txt`，配对 `dna_data/dna_data.md` 和实际 DNA 定义。独特外貌应从当前肖像编辑器导出的 `dna` 字符串或 `portrait_info.genes` 保存，逐项核查当前 `common/genes`，不能编造 DNA 字符串。脸部 DNA 与服装规则分离；创建后在游戏人物页检查姓名、年龄、角色、外貌、服装和读档后保持一致。

## 日志与国家对象〔1.13.11，1.15.0 未复核〕

- 固定TAG建国的state是owner-state；set_capital使用裸数据库键STATE_*，不是s:前缀。combat_unit.count需要整数常量，动态人口分档用独立if/else_if选择常量。不要把继承certain values理解为已证明军队/技术全部继承；原版条件授予技术可单项核对，transfer_to_formation仅用于人物。

- 原版global通过add_contextless_journal_entry显式加入的JE，禁用壳必须保留contextless组；仅改possible=no不能封住显式添加。

- 停用contextless日志仍在最终覆盖中明确 `should_be_involved = { always = no }`；保留关闭条件。优先检查最后生效定义，早期文件有字段不代表最终覆盖仍有。

### 效果 `conclude_journal_entry`〔1.15.2 新增；出处为本机 `binaries/victoria3.exe` 内嵌的效果说明，原版脚本无用例，script_docs 尚未重导出，未实机；1.15.3 本机 exe 仍含该效果名与「has no journal entry」报错文本，引用的本体行未改〕

- 写法：`conclude_journal_entry = { type = <日志键> outcome = <结局的 effect_header 键> hidden = yes }`，在国家作用域执行。引擎按 `effect_header` 找该日志的常规结局并以它结束；`hidden = yes` 跳过 `on_journal_entry_concluded`。
- 它在国家作用域执行，只用于挂在国家上的日志。context = none 的全局日志没有持有国（见「界面预览与全局日志」），用最上层 outcome 的 trigger 结束，照本体 `common/journal_entries/00_player_objectives_great_game.txt` 第 334 行（该日志第 10 行 context = none）。
- 该国没有这个日志时报 `Country '<国>' has no journal entry '<键>' to conclude`。原版只给了效果本地化（`common/effect_localization/00_journal_effects_loc.txt` 的 `CONCLUDE_JOURNAL_ENTRY*`）。
- 结局要写 `effect_header` 才能被它选中；没写 `effect_header` 的结局（包括 `hidden invalid_outcome`）用它选不到，属推断。
- 与**控制台命令** `conclude_journal_entry <日志键> <结局序号>` 不是一回事：控制台按结局序号，只作用于玩家国家，不允许 invalid 与 timeout 结局；1.15.1 起就有。脚本效果按 `effect_header` 键，作用于当前国家作用域。

## 1.15.2 移除或改写的接口〔1.15.2 已核：本机 GAME 与 1.15.1 基线对比；1.15.3 复核仍成立：附属类型无该键，`00_laws.txt` 文件头仍写新字段，`regime_change_target_allowed_trigger` 在 `00_scripted_triggers.txt` 第 2656 行〕

- 附属国类型的 `breaks_if_subject_not_protected` 已删，原版全部类型都去掉了它，`on_diplo_play_subject_released`、`on_diplo_play_subject_released_overlord` 及两条通知同时删除。宗主在博弈中不保护附属国就解除关系的规则不复存在，没有替代键。
- 法律组的 `affected_by_regime_change = yes/no` 改为 `regime_change_min_progressiveness_difference = <数>`：政体更迭只在双方该组法律的进步度差不小于此数时强加持有者的法律；不写或为 0 即不强加（`common/law_groups/00_laws.txt` 文件头注释）。原全局 define `WAR_GOAL_REGIME_CHANGE_MIN_LAW_PROGRESSIVENESS_DIFFERENCE = 50` 删去，原版权力结构各组改写 50，经济制度、贸易政策 25，工会 75。
- 原版新增 `regime_change_target_allowed_trigger`（`common/scripted_triggers/00_scripted_triggers.txt` 末尾），政体更迭目标与强制政体更迭外交行动都调用它；MOD 放该文件的同名副本时必须带上。

## 军事单位

〔部分核：1.15.0 `00_military_formations_europe.txt` 等仍用 `ship_type:`〕

`army_size` 不等于界面上的常备营数，不能用来比兵力。2026-11-17 实测：淮王藩界面显示营队“32 + 63”（常备 + 征召），同月 `army_size` 只有 2，`army_size_including_conscripts` 是 95，等于界面两数之和。`docs/event_targets.log` 把 `army_size` 写成“不含征召兵的营数”，与实测对不上，原因未查明。比各国陆军用 `army_size_including_conscripts`，并先在 `debug.log` 里把它和界面数对一遍。

海军历史编制在 `create_military_formation` 内使用 `ship`（`ship_type:`），陆军使用 `combat_unit`。统计兵力不能只遍历 combat_unit 而把海军漏报为零；预设单位数不等于实际招募完成数、舰艇维护能力或可投送兵力。

## 改革指标的作用域〔1.13.11，1.15.0 未复核〕

改革指标的scope须明确：`standard_of_living`、`workforce`、`is_in_mild_starvation`、`is_in_severe_starvation`在pop；`state_unemployment_rate`、`state_population`在state；机构、金库、全国收入在country。月度script_value可用`every_scope_state`→`every_scope_pop`聚合，但劳动力加权家庭SoL、州人口加权失业率都是有说明的指标，不能冒充全国UI统计。实现例子与未测边界见 `WORK/plans/two-empires/evidence/cne-reform-engine-matrix.md`；当前只静态核验，需由真实缓存/存档和UI对照补上engine状态。

## 政治

〔1.13.11，1.15.0 未复核〕

当前原生字段为`valid_for_country`、`available_for_interest_group`、`join_weight`。自由党与保守党源码注明国家有效性只在开局求值；动态路线放运行期资格/评分，不承诺`update_party_support`能重跑开局资格。刷新前后党派scope与领袖可能变化，延迟事件须重查对象。改变政治路线不等于必须改党派定义。

### 「某运动对人口的吸引力」修正是加算的〔作者 2026-12-20；键名与显示文本 1.15.3 本体已核〕

`state_pop_support_movement_<运动>_mult`（如 `_socialist_mult`、`_fascist_mult`），游戏中文显示「社会主义运动对人口的吸引力」等（`localization/simp_chinese` 里 `state_pop_support_movement_socialist_add: "$movement_socialist$对$concept_pop$的吸引力"`），说明是「提高或降低政治运动对人口的吸引力」。多个来源的数值相加，不是相乘（作者 2026-12-20）。定义在 `common/modifier_type_definitions/08_movement_modifier_types.txt`，percent=yes。原版用例：`law_corporatized_unions` 给社会主义、共产主义、无政府主义各 −0.05（`common/laws/02_labour_associations.txt`）。报告、注释、提示里称呼它用游戏显示的文本。

## 博弈与变量比较〔1.15.1，2026-11-17 实机〕

在战争作用域里写 `diplomatic_play ?= prev.var:<存的博弈>` 会报 "Invalid right side during comparison 'var'"，每次求值都报，触发器按假处理。要判断“它应召的那场博弈还在打、它还在和吴打仗”，改为 `var:<博弈> = { is_war = yes }` 加 `has_war_with = c:USM`（`nesnd_jingnan_may_receive_rebel_journal`）。`change_variable` 作用在尚不存在的变量上会报 "Variable not of the 'value' scope type. Type: empty"，改动丢失，先 `set_variable` 为 0。

## on_action 是否由引擎触发〔1.15.1，2026-11-17；「原版没有 `on_weekly_pulse_country`」1.15.3 已核，`docs/on_actions.log` 仍是 1.15.0 导出〕

`on_weekly_pulse_country` 不是引擎事件：`docs/on_actions.log` 标为 "From Code: No"，原版也没有它，挂在上面的效果从不执行。国家级最短的引擎脉冲是 `on_monthly_pulse_country`；需要每周跑的，挂在日志的 `on_weekly_pulse` 里。南朝战后收尾（`nesnd_south_holdout_weekly`）因此从未运行，2026-11-17 改挂月度脉冲。挂新钩子前在 `docs/on_actions.log` 查它的 From Code；`tools/check/static_lints.py --checks deadhook` 会列出挂在非引擎 on_action 上、又没有别处触发的钩子。

## 名单、显示时钟和作用域〔实机行为 1.15.2；引用的本体行 1.15.3 已核〕

| 接口 | 引擎的表现 | 我们的改法 |
|---|---|---|
| 名单长度 | 空名单可以不存在。直接求长度报 `global_variable_list_size trigger [ Could not find list from read name flag nesnd_congress_urgent_pending ]`（run8-F5-T5/短局/error.1.log 第 313 行，run9-F6/分类.json 的留存记录中为 0）。 | 求长度前先查名单存在。判断空或未满时要允许名单不存在，有项时先要求存在。全局名单这一改法已在 F6 首轮实机证实。 |
| 会场日志上的限时变量不倒数 | 在 context = none 的日志上用 days／weeks／years 设的变量，tick 一直不变。T7 存档（run12-T7稳定性/解档）：会场日志的 nesnd_congress_clock 在 1836.7.4 和 1836.12.31 都是 60（相隔 180 天，clock_serial 未变）；annual_clock 各档都是 365；before_last_week 各档都是 53。同一时刻全局 nesnd_congress_deadline 和成员国的 display_clock 在倒数（1837.1.2：会场钟 30，另两处 29）。F6 的读数（`GetVarTimeRemaining` 3 月 10 日显示 4 月 9 日，3 月 17 日显示 4 月 16 日，两次都读到 30 天；run9-F6/05a-开会.jpg、05b-审议暂停前.jpg）就是这个原因。有持有国的日志上的限时变量会不会倒数：T7 各档没有样本。 | 会场日志上不放限时变量。计时用带期限的全局变量（本体 `set_global_variable = { name = … years = 10 }`，`common/decisions/india_decisions.txt` 第 42 行；T7 中全局 deadline 正常倒数）或写在成员国上。窗口读国家变量要经 .MakeScope，从主导国 `GetGlobalVariable(…chair).GetCountry.MakeScope` 读；主导国没有计时就显示不带日期的阶段行。结构检查第 19 关查。 |
| 临时和已保存的作用域同名 | `Trying to add the temporary target 'agenda_record' which has the same name as a permanent target`（run9-F6/error.1.log 第 1 行）。表决事件显示期间重复求值会重复报错。 | 给临时绑定独立的名字，或由调用处直接传入要读的记录。按实际调用者检查每个读点。改法待实机证实。 |
| 对象相等比较 | `Left side and right side during comparison were of different types (left was 'country', right was 'journal_entry')`（run9-F6/error.log 第 390–397 行）。 | 在默认议案分支写名义提案标记。需要比较可能由国家或日志持有的两项记录时，比较唯一登记号。改法待实机证实。 |
| 地块（province）上的变量 | 地块作用域不能存变量，读写都报错：`set_variable effect [ This scope doesn't support variables. Scope: 地块 x0AC4E5（30678） ]`、`remove_variable effect [ This scope does not have variables ]`（2026-11-22 error.log，部署 8ac873a，正式源 common/scripted_effects/nesnd_acw_slavery_question.txt 改前第 94、103、104 行）。写入失败后读取永远为空，按变量判断的条件从不成立。地块本身可以放进州地区或国家的变量名单，遍历名单能走到地块（同一日志）。 | 按地块记的数据存在州地区或国家的名单里：「属于 X」写成「在 X 的名单里」，加入前用 `is_target_in_variable_list` 查重，查之前先 `has_variable_list`。例：正式源 ff264b6 的西进，美方国家上的 `nesnd_hus_west_held_land`、州地区上的 `nesnd_hus_west_awarded_land`。改法待实机证实。 |

### 脚本数值里的地区迭代器〔1.15.3 本体已核；2026-12-12 存档证据〕

脚本数值里写 `every_state_in_<地区>`、`every_country_in_<地区>` 不报错，但结果恒为 0；原版 `common/script_values/ip5_je_values.txt:1460、1469` 也注明 `every_country_in_europe` 在此不起作用。改用 `every_state`、`every_country` 加 `limit = { is_in_geographic_region = … }`。触发里的 `any_country_in_<地区>` 可用（同文件 `:1572`）。

## 界面预览与全局日志〔实机行为 1.15.2；T6 run10 的 error.log、存档与 debug.log，F8 2026-11-21；引用的本体行 1.15.3 已核〕

**界面预览会走效果。** 事件选项、scripted_button 的 effect、决议 when_taken、以 ExecuteTooltip 调用的 scripted_gui effect，显示时按预览方式求值，包在 hidden_effect 里也一样；事件打开、按钮悬停期间每帧都走。预览中 set_variable、change_variable 等变量效果不执行，if、else_if 的 limit 照常求值。所以同一条链里先写、后在 limit 或比较里读的变量，要写 `var:X ?= 值` 或先 `has_variable`。T6 中丹麦打开「修改会期」事件，每帧报三条，第一条：

```
Error: Failed to fetch variable for 'nesnd_congress_pending_lane' due to not being set
```

- 保存作用域（save_scope_as 等）在预览中照常保存；写在被条件挡住的分支或循环里、读在外面时，后读才要 `?=` 或 `exists`。依据本体 `events/belle_epoque_events.txt` 第 1665–1676 行，选项先 save_scope_as，再无守护地进入该作用域。T6 重跑中，丹麦「修改会期」、法国选票 .1、俄国签署请求 .8 打开后暂停 60 秒以上，错误计数都不涨（440、472、4483 不变），这些选项的效果链里都有先保存、后读取的作用域。这是间接证据：只说明这几个入口没有因此出错。
- **条件提示不走 hidden_trigger。** 引擎生成条件列表（scripted_gui 的 IsValidTooltip、scripted_button 和决议的 possible、事件选项的 trigger）时不进入 hidden_trigger；实际判定（IsValid、选项能否点）照常进入。所以写在 hidden_trigger 里的 save_temporary_scope_as 在提示里没有值，外面读它就报错，悬停期间每帧都报。已证实：T6 重跑中法国为丹麦递交集体防御，确认页 7 秒内 3,630 条，按钮照样可点、议案照常通过，第一条：

  ```
  Error: Event target link 'scope' returned an unset scope
    Script location: common/scripted_triggers/nesnd_agenda_collective_defence.txt:6
  common/scripted_guis/nesnd_congress_window.txt:89
  common/scripted_triggers/nesnd_congress_window.txt:133
  common/scripted_triggers/nesnd_congress_window.txt:18
  common/scripted_triggers/nesnd_org_session.txt:114
  common/scripted_triggers/nesnd_org_registry.txt:83
  common/scripted_triggers/nesnd_agenda_collective_defence.txt:11
  ```

  写法：保存放在 hidden_trigger 外，写在同一触发器最前面（有存在性检查守着的，紧接在检查之后），hidden_trigger 里只留 is_country_alive、exists 之类的判断。保存本身不产生提示行。本体在显示条件列表的 possible 里直接保存：`common/treaty_articles/02_guarantee_independence.txt` 第 44–47 行（1.15.3）（含只装一句保存的作用域切换）；`common/scripted_buttons/04_russia_buttons.txt` 第 58–61 行（custom_tooltip 里保存，外面再读）。结构检查第 16 关查这一条。
- 本体守护实例（都在事件选项里）：`var:X ?= 值` `events/balkans_events/00_ip3_hungary_events.txt` 第 2298 行；`scope:X ?= 值` `events/agitators_events/garibaldi_events.txt` 第 966–967 行；`scope:X ?= { 效果 }` `events/1848.txt` 第 448 行；`has_variable` `events/agitators_events/algeria_events.txt` 第 986 行；`exists = scope:X` `events/agitators_events/dreyfus_events.txt` 第 559 行。
- 结构检查第 15 关按这一条查国际组织的入口（`tools/check/README.md`）。

**context = none 的日志没有持有国。** 会场日志 je_nesnd_congress 这类全局日志，日志作用域里的 `owner` 为空，`owner = { set_variable … }` 什么也不写（T6 存档里没有一个国家带 display_clock，debug.log 报它设置但从未使用）。界面上 `JournalEntry.GetCountry` 取不到国家，`GetVarTimeRemaining` 得 0，日期显示成当天。要按国家显示计时，变量写在国家上，界面从一个确定的国家读，例如主导国 `GetGlobalVariable(…chair).GetCountry.MakeScope`。这种日志自己身上带期限的变量也不倒数（上表「会场日志上的限时变量不倒数」）。结束这种日志见上文 conclude_journal_entry。

**无方向条约没有 source_country、target_country。** 同盟（alliance）、共同防御（defensive_pact）这类条款没有方向，读 `source_country`、`target_country` 报 `Can only get source_country of directed articles. defensive_pact is not directed`（T6 重跑，波兰保证案条件提示，全部出自窗口的条件悬停）。条件提示会对条约的每一款逐行求值，即使前一行 `has_type` 已不成立，所以只在有方向的条款上读两端：`trigger_if = { limit = { is_directed = yes } source_country = … }`，本体 `common/treaty_articles/31_ship_transfer.txt` 第 288–292 行。判断一国是否为某条约的一方用条约作用域的 `binds = <国家>`（docs/triggers.log「binds」）；无方向条约的双方取条约的 `first_country`、`second_country`（docs/event_targets.log 第 7–23 行）。

**嵌套取到的键看不到 SCOPE。** 2026-11-23，1.15.2 观察者悬停吴国「第二次靖难」军心条，标签打开的内层读取 `SCOPE.sCountry`，同一秒连报七组错误，随后游戏以 `EXCEPTION_ACCESS_VIOLATION` 崩溃。见文档目录 `Victoria 3/crashes/victoria3_01261023_003501/` 的 `logs/error.log` 末尾与 `exception.txt`。〔T7 run12，2026-11-21〕顶层键（事件 title／desc／option name、custom_tooltip 的键、界面 text 属性）和用 `$键$` 内联进来的文字能读 `SCOPE`。经 `Localize('键')`、`SelectLocalization(条件,'键1','键2')` 的键名参数、`Localize(Concatenate(…))` 拼出的键、`X.GetCustom('名')` 选中的键取到的那一层另建求值环境，`SCOPE` 为空：读它就报错，这段文字是空的。T7 中每次显示报一组三条（13 次选票 39 条；军援确认页每帧一组，暂停中 27,561 条）。外层的 SelectLocalization 不报错，进到被取的键里第一处读 SCOPE 才报：

```
Promote 'SCOPE' returned nullptr, in 'nesnd_congress_text_kind('nesnd_congress_','congress_venue','congress_motion_index').IsSet'
FetchData failed for 'SelectLocalization(nesnd_congress_text_kind(…).IsSet,'nesnd_congress_doc_ballot','nesnd_congress_event_ballot_fallback')'
Data error in loc string 'nesnd_congress_doc_ballot_bound'
```

截图 run12-T7稳定性/截图/界面/选票.1_100%.png：.1 正文只剩关系警告，文书那一段空白。同一轮「待议名单_100%.png」里，经 SelectLocalization 取到的键读列表项的 `Scope`（界面数据上下文），再 `Localize(Concatenate('nesnd_agenda_', 旗标名))` 取静态名字，都正常显示：丢的只是 SCOPE。

- 规则：读 SCOPE 或保存作用域的文字只作顶层键，或经 `$键$` 内联进顶层键。Localize、SelectLocalization 的键名参数、Localize(Concatenate(…))、GetCustom 只取不读 SCOPE 的键：静态名字，以及读 GetPlayer、全局变量、GetStaticModifier、界面数据上下文的键。结构检查第 18 关查。
- 在同一层用条件守护、直接写表达式：本体 `localization/english/caucasus_l_english.yml` 第 60 行 `SelectLocalization(SCOPE.sCountry('russia_scope').IsValid, SCOPE.sCountry('russia_scope').GetName, 'RUS')`。同一行里被 SelectLocalization 选中的几个键（je_caucasian_war_reason_russia 等）都不读 SCOPE。
- 按条件换整段文字，在事件脚本里选键：`first_valid = { triggered_desc = { trigger = { … } desc = 键 } … }`，选中的键是顶层键。desc 列表里 first_valid 可以和别的项并列：本体 `events/oscar_wilde.txt` 第 8–21 行。本体没有 triggered_desc 里再嵌块、first_valid 里再嵌 first_valid 的写法。
- GetCustom 的情形（T6 重跑）：`X.GetCustom('名')` 以 X 为根，自定义本地化触发器里的 `scope:名字` 都没有值，选不到依赖它的那一行，落到兜底；选票 .1、.8、.7 当时全部显示通用兜底。要用保存的对象，把它当接收者：`localization/english/brazil_2_l_english.yml` 第 16 行 `SCOPE.sCountry('britain_scope').GetCustom('royal_navy_loc')`，自定义本地化 `common/customizable_localization/bp1_custom_loc.txt` 只判断根国家本身。
- 本体里经 SelectLocalization 取到、又读 SCOPE 的键只见 `localization/english/events_l_english.yml` 第 397–398 行（远征通知），在通知里是否有效未知，不作依据。F9 曾把事件文书改成在本地化里读槽位、再 Localize 别名键，正是这种嵌套，T7 证实全部取不到。

**save_scope_value_as 的 value 不收布尔变量。** value 按数值求，读一个存着 yes／no 的变量会报类型错，存下来的是数值，之后 `?= yes` 再报一次。T6 重跑原文：`Value of wrong type in 'common/scripted_effects/nesnd_org_ballot.txt:261'. Got value of type 'boolean'`，随后 `Left side and right side during comparison were of different types (left was 'value', right was 'boolean')`（events/nesnd_congress.txt:77）。要复制一个是非标志，按字面量存：`if = { limit = { $SIGNATURE$ ?= yes } save_scope_value_as = { name = X value = yes } } else = { save_scope_value_as = { name = X value = no } }`（大陆会议副本 nesnd_org_ballot.txt 第 264–268 行，F9）。用字面量 `value = yes` 保存、再经变量 `= yes` 比较的写法在同一轮没有报错。

## 国家集团〔效果说明出自 `docs/effects.log`（1.15.0 导出，1.15.2 未重导出）；defines、身份与原则 1.15.3 本体已核，2026-12-04〕

| 事实 | 出处 |
|---|---|
| 授权点数上限 `MAX_MANDATES = 3`；`add_power_bloc_mandate = N` 在集团作用域执行，超出上限的部分被截掉（说明原文 capped by MAX_MANDATES），所以一次给 3 点即补满，写 4 也只到 3。 | `common/defines/00_defines.txt` 第 1409 行；effects.log 第 365 行 |
| 原则只能 `add_principle`、`remove_principle`（集团作用域，值为 power_bloc_principles 的键）。没有改身份的效果：身份只在 `create_power_bloc` 里给，改身份只能解散再建。 | effects.log 第 377、33196 行；全文只有第 1052 行 create_power_bloc 一处出现 identity |
| `create_power_bloc = { name map_color founding_date identity principle member }`，在国家作用域执行，该国成为盟主。name 是本地化键，map_color 写 `{ R G B }` 或 hsv，founding_date 可省，principle、member 可重复。 | effects.log 第 1047 行；用例 `common/history/power_blocs/` |
| 新建集团时盟主的附属国自动加入，不必写 member。 | 本体 `events/iberia_events/ip4_lusosphere_events.txt` 第 302 行注释；NESND `common/history/power_blocs/ce_power_blocs.txt` 法国「大陆体系」同样只写盟主 |
| `join_power_bloc = <盟主国>`：本国加入目标国领导的集团。原版外交行动另要求加入方非附属国、非去中心化、非革命国，并要求威望或排名低于盟主（否则会立刻引发争夺）。 | effects.log 第 7419 行；`common/diplomatic_actions/26_join_power_bloc.txt` 第 8–31 行 |
| `leave_power_bloc = yes` 只对核心成员有效，附属国随宗主；盟主离开时领导权交给下一个合格成员，没有就解散集团。 | effects.log 第 7517 行 |
| `destroy_power_bloc = yes` 在集团作用域执行，解散并移出全部成员，不发通知；说明写明只应由盟主调用、引擎不强制，先用 `is_power_bloc_leader = yes` 守住。原版用例 `events/russia_events/russian_civil_war_events.txt` 第 1069 行。 | effects.log 第 1234 行；triggers.log 第 9860 行 |
| 作用域链：国家 `.power_bloc` 到集团，集团 `.identity`、`.num_mandates`、`.power_bloc_leader`；触发器 `is_in_power_bloc`、`is_power_bloc_leader`、`can_leave_power_bloc`、`has_identity`。 | event_targets.log 第 1460、1905、1910、1915 行；triggers.log 第 9435、9860、6298、7792 行 |
| 贸易联盟身份 `identity_trade_league` 本身带 `power_bloc_customs_union_bool = yes`，即统一市场；原则 `principle_market_unification_2`、`_3` 也各带一份。所以只去掉市场统一原则分不了市（[regional-history-and-survival](../references/regional-history-and-survival.md) 的 1.13.11 记录，1.15.3 复核仍成立）。 | `common/power_bloc_identities/00_power_bloc_identities.txt` 第 3 行；`common/power_bloc_principles/00_power_bloc_principles.txt` 第 191、213 行 |
| 加入后 6 个月内不能离开（`LEAVE_COOLDOWN_MONTHS = 6`）；集团至少 2 个成员（含盟主）才算存续（`MIN_MEMBERS = 2`）；成员威望超过盟主 1.2 倍时开始争夺领导权。脚本 `leave_power_bloc` 是否也受冷却限制，未查到用例。 | `00_defines.txt` 第 1403、1404、1411 行 |
