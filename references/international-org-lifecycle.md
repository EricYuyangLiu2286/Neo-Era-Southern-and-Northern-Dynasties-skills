# 国际组织的解散与改组
何时读：写组织的解散、改组为国家集团，或查解散后谁还会运行。不必读：只加议题、改文字或数值。

解散与改组已在大陆会议开发副本 c3e4788（L1）实现，本页是写法和实现位置。实现：议题 bloc_reform（改组为国家集团）、dissolve（直接解散），E/T/V 各一份 nesnd_agenda_<议题>.txt；dissolution 族 E/nesnd_agenda_family_dissolution.txt（enact、forget）与 T/同名文件（reforms）；调度层 nesnd_org_flow.txt 的 nesnd_org_flow_dissolve、nesnd_org_flow_forget；各层 nesnd_org_session_forget、nesnd_org_ballot_forget、nesnd_org_measures_forget、nesnd_org_core_forget；组织契约 nesnd_congress_window_forget（E/nesnd_congress_window.txt）、nesnd_congress_on_dissolve（E/nesnd_congress.txt）；事件 nesnd_congress.14；通知 nesnd_congress_dissolved；会场日志与五个措施日志的解散结局。分层与入口见[国际组织](international-org.md) §2、§4；每个持久键的清法在[状态键表](international-org-state.md)的「解散时」一栏；国家集团的引擎事实在 [engine-facts](../lookup/engine-facts.md) §国家集团。

## 1　四个环节

| 环节 | 文件：定义 | 写法 |
|---|---|---|
| 1 登记 | E/nesnd_agenda_family_dissolution：nesnd_agenda_family_dissolution_enact | 解散类议题（直接解散、改组为国家集团）组成 dissolution 族（议题页 §9「同族议题」）。族 enact 只写 `set_global_variable = { name = nesnd_$ORG$_dissolve_pending value = flag:$MOTION$ }`，不拆任何东西。族文件另放议题层清理 nesnd_agenda_family_dissolution_forget（见第 2 节⑤⑥，不删 dissolve_pending）和 nesnd_agenda_family_dissolution_clear_pending（只删 dissolve_pending，第⑦步钩子之后调），因为它们不属于任何单个议题；T 同名文件放 reforms = { ORG }：`global_var:nesnd_$ORG$_dissolve_pending ?= flag:bloc_reform`（变量里存旗标再比较，照本体 common/scripted_triggers/00_coa_triggers.txt:729）。**旗标不存保存值**：本体没有用 save_scope_value_as 存旗标的实例，effects.log 只承诺数值和布尔，存不进时改组会静默变成普通解散（F18）。钩子在清 pending 之前直接读全局变量。 |
| 2 闭幕 | 不改 nesnd_org_session：nesnd_org_recess | 本届剩余议案照常表决结算，直到会期回到 recess。不在 nesnd_org_recess 里拆：它在选案和结算链中途被调用，见 nesnd_org_flow.txt 第 185 行（flow_progress_sitting）、第 267 行（flow_withdraw_pending）和 nesnd_org_session.txt 第 724 行（advance_after_item，经 flow_finish_item）。这时同一脉冲的归档、回执和后续选案还没走完，例如 flow_try_lane 撤下无效案后，flow_progress_sitting 还会试下一条通道。 |
| 3 不再开会 | nesnd_org_flow：nesnd_org_flow_weekly 第 61 行，nesnd_org_flow_monthly 第 96、108 行，nesnd_org_flow_yearly 第 137 行 | 四处从 recess 开会：61 行周脉冲逾期补开（F13 加），96 行首届或到期开会（open_sitting），108 行 recess 时办紧急案（flow_select_agenda REGULAR = no 直接进入表决），137 行年度开会。四处 limit 各加 `NOT = { has_global_variable = nesnd_$ORG$_dissolve_pending }`。递案不拦，登记后递交的案在执行时第②步退回。 |
| 4 执行 | nesnd_org_flow：nesnd_org_flow_weekly 开头 | `if = { limit = { global_var:nesnd_$ORG$_phase ?= flag:recess has_global_variable = nesnd_$ORG$_dissolve_pending } nesnd_org_flow_dissolve = { ORG = $ORG$ } }`，原有内容放进 else。nesnd_org_flow_dissolve 写在调度层 nesnd_org_flow：国际组织 §2 归属表里调度层本来就「连接会期、表决、登记和组织」，在这里依次调各层的 forget，不需要例外。 |

解散之后到引擎结束会场日志之前，会场脉冲还会来。nesnd_org_flow_weekly、nesnd_org_flow_monthly、nesnd_org_flow_yearly 三者开头都先判 `has_global_variable = nesnd_$ORG$_dissolved`，有就什么也不做：整个原有内容（周脉冲连同上面的解散分支）包进 `if = { limit = { NOT = { has_global_variable = nesnd_$ORG$_dissolved } } … }`。

## 2　nesnd_org_flow_dissolve 的顺序

各层清理定义每个只删本层的行，先 every_country 删国家变量和名单，再删全局；分层写，是因为「变量单层写入」关把删除也算写入。

| 步 | 写法 | 键表「解散时」 |
|---|---|---|
| ⓪ 标记与绑定 | 先 `set_global_variable = { name = nesnd_$ORG$_dissolved value = yes }`，不带期限，解散后保留。再存下⑥以后要读的：scope:$ORG$_dissolve_venue（global_var:nesnd_$ORG$_venue）、scope:$ORG$_dissolve_leader（global_var:nesnd_$ORG$_chair），解散类型不存（旗标不进保存值，钩子读全局变量 dissolve_pending），成员名单逐个 add_to_temporary_list 到 $ORG$_dissolve_members。 | 保留（dissolved） |
| ① 通知 | 每个成员国先 nesnd_org_bind_text_venue = { ORG = $ORG$ }（国际组织 §16；会场变量还在才取得到组织名），再 post_notification = nesnd_$ORG$_dissolved（新通知）。 | — |
| ② 退回 | 持有 nesnd_$ORG$_pending 的国家和会场日志各调 nesnd_org_flow_withdraw_pending：移出通道名单、清案卷，发现有撤回回执（nesnd_org_send_result RESULT = 3 及受损方、攻击方回执）。申请名单逐个 nesnd_org_close_application，申请没有现有通知。不用 nesnd_$ORG$_returned，它说议案「重新列为待议」。 | 退回 |
| ③ 措施日志 | nesnd_org_measures：nesnd_org_measures_forget。措施日志挂在对象国上：对带该日志的国家 `conclude_journal_entry = { type = … outcome = <解散结局的 effect_header> hidden = yes }`，立即结束，修正随日志消失。再删发出物层全局。 | 结束日志、随日志结束 |
| ④ 修正 | every_country：remove_modifier nesnd_$ORG$_collective_defence、nesnd_$ORG$_request_cost。 | 移除修正 |
| ⑤⑥ 变量 | 依次调 nesnd_org_session_forget、nesnd_org_ballot_forget、nesnd_org_flow_forget、nesnd_agenda_family_dissolution_forget（不含 dissolve_pending）、组织契约 nesnd_$ORG$_window_forget（界面，见写法细节），最后调 nesnd_org_core_forget。core 只提供这一个 forget，删核心层的行，含 nesnd_$ORG$_started 和开局写的 nesnd_$ORG$_established；nesnd_$ORG$_minutes 与 nesnd_$ORG$_sitting_start_age 由 nesnd_org_session_minutes.txt 写，「变量单层写入」关把它们算作组织层，所以也在 core 删。 | 删除；「保留」行不动 |
| ⑦ 钩子 | `nesnd_$ORG$_on_dissolve = yes`，写在组织政策文件（如 nesnd_congress.txt），读⓪存下的作用域和临时名单，解散类型用族触发器 reforms 读全局变量 dissolve_pending，做组织自己的后续。随后调 nesnd_agenda_family_dissolution_clear_pending 删 dissolve_pending。 | 删除（dissolve_pending，钩子之后） |
| ⑧ 会场 | 会场日志由最上层的解散结局结束，不调效果（见下）。 | 结束日志 |

**会场日志怎样结束。** 会场日志 je_nesnd_$ORG$ 是 context = none 的全局日志，没有持有国，`owner = { conclude_journal_entry … }` 落空（engine-facts「context = none 的日志没有持有国」）。解散结局写成它的第一个 outcome 块，排在所有其他结局之前：

```
outcome = {
	header = nesnd_$ORG$_dissolved_header
	effect_header = nesnd_$ORG$_dissolved_header
	color = "blue_negative"
	conclusion_desc = nesnd_$ORG$_dissolved_desc
	trigger = { has_global_variable = nesnd_$ORG$_dissolved }
}
```

引擎按结局检查自己结束日志，不调任何效果。全局日志用 outcome 的 trigger 结束，照本体 common/journal_entries/00_player_objectives_great_game.txt 第 334 行的 outcome 块（该日志第 10 行 context = none）。

**成立入口。** on_actions/nesnd_congress.txt 第 8 行的 nesnd_congress_start，limit 加 `NOT = { has_global_variable = nesnd_congress_dissolved }`，解散后不再成立。

键表就是清单：新增组织状态必须同时加进键表，各层 forget 按键表逐行写，否则第 14 关不过。

## 3　纸面演练：改组为国家集团

作者要的是一个名叫「大陆会议」的贸易联盟国家集团。K = bloc_reform，照现有的 interval（改会期间隔）写：同是组织自身事务、无对象、由会场日志按钮递交。下表未写的属性一律为 0。

| 接线 | 写法 |
|---|---|
| 文件与登记 | 按议题页 §5 建 E/T/V 三份 nesnd_agenda_bloc_reform.txt，按 §7 补 33 行登记、§8 补九项文字和五个必备键，按国际组织 §16 在 nesnd_org_text_catalogue 末尾加一槽（当时的下一个号），并把 nesnd_org_seed_text_slots 里的末槽检查改成这个号。D(enact) 这一行照军援直接调族叶：`scope:agenda_proposer = { nesnd_agenda_family_dissolution_enact = { MOTION = bloc_reform ORG = $ORG$ } }`，本题不设自己的 enact；其余接口用本题的叶。register 行照 §7 传 ORG；candidates 等空叶照 interval，分发行写 `= yes`（§7「空叶= yes」）。D(ui_catalogue) 一行放在 interval 那行之后。 |
| 递交 | 提案入口在窗口（国际组织 §4：会场日志不挂议题按钮），照同是无对象议题的 peace_order：ui_category = 4（会务），offer_shown 调 still_valid，按议题目录起草。candidates、ai_docket 空，ai_offer、ai_adjust 为 0，can_file 含 is_player = yes，AI 不递。（026e4f1 时本页写的日志按钮与 ui_category = 0 已过时。） |
| 属性 | targetless = 1、lane = 3（重要问题）、importance = 1、priority = 1、ui_category = 4。register 照 interval 交回 category 1、form 1、requires_signature no、injury_role 0、term_years 0、agenda_nominal_proposer no、agenda_cost 0，门槛写字面量 agenda_threshold = 2，清 agenda_beneficiary、agenda_harmed。 |
| 资格 | can_file：`is_player = yes`、本国是成员、没有 nesnd_$ORG$_dissolve_pending；still_valid 查后两条。T 的 can_file、still_valid、offer_shown 三行只传 ORG（叶不读 TARGET，照 peace_order），territory_at_peace、ui_state_terms 写 `= yes`。 |
| 文字 | economic_title 选 nesnd_congress_ballot_procedure，ballot 选 nesnd_congress_text_named_ballot，passed 选 nesnd_congress_text_resolution，target_receipt 选 nesnd_congress.7.passed，rejected 选 nesnd_congress.7.rejected，proposer_veto、krakow_veto 选 nesnd_congress_target_veto_tt，signature_request 选 nesnd_congress.8.d，harmed 选 nesnd_congress_event_harmed_fallback。都是共用句式，_desc 写改组的实际后果，_ballot、_passed 转引所选句式（议题页 §9 谴责表）。 |
| 后续 | nesnd_congress_on_dissolve（nesnd_congress.txt）：族触发器 nesnd_agenda_family_dissolution_reforms 为真（读全局变量 dissolve_pending）且 scope:congress_dissolve_leader 存在时，在主导国下写五步；主导国空缺时只做普通解散。主导国按 nesnd_org_fill_chair 总是非附属国。族里另有 dissolve（直接解散），资格、属性、文字照本题，钩子遇它只做普通解散。组织文件不写议题旗标（第 1 关），钩子用族触发器 nesnd_agenda_family_dissolution_reforms = { ORG } 判是否改组。 |

五步写在 nesnd_congress_on_dissolve 的同一个 effect = { } 块里，按①到⑤逐行写：记变量、解散、新建、加入、加点数。效果按书写顺序执行，上一行解散、下一行新建即可。不拆脉冲，不列为待实机项，不再找原版先例。

| 步 | 效果 | 作用域 |
|---|---|---|
| ① 记变量 | 主导国 is_power_bloc_leader = yes 时：`power_bloc = { every_power_bloc_member = { limit = { NOT = { this = scope:congress_dissolve_leader } is_subject = no } set_variable = { name = nesnd_congress_rebloc value = 1 } } }`。再 every_in_list congress_dissolve_members（同样排除主导国和附属国）：已有该变量改 3，否则写 2。主导国只是别国集团的成员时，不记那个集团的成员。 | 主导国 → 原集团；临时名单 |
| ② 解散 | `if = { limit = { is_power_bloc_leader = yes } power_bloc = { destroy_power_bloc = yes } } else_if = { limit = { is_in_power_bloc = yes } leave_power_bloc = yes }`；不在集团时什么也不做。 | 主导国 → 集团 |
| ③ 新建 | `create_power_bloc = { name = nesnd_congress_bloc_name map_color = { 30 60 170 } identity = identity_trade_league principle = principle_internal_trade_1 }`。name 的本地化键中文「大陆会议」，英文 “Continental Congress”。principle 取贸易联盟主原则组 principle_group_internal_trade 的第一级（本体 common/power_bloc_principle_groups/00_power_bloc_principle_groups.txt 第 22–30 行，第 23 行 primary_for_identity = identity_trade_league；原版关税同盟同样这样建，common/history/power_blocs/00_power_blocs.txt 第 59–60 行）。贸易联盟身份本身统一市场（engine-facts §国家集团），这是作者要的效果。颜色实测后再调；身份只能在这里定。不写 member，附属国自动加入。 | 主导国 |
| ④ 加入 | `every_country = { limit = { has_variable = nesnd_congress_rebloc is_in_power_bloc = no } join_power_bloc = scope:congress_dissolve_leader if = { limit = { var:nesnd_congress_rebloc >= 2 } trigger_event = { id = nesnd_congress.<新号> } } }`；随后另一个 every_country 对所有带这个变量的国家 remove_variable，没加入的也删。 | 各国 |
| ⑤ 点数 | `power_bloc = { add_power_bloc_mandate = 3 }`（上限 3，写 4 也被截到 3）。 | 主导国 → 新集团 |

选择事件是 events/nesnd_congress.txt 的 nesnd_congress.14（.12 是开战、停战次日重数战争的隐藏事件，.13 是退出决议的隐藏事件），国际组织 §12 的事件清单同时加上它。④里不延迟发出，事件内取新集团用 root.power_bloc（读不到⓪的作用域）。选项「留下」无效果且为 AI 默认（ai_chance 高），「退出」写 leave_power_bloc = yes。事件弹出时会场变量已在⑥删除，文字取组织名直接用名字键 je_nesnd_congress（国际组织 §16 的回退）。盟主自己不 join，属国随宗主。

## 4　写法细节

- 修正不是变量，不受「变量单层写入」关约束，所以④留在 nesnd_org_flow_dissolve 里直接 remove_modifier。
- 界面状态在玩家国家上，组织层不认识窗口名：组织政策另提供契约 `nesnd_$ORG$_window_forget = yes`（大陆会议写在 E/nesnd_congress_window.txt，对 every_country 调 nesnd_cw_reset，再删 nesnd_cw_view、nesnd_cw_seen、nesnd_cw_opened_by_decision；nesnd_cw_reset 已按目录清各议题的 nesnd_cw_options_<议题>）。新组织在国际组织 §12 第一行补 on_dissolve、window_forget。
- nesnd_org_core_forget 写在 nesnd_org_core，开局键用 `nesnd_$ORG$_established` 删。名单用 clear_variable_list／clear_global_variable_list，带期限的变量照样 remove_variable，deadline 调现有 nesnd_org_cancel_deadline。nesnd_org_flow_forget 不删 nesnd_$ORG$_dissolved。
- nesnd_congress_rebloc 属组织层，由钩子在④自己删，不进任何 forget。
- 删除一律写 $ORG$ 形式（如 nesnd_$ORG$_venue），本来没有组织段的键（如 nesnd_agenda_poland_migration_cooldown）照原名。键表按写入处的拼写登记；第 14 关只比写入，不查 forget 删没删全，forget 要对着键表逐行核。②退回后各层 forget 仍清空通道名单和申请名单。
- ②的找法：every_country 加 has_variable = nesnd_$ORG$_pending，会场日志另查一次；nesnd_org_flow_withdraw_pending 已在选案撤下时对两种持有者这样调用，只收 ORG。nesnd_org_close_application 在申请国根调用，只收 ORG。成员名单本身含附属国。
- 解散后引擎仍会触发的入口：三个会场脉冲见第 1 节末。on_actions/nesnd_congress.txt 的 nesnd_congress_rebel_cleanup、record_revolution_play、uprising_ended、uprising_won 无条件写起义记录，各加 `trigger = { has_global_variable = nesnd_congress_established }`（record_revolution_play 已有 trigger，并进去；这个变量开局就有、解散才删，成立前的行为不变）；决议 nesnd_congress_voting_instructions 的 is_shown 只查 is_player，同样加这一条。后来加的入口也加了：nesnd_congress_war_started、_war_ended（F15）与隐藏事件 .12 的 trigger，退出决议 nesnd_congress_leave 的 is_shown 与隐藏事件 .13（O2），挑战博弈 dp_nesnd_congress_challenge 的 possible；年度结算里的 AI 退出随年度脉冲被 dissolved 判挡住。其余订阅和外交行动靠已删的成员名单、主导席位、会钟号或 voting 自然失效。
- ②时会期已是 recess，nesnd_org_flow_withdraw_pending 末尾的 recess 分支要求 phase = voting，不会触发选案或会钟。
- 解散结局：会场日志和各措施日志用同一组键，effect_header 是 nesnd_$ORG$_dissolved_header（conclude_journal_entry 按它选），header 用同一键，conclusion_desc 用 nesnd_$ORG$_dissolved_desc，color 取 "blue_negative"（可见结局要 color，见 journal-display）。会场日志的 trigger 读 dissolved（第 2 节）；措施日志的 trigger 写 `always = no`，只由③结束。解散通知照 common/messages/nesnd_congress.txt 的 nesnd_congress_returned 写一项，文字键为 notification_nesnd_congress_dissolved_name、_desc、_tooltip，发给全部成员，含附属国。通知类型 nesnd_$ORG$_dissolved 与全局变量 nesnd_$ORG$_dissolved 同名，一个在 messages、一个是变量，互不冲突。
- 本页行号依副本 c3e4788；行号漂移时以定义名为准。检查工具不按固定族名单核对，新族不必登记到工具。
