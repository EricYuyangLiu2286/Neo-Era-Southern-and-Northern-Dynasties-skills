# 国际组织与大陆会议
何时读：改会期、表决、政策或接新组织。不必读：其他日志或纯文字。

## 1　从哪里读
目录相对 MOD 根。效果、触发器、数值在 common/ 下： scripted_effects、scripted_triggers、script_values。新增议题见[接口与实例](international-org-agenda.md)（§5–11）；当前清单见 §13。集体防御和和平令的引擎接线见议题页 §15。

## 2　文件归属
窗口 → 显示／入口 → 调度 → 会期／表决 → 登记 → 议题 → 发出物。跨层写变量调用所属层。

| 层 | 文件、代表定义 | 写入与调用 |
|---|---|---|
| 组织 | nesnd_org_core：nesnd_org_init_members、arm_deadline、cancel_deadline；nesnd_congress、nesnd_congress_tuning | core 只调组织契约；管成员、主导席位、基金、缴款和 deadline。政策可调入口。 |
| 调度 | nesnd_org_flow：nesnd_org_flow_weekly、flow_settle_agenda；会场脉冲、事件、on_actions | 连接会期、表决、登记和组织，写起义及继承记录。 |
| 会期 | nesnd_org_session：nesnd_org_register_pending、select_general、archive_decision | 调登记、组织；写 pending_*、阶段、审议、剩余席位、结果档案和会钟。 |
| 表决 | nesnd_org_ballot：nesnd_org_issue_ballots、tally、clear_round_fields | 调登记、组织；写冻结票权、序号、签署、票数及 wait。与会期互不调用。 |
| 登记 | 三目录 nesnd_org_registry，组织数值 nesnd_congress_agenda_ai_adjust | 按上下文分发给叶、返回值或名单；使用 agenda_kind 等。 |
| 议题 | nesnd_agenda_<议题>、nesnd_agenda_family_<族>，如 nesnd_agenda_sanction_register | 查资格、发措施，交回临时载荷，管议题专有记录如 russian_no_serial。 |
| 发出物 | nesnd_org_measures：nesnd_org_issue_measure；journal_entries/nesnd_congress_measures | 写措施日志 resolution、issuer、reason、期限与对象。 |
| 界面 | nesnd_congress_window：nesnd_cw_display_*、草稿效果；data_binding/nesnd_cw_display | 窗口、日志按钮、决议经显示接口读状态、经六入口改核心，自己写选择、草稿和缓存。 |

## 3　一届怎样走
会场周／月／年脉冲调用 nesnd_org_flow_weekly、monthly、yearly，传 ORG=congress；管推进、成立转介、年度收付。
nesnd_org_open_sitting、nesnd_org_flow_select_agenda、nesnd_org_flow_progress_sitting 管 recess → review → voting；按紧急事项、程序事项、重要问题、一般议案（urgent/procedure/important/general，1–4）办理。待议名单存持有者：提案国、入会／违约国或会场（名义案）。record_now 指原案卷。
flow_settle_agenda 计票、记结果、执行、算关系、归档、发回执、调结果钩子，再推进。flow_deadline_reached、flow_withdraw_pending 办逾期和撤回。
启用 side_taking 的议题（卡尔斯）由 nesnd_org_tally 调 nesnd_org_record_side_ballot：否决、拒签、逾期未签时在提案国存 side_target、side_serial、side_kind、side_yes／side_no，默认五年。签署通过清旧记录，新案替换旧案。on_diplomatic_play_started 调 nesnd_org_flow_side_taking，由公用 nesnd_org_flow_join_side 按双方及资格加支持者，确认入场才发 side_joined。组织回调随后调用集体防御的 on_play 叶。会场 nesnd_cw_display_describe 和事件 .1 按常量显示 side_notice。

## 4　从界面或事件发命令
六入口均为国家根，带 nesnd_org_ 前缀、收 ORG。

| 入口与所在文件 | 除 ORG 外的实参、调用前准备 | 返回或写入 |
|---|---|---|
| file（session） | KIND = flag:议题、TARGET = 国家（无对象用本国占位）、DEFEATED = yes/no；按需准备 scope:<组织>_war、_selected_state、_requested_years | org_filed_<组织> 返回 yes/no；入名单、按条件收费、发回执 |
| cast_vote（ballot） | CHOICE = 0 弃权、1 赞成、2 反对；提供 <组织>_serial 和 <组织>_voter，截止后只接受弃权 | 记录选择，以已冻结票权更新票数和 wait |
| answer_signature（ballot） | ANSWER = 1 同意、2 拒绝；签署国提供 <组织>_serial | 写 signature_now |
| set_voting_mode（ballot） | MODE = 0 手动、1 自动弃权、2 自动赞成；玩家国家，无预存作用域 | 写 auto_vote，刷新参与状态 |
| withdraw（flow） | 提案国，无其他参数或预存作用域 | 合规时撤下本国待议案、发回执 |
| support（session） | NUMBER = 本届有效一般候选的登记号，无预存作用域 | 记录 support 和 support_session；过期或锁定时保持原状 |

## 12　接入第二个组织
league 需改公用层和议题效果／触发器 0 处。各文件全量换名，congress 换 league（含 je_ 和快照名），nesnd_cw_ 换 nesnd_league_window_。

| 对照文件（同目录） | 新组织提供的定义／接法 |
|---|---|
| common/scripted_effects/nesnd_congress | nesnd_league_{default_motion,fill_docket,fallback_chair,monthly_referrals,request_peace,snapshot_result_context,clear_voter_context,close_result_context}。政策覆盖列案、补位、转介和结果。实现解散后另提供 nesnd_league_on_dissolve、nesnd_league_window_forget 和通知 nesnd_league_dissolved（§17）。采用表决站队的组织另在外交政策文件提供 nesnd_league_side_record_kind，读取提案国保存的议题旗标。旧存档缺旗标时按本组织当时开放的议题恢复。 |
| common/scripted_triggers/nesnd_congress | eligible、show_member_journal、parent_play_open、can_challenge、target_holds_chair，均带新组织前缀。 |
| common/script_values/nesnd_congress_tuning、nesnd_congress | 后缀见下，调用用 nesnd_$ORG$_<名字>。 |
| common/journal_entries/nesnd_congress、nesnd_congress_measures；common/on_actions/nesnd_congress | je_nesnd_league 会场与 je_nesnd_league_{sanctions,aid,demand,aid_economic,aid_civil} 五个措施日志、组织成立、到期、席位继承。on_monthly_pulse、on_revolution_start/end、on_secession_start/end、on_diplo_play_start、on_diplo_play_war_start、on_diplomatic_play_started、on_state_owner_change、on_civil_war_won 用原名订阅。例如 on_monthly_pulse = { on_actions = { nesnd_league_start } }。订阅项只写名字；其效果调用带参公共接口时才传 ORG = league。 |
| events/nesnd_congress；common/messages、static_modifiers、scripted_progress_bars、named_colors 的 nesnd_congress* | 事件 nesnd_league.{1,2,4,5,6,7,8,9,11}；组织通知 ballot_annulled、returned、review_open、side_joined、collective_joined，修正 request_cost、sanction、aid、aid_economic、aid_civil、collective_defence，秩序条 order_bar 和地图色 map_*。 |
| common/diplomatic_actions、diplomatic_plays、war_goal_types 中的 nesnd_congress | nesnd_league_apply、dp_nesnd_league_challenge、wg_nesnd_league_challenge。 |
| common/scripted_effects、scripted_triggers、script_values、scripted_guis、customizable_localization 的 nesnd_congress_window；common/scripted_buttons/nesnd_congress、decisions/nesnd_congress_voting | 新建 league 的显示、草稿、界面命令、日志按钮和打开窗口决议。 |
| gui/nesnd_congress_window.gui、gui/journal_entry_widgets/nesnd_congress_entry.gui、gui/scripted_widgets/nesnd_congress_window.txt；data_binding/nesnd_cw_display.txt | 注册新窗口及日志控件。data_binding/nesnd_league_window_display.txt 的宏名例如 nesnd_league_window_display_kind_now(Prefix)，GUI 调它时实参为 'nesnd_league_'（变量前缀）。 |
| common/customizable_localization/nesnd_org_registry；localization/{english,simp_chinese}/ 的 nesnd_congress、nesnd_congress_window 语言文件 | 另建 common/customizable_localization/nesnd_league_event_text.txt，九个 nesnd_league_agenda_<选择器>_text（后缀见 §8）；GetCustom 和 scope:league_kind 接本组织事件。另提供本组织的名称片段、载荷守卫与显示宏，见下节。双语提示从全 localization 取原键，含 nesnd_ui_*；共用议题名可复用。 |

花括号逐项展开。

计算值：votes order_value dues_{per_vote,after_raise,after_lower} monthly_dues rebate_share aid_grant two_aid_costs levy_{after_raise,after_lower} monthly_dues_total relation_loss anticipated_votes motion_importance days_before_last_week signature_balance ai_balance agenda_ai_adjust side_{ai_adjust,weak_threshold,war_weight,debt_weight,weak_weight,regular_weight,abstain_chance} motion_abstain_{weight,chance} ballot_balance。

调校值：application_years challenge_army_threshold interval_{years,chair,pending,sanctions} founding_months review_{days,great_power} vote_{days,positive_low,positive_middle,positive_high,negative_low,negative_middle,negative_high} wait_sessions ai_lane_limit extra_{cost_years,cooldown_years,influence} own_motion direct_benefit concession indirect_loss keeping_faith polish_position relation_{factor,loss_1,loss_2,loss_3} leader_{base,relation_factor} protect_partner offer_{national,peace,assistance} retry_penalty sanction_{term,offer,infamy_support,poor_support,cost,threshold} claim_{radical_share,exchange_years,exchange_core,exchange_outer,exchange_polish_supporter,exchange_polish_opponent} migration_share aid_{parent_ally,parent_poor,cost,grant_fraction,years,heavy_debt,low_sol,low_fund_vote} guarantee_years migration_cooldown_years starting_fund dues_{base,increment,great_power_votes,other_votes,income_cap} rebate_fraction levy_{min,max,cut_surplus,raise_vote,raise_shortfall,lower_vote,lower_shortfall} cordial_{vote_2,vote_3} side_{taking_years,alliance,friendly,war_abstain,debt_abstain,weak_abstain,debt_threshold,weak_ratio} collective_{defence_years,offer,alliance,friendly,claim,war,hostile,weak_ratio} peace_order_{years,offer_threat,offer_weak,weak_ratio,vote_dispute,vote_peace,war_abstain}。

数值不收 ORG。组织评分与调用者放本组织数值文件。议题数值允许引用纯调校常量；基金、制裁、上次被拒的对象等状态先由 nesnd_org_bind_offer_history、nesnd_org_agenda_vote_context 和族触发器按 ORG 绑定。

## 13　检查
技能根： `python -B tools/check/international_org_check.py "<MOD 根或导出的快照>"`。输出定义、层间调用、议题、分发四表。核对分发及实参、层间边界、窗口名单、组织名、固定国家、数值取值、单层写入、作用域和本地化；第 14 关把持久写入与[状态键表](international-org-state.md)逐键比对，加 --state-skeleton 只打印抽出的键。全过退出 0。

## 14　引擎边界
查 [engine-facts](../lookup/engine-facts.md)。名单先判存在，再以 name/value 比长度。期限用字面量或已定义数值，事件 duration 写字面天数。GUI 控件遵循本体嵌套，GetVarTimeRemaining 接收 .MakeScope。临时名与保存名分开；旗标与数字不可直接比较。候选按议题取国家／战争／州。通知保留 cc_partner、cc_new_migrants、cc_result_yes、cc_result_no。

## 16　文字中的组织名和议题名

共用选票、结果、回执和通知用本组织的两个片段。大陆会议的组织名用 `$nesnd_congress_org_name$`，议题名用 `$nesnd_congress_motion_name$`。两种语言分别在自己的 nesnd_congress 语言文件定义。会场日志的名字键 je_nesnd_congress 是组织正式名称的来源。简称「大会」、已发生事件的历史叙述和措施的具体后果按原义保留。

| 场合 | 名称从哪里来 |
|---|---|
| 发事件或发通知 | 在发送处调用 nesnd_org_bind_text(ORG,KIND)。它保存会场日志 <组织>_venue 和本封文书的 <组织>_motion_index。只有组织、没有案件的入口用 nesnd_org_bind_text_venue(ORG)。申请等由引擎生成的标签或提示可直接从实际会场取名；会场尚未成立时回到日志名字键。 |
| 窗口和草案预览 | D(describe) 和 D(settlement_text) 都收 KIND、ORG。它们用 nesnd_org_preview_text 保存临时 venue 和索引，调用不写持久变量。待议名单的每一行另外读取该行案卷的 pending_kind，先查 IsSet，再从旗标取名。 |
| 发生换案、连续发两封文书 | E/nesnd_org_text_payload 的 nesnd_org_text_catalogue 给每种议题一个稳定编号。会场日志变量 nesnd_<组织>_motion_N 保存本议题旗标，已经存在的槽不再重写。新增议题在末尾登记一次，并将初始化快速检查中的末槽编号提高到新编号。既有编号不重排、不复用。 |
| 取值与兜底 | common/customizable_localization 的 nesnd_congress_text_payload 先查作用域，优先本封文书，其次本次预览。data_binding/nesnd_cw_text_payload.txt 的宏从会场的对应变量读 Scope。只有 IsSet 成立才调用 GetFlagName，拼成 nesnd_agenda_K。motion_name 用 Localize 展开这个名字键。缺会场或索引的旧文书会显示「这项议案」／“this motion”。 |
| 独有的第二段 | 当选文分发器指向共用句式时，句式可用同一载荷拼出本题的 _terms、_desc、_ballot_terms、_passed_terms 或 _recipient_terms。选了哪种句式，就提供它要读的后缀键。金额、国家、地区、签署和效果仍由相应字段取值。空载荷的后缀为空。 |
| 固定用途的按钮、措施名及日志 | 按钮尚未递案，持续措施也不随以后收到的文书换名。使用本身对应的议题名字键，从 Localize 取名，专有后果取本措施的键。纸面演练见议题页 §9。 |

## 17　组织的解散与改组

解散尚未实现；本节是写法，按它实现。每个持久键的清法在[状态键表](international-org-state.md)的「解散时」一栏；国家集团的引擎事实在 [engine-facts](../lookup/engine-facts.md) §国家集团。

| 环节 | 文件：定义 | 写法 |
|---|---|---|
| 1 登记 | E/nesnd_agenda_family_dissolution：nesnd_agenda_family_dissolution_enact | 解散类议题（直接解散、改组为国家集团）组成 dissolution 族（议题页 §9「同族议题」）。族 enact 只写 `set_global_variable = { name = nesnd_$ORG$_dissolve_pending value = flag:$MOTION$ }`，不拆任何东西。族文件另放议题层清理 nesnd_agenda_family_dissolution_forget（见下表⑤⑥），因为它不属于任何单个议题。 |
| 2 闭幕 | 不改 nesnd_org_session：nesnd_org_recess | 本届剩余议案照常表决结算，直到会期回到 recess。不在 nesnd_org_recess 里拆：它在选案和结算链中途被调用，见 nesnd_org_flow.txt 第 160 行（flow_progress_sitting）、第 242 行（flow_withdraw_pending）和 nesnd_org_session.txt 第 709 行（advance_after_item，经 flow_finish_item）。这时同一脉冲的归档、回执和后续选案还没走完，例如 flow_try_lane 撤下无效案后，flow_progress_sitting 还会试下一条通道。 |
| 3 不再开会 | nesnd_org_flow：nesnd_org_flow_monthly 第 79、90 行，nesnd_org_flow_yearly 第 113 行 | 三处从 recess 开会：79 行首届或到期开会（open_sitting），90 行 recess 时办紧急案（flow_select_agenda REGULAR = no 直接进入表决），113 行年度开会。三处 limit 各加 `NOT = { has_global_variable = nesnd_$ORG$_dissolve_pending }`。递案不拦，登记后递交的案在执行时第②步退回。 |
| 4 执行 | nesnd_org_flow：nesnd_org_flow_weekly 开头 | `if = { limit = { global_var:nesnd_$ORG$_phase ?= flag:recess has_global_variable = nesnd_$ORG$_dissolve_pending } nesnd_org_dissolve = { ORG = $ORG$ } }`，原有内容放进 else。nesnd_org_dissolve 写在组织层核心文件 nesnd_org_core：它是 nesnd_org_init_members（成立）的反面，§2 把成员、主导席位、基金和 deadline 都归 core。§2 规定 core 只调组织契约，nesnd_org_dissolve 是唯一例外，只调下表列出的各层定义；实现时检查工具的「核心层方向」只为它放行。 |

nesnd_org_dissolve 按下面的顺序写。各层清理定义每个只删本层的行，先 every_country 删国家变量和名单，再删全局；分层写，是因为「变量单层写入」关把删除也算写入。

| 步 | 写法 | 键表「解散时」 |
|---|---|---|
| ⓪ 绑定 | 存下⑥以后要读的：scope:$ORG$_dissolve_venue（global_var:nesnd_$ORG$_venue）、scope:$ORG$_dissolve_leader（global_var:nesnd_$ORG$_chair）、scope:$ORG$_dissolve_kind（global_var:nesnd_$ORG$_dissolve_pending），成员名单逐个 add_to_temporary_list 到 $ORG$_dissolve_members。 | — |
| ① 通知 | 每个成员国先 nesnd_org_bind_text_venue = { ORG = $ORG$ }（§16；会场还在才取得到组织名），再 post_notification = nesnd_$ORG$_dissolved（新通知）。 | — |
| ② 退回 | 持有 nesnd_$ORG$_pending 的国家和会场日志各调 nesnd_org_flow_withdraw_pending：移出通道名单、清案卷，发现有撤回回执（nesnd_org_send_result RESULT = 3 及受损方、攻击方回执）。申请名单逐个 nesnd_org_close_application，申请没有现有通知。不用 nesnd_$ORG$_returned，它说议案「重新列为待议」。 | 退回 |
| ③ 措施日志 | nesnd_org_measures：nesnd_org_measures_forget。各措施日志加一个以 effect_header 标识的解散结局；对 has_journal_entry 的国家 `conclude_journal_entry = { type = … outcome = <该 effect_header> hidden = yes }`。再删发出物层全局。 | 结束日志、随日志结束 |
| ④ 修正 | every_country：remove_modifier nesnd_$ORG$_collective_defence、nesnd_$ORG$_request_cost。 | 移除修正 |
| ⑤⑥ 变量 | 依次调 nesnd_org_session_forget、nesnd_org_ballot_forget、nesnd_org_flow_forget、nesnd_agenda_family_dissolution_forget（含 dissolve_pending）、组织契约 nesnd_$ORG$_window_forget（界面，见写法细节），最后删 core 自己的行，含 nesnd_$ORG$_started 和开局写的 nesnd_$ORG$_established；只删前者的话，on_actions/nesnd_congress.txt 第 12 行会再次尝试成立。 | 删除；「保留」行不动 |
| ⑦ 钩子 | `nesnd_$ORG$_on_dissolve = yes`，写在组织政策文件（如 nesnd_congress.txt），读⓪存下的作用域和临时名单，做组织自己的后续。 | — |
| ⑧ 会场 | `scope:$ORG$_dissolve_venue = { owner = { conclude_journal_entry = { type = je_nesnd_$ORG$ outcome = <解散结局> hidden = yes } } }`；会场日志同样加这个结局。 | 结束日志 |

键表就是清单：新增组织状态必须同时加进键表，各层 forget 按键表逐行写，否则第 14 关不过。

**纸面演练：改组为国家集团。** K = bloc_reform，照现有的 interval（改会期间隔）写：同是组织自身事务、无对象、由会场日志按钮递交。下表未写的属性一律为 0。

| 接线 | 写法 |
|---|---|
| 文件与登记 | 按议题页 §5 建 E/T/V 三份 nesnd_agenda_bloc_reform.txt，按 §7 补 33 行登记、§8 补九项文字和五个必备键，按 §16 在 nesnd_org_text_catalogue 末尾加一槽（当时的下一个号），并把 nesnd_org_seed_text_slots 里的末槽检查改成这个号。D(enact) 这一行照军援直接调族叶：`scope:agenda_proposer = { nesnd_agenda_family_dissolution_enact = { MOTION = bloc_reform ORG = $ORG$ } }`，本题不设自己的 enact；其余接口用本题的叶。register 行照 §7 传 ORG；candidates 等空叶照 interval，分发行写 `= yes`（§7「空叶= yes」）。D(ui_catalogue) 一行放在 interval 那行之后。 |
| 递交 | 照 interval：scripted_buttons/nesnd_congress.txt 照 nesnd_congress_propose_interval 加 nesnd_congress_propose_bloc_reform，je_nesnd_congress 加 `scripted_button` 行，按钮调入口 file（KIND = flag:bloc_reform，TARGET = root 作本国占位，DEFEATED = no）。ui_category = 0（窗口不列）、offer_shown = { always = no }，所以窗口四条路径不改。candidates、ai_docket 空，ai_offer、ai_adjust 为 0，AI 不自主递交。 |
| 属性 | targetless = 1、lane = 3（重要问题）、importance = 1、priority = 1。register 照 interval 交回 category 1、form 1、requires_signature no、injury_role 0、term_years 0、agenda_nominal_proposer no、agenda_cost 0，门槛写字面量 agenda_threshold = 2，清 agenda_beneficiary、agenda_harmed。 |
| 资格 | can_file：`is_player = yes`、本国是成员、没有 nesnd_$ORG$_dissolve_pending；still_valid 查后两条。T 的 can_file、still_valid 两行只传 ORG（叶不读 TARGET；interval 这两行也传 ORG），offer_shown 等三行写 `= yes`。 |
| 文字 | economic_title 选 nesnd_congress_ballot_procedure，ballot 选 nesnd_congress_text_named_ballot，passed 选 nesnd_congress_text_resolution，target_receipt 选 nesnd_congress.7.passed，rejected 选 nesnd_congress.7.rejected，proposer_veto、krakow_veto 选 nesnd_congress_target_veto_tt，signature_request 选 nesnd_congress.8.d，harmed 选 nesnd_congress_event_harmed_fallback。都是共用句式，_desc 写改组的实际后果，_ballot、_passed 转引所选句式（议题页 §9 谴责表）。 |
| 后续 | nesnd_congress_on_dissolve（nesnd_congress.txt）：scope:congress_dissolve_kind ?= flag:bloc_reform 且 scope:congress_dissolve_leader 存在时，在主导国下写五步；主导国空缺时只做普通解散。主导国按 nesnd_org_fill_chair 总是非附属国。只做本题时，族里只有这一个成员，「直接解散」以后再加。 |

五步写在 nesnd_congress_on_dissolve 的同一个 effect = { } 块里，按①到⑤逐行写：记变量、解散、新建、加入、加点数。效果按书写顺序执行，上一行解散、下一行新建即可。不拆脉冲，不列为待实机项，不再找原版先例。

| 步 | 效果 | 作用域 |
|---|---|---|
| ① 记变量 | 主导国 is_power_bloc_leader = yes 时：`power_bloc = { every_power_bloc_member = { limit = { NOT = { this = scope:congress_dissolve_leader } is_subject = no } set_variable = { name = nesnd_congress_rebloc value = 1 } } }`。再 every_in_list congress_dissolve_members（同样排除主导国和附属国）：已有该变量改 3，否则写 2。主导国只是别国集团的成员时，不记那个集团的成员。 | 主导国 → 原集团；临时名单 |
| ② 解散 | `if = { limit = { is_power_bloc_leader = yes } power_bloc = { destroy_power_bloc = yes } } else_if = { limit = { is_in_power_bloc = yes } leave_power_bloc = yes }`；不在集团时什么也不做。 | 主导国 → 集团 |
| ③ 新建 | `create_power_bloc = { name = nesnd_congress_bloc_name map_color = { R G B } identity = <身份键> principle = <原则键> }`。默认沿用开局「大陆体系」的 identity_military_treaty_organization 与 principle_defensive_cooperation_2，颜色用 { 30 60 170 }，实测后再调；身份只能在这里定。不写 member，附属国自动加入。 | 主导国 |
| ④ 加入 | `every_country = { limit = { has_variable = nesnd_congress_rebloc is_in_power_bloc = no } join_power_bloc = scope:congress_dissolve_leader if = { limit = { var:nesnd_congress_rebloc >= 2 } trigger_event = { id = nesnd_congress.<新号> } } }`；随后另一个 every_country 对所有带这个变量的国家 remove_variable，没加入的也删。 | 各国 |
| ⑤ 点数 | `power_bloc = { add_power_bloc_mandate = 3 }`（上限 3，写 4 也被截到 3）。 | 主导国 → 新集团 |

选择事件是 events/nesnd_congress.txt 的新号：026e4f1 现有最大号是 .11，新事件用 nesnd_congress.12，§12 的事件清单同时加上它。④里不延迟发出，事件内取新集团用 root.power_bloc（读不到⓪的作用域）。选项「留下」无效果且为 AI 默认（ai_chance 高），「退出」写 leave_power_bloc = yes。事件弹出时会场日志已结束，文字取组织名直接用名字键 je_nesnd_congress（§16 的回退）。盟主自己不 join，属国随宗主。

**写法细节。**
- 修正不是变量，不受「变量单层写入」关约束，所以④留在 nesnd_org_dissolve 里直接 remove_modifier。
- 界面状态在玩家国家上，组织层不认识窗口名：组织政策另提供契约 `nesnd_$ORG$_window_forget = yes`（大陆会议写在 E/nesnd_congress_window.txt，对 every_country 调 nesnd_cw_reset，再删 nesnd_cw_view、nesnd_cw_seen、nesnd_cw_opened_by_decision；nesnd_cw_reset 已按目录清各议题的 nesnd_cw_options_<议题>）。新组织在 §12 第一行补 on_dissolve、window_forget。
- core 自己的行写在 nesnd_org_dissolve 本体，不另建 forget；开局键用 `nesnd_$ORG$_established` 删。名单用 clear_variable_list／clear_global_variable_list，带期限的变量照样 remove_variable，deadline 调现有 nesnd_org_cancel_deadline。
- nesnd_congress_rebloc 属组织层，由钩子在④自己删，不进任何 forget。
- 删除一律写 $ORG$ 形式（如 nesnd_$ORG$_venue），本来没有组织段的键（如 nesnd_agenda_poland_migration_cooldown）照原名。键表按写入处的拼写登记；第 14 关只比写入，不查 forget 删没删全，forget 要对着键表逐行核。②退回后各层 forget 仍清空通道名单和申请名单。
- ②的找法：every_country 加 has_variable = nesnd_$ORG$_pending，会场日志另查一次；nesnd_org_flow_withdraw_pending 已在选案撤下时对两种持有者这样调用，只收 ORG。nesnd_org_close_application 在申请国根调用，只收 ORG。成员名单本身含附属国。
- 检查工具「核心层方向」的放行由实现解散的那一批改，现在没有。
- 解散后引擎仍会触发的入口：on_actions/nesnd_congress.txt 的 nesnd_congress_rebel_cleanup、record_revolution_play、uprising_ended、uprising_won 无条件写起义记录，各加 `trigger = { has_global_variable = nesnd_congress_established }`（record_revolution_play 已有 trigger，并进去；这个变量开局就有、解散才删，成立前的行为不变）；决议 nesnd_congress_voting_instructions 的 is_shown 只查 is_player，同样加这一条。其余订阅、外交行动和挑战博弈靠已删的成员名单、主导席位、会钟号或 voting 自然失效。
- ②时会期已是 recess，nesnd_org_flow_withdraw_pending 末尾的 recess 分支要求 phase = voting，不会触发选案或会钟。
- 措施日志和会场日志共用一个解散结局，它的 effect_header 是 nesnd_$ORG$_dissolved_header（conclude_journal_entry 按它选），header 可用同一键，conclusion_desc 用 nesnd_$ORG$_dissolved_desc，color 取 "blue_negative"。结局块写 `trigger = { always = no }`（不自然触发）、header、effect_header、conclusion_desc 和 color（可见结局要 color，见 journal-display）。解散通知照 common/messages/nesnd_congress.txt 的 nesnd_congress_returned 写一项，文字键为 notification_nesnd_congress_dissolved_name、_desc、_tooltip，发给全部成员，含附属国。
- 本节行号依副本 026e4f1；行号漂移时以定义名为准。检查工具不按固定族名单核对，新族不必登记到工具。
