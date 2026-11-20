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
| common/scripted_effects/nesnd_congress | nesnd_league_{default_motion,fill_docket,fallback_chair,monthly_referrals,request_peace,snapshot_result_context,clear_voter_context,close_result_context}。政策覆盖列案、补位、转介和结果。采用表决站队的组织另在外交政策文件提供 nesnd_league_side_record_kind，读取提案国保存的议题旗标。旧存档缺旗标时按本组织当时开放的议题恢复。 |
| common/scripted_triggers/nesnd_congress | eligible、show_member_journal、parent_play_open、can_challenge、target_holds_chair，均带新组织前缀。 |
| common/script_values/nesnd_congress_tuning、nesnd_congress | 后缀见下，调用用 nesnd_$ORG$_<名字>。 |
| common/journal_entries/nesnd_congress、nesnd_congress_measures；common/on_actions/nesnd_congress | je_nesnd_league 会场与 je_nesnd_league_{sanctions,aid,demand,aid_economic,aid_civil} 五个措施日志、组织成立、到期、席位继承。on_monthly_pulse、on_revolution_start/end、on_secession_start/end、on_diplo_play_start、on_diplo_play_war_start、on_diplomatic_play_started、on_state_owner_change、on_civil_war_won 用原名订阅。例如 on_monthly_pulse = { on_actions = { nesnd_league_start } }。订阅项只写名字；其效果调用带参公共接口时才传 ORG = league。 |
| events/nesnd_congress；common/messages、static_modifiers、scripted_progress_bars、named_colors 的 nesnd_congress* | 事件 nesnd_league.{1,2,4,5,6,7,8,9,11}；组织通知 ballot_annulled、returned、review_open、side_joined、collective_joined，修正 request_cost、sanction、aid、aid_economic、aid_civil、collective_defence，秩序条 order_bar 和地图色 map_*。 |
| common/diplomatic_actions、diplomatic_plays、war_goal_types 中的 nesnd_congress | nesnd_league_apply、dp_nesnd_league_challenge、wg_nesnd_league_challenge。 |
| common/scripted_effects、scripted_triggers、script_values、scripted_guis、customizable_localization 的 nesnd_congress_window；common/scripted_buttons/nesnd_congress、decisions/nesnd_congress_voting | 新建 league 的显示、草稿、界面命令、日志按钮和打开窗口决议。 |
| gui/nesnd_congress_window.gui、gui/journal_entry_widgets/nesnd_congress_entry.gui、gui/scripted_widgets/nesnd_congress_window.txt；data_binding/nesnd_cw_display.txt | 注册新窗口及日志控件。data_binding/nesnd_league_window_display.txt 的宏名例如 nesnd_league_window_display_kind_now(Prefix)，GUI 调它时实参为 'nesnd_league_'（变量前缀）。 |
| common/customizable_localization/nesnd_org_registry；localization/{english,simp_chinese}/ 的 nesnd_congress、nesnd_congress_window 语言文件 | 另建 common/customizable_localization/nesnd_league_event_text.txt，九个 nesnd_league_agenda_<选择器>_text（后缀见 §8）；GetCustom 和 scope:league_kind 接本组织事件。双语提示从全 localization 取原键，含 nesnd_ui_*；共用议题名可复用。 |

花括号逐项展开。

计算值：votes order_value dues_{per_vote,after_raise,after_lower} monthly_dues rebate_share aid_grant two_aid_costs levy_{after_raise,after_lower} monthly_dues_total relation_loss anticipated_votes motion_importance days_before_last_week signature_balance ai_balance agenda_ai_adjust side_{ai_adjust,weak_threshold,war_weight,debt_weight,weak_weight,regular_weight,abstain_chance} motion_abstain_{weight,chance} ballot_balance。

调校值：application_years challenge_army_threshold interval_{years,chair,pending,sanctions} founding_months review_{days,great_power} vote_{days,positive_low,positive_middle,positive_high,negative_low,negative_middle,negative_high} wait_sessions ai_lane_limit extra_{cost_years,cooldown_years,influence} own_motion direct_benefit concession indirect_loss keeping_faith polish_position relation_{factor,loss_1,loss_2,loss_3} leader_{base,relation_factor} protect_partner offer_{national,peace,assistance} retry_penalty sanction_{term,offer,infamy_support,poor_support,cost,threshold} claim_{radical_share,exchange_years,exchange_core,exchange_outer,exchange_polish_supporter,exchange_polish_opponent} migration_share aid_{parent_ally,parent_poor,cost,grant_fraction,years,heavy_debt,low_sol,low_fund_vote} guarantee_years migration_cooldown_years starting_fund dues_{base,increment,great_power_votes,other_votes,income_cap} rebate_fraction levy_{min,max,cut_surplus,raise_vote,raise_shortfall,lower_vote,lower_shortfall} cordial_{vote_2,vote_3} side_{taking_years,alliance,friendly,war_abstain,debt_abstain,weak_abstain,debt_threshold,weak_ratio} collective_{defence_years,offer,alliance,friendly,claim,war,hostile,weak_ratio} peace_order_{years,offer_threat,offer_weak,weak_ratio,vote_dispute,vote_peace,war_abstain}。

数值不收 ORG。组织评分与调用者放本组织数值文件。议题数值允许引用纯调校常量；基金、制裁、上次被拒的对象等状态先由 nesnd_org_bind_offer_history、nesnd_org_agenda_vote_context 和族触发器按 ORG 绑定。

## 13　检查
技能根： `python -B tools/check/international_org_check.py "<MOD 根或导出的快照>"`。输出定义、层间调用、议题、分发四表。核对分发及实参、层间边界、窗口名单、组织名、固定国家、数值取值、单层写入、作用域和本地化。全过退出 0。

## 14　引擎边界
查 [engine-facts](../lookup/engine-facts.md)。名单先判存在，再以 name/value 比长度。期限用字面量或已定义数值，事件 duration 写字面天数。GUI 控件遵循本体嵌套，GetVarTimeRemaining 接收 .MakeScope。临时名与保存名分开；旗标与数字不可直接比较。候选按议题取国家／战争／州。通知保留 cc_partner、cc_new_migrants、cc_result_yes、cc_result_no。
