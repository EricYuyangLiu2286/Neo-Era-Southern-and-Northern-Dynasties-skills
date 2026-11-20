# 国际组织与大陆会议
何时读：改会期、表决、组织政策，或接入另一组织。不必读：只改其他日志或纯玩家文字。

## 1　从哪里读
目录相对 MOD 根。效果、触发器、数值在 common 的 scripted_effects、scripted_triggers、script_values。新增议题见[接口与实例](international-org-agenda.md)（§5–11）；当前清单见 §13。和平令与集体防御尚未实现。

## 2　文件归哪层
窗口 → 显示／入口 → 调度 → 会期或表决 → 登记 → 议题 → 发出物。跨层写变量调用所属层。

| 层 | 文件、代表定义 | 主要职责与写入 |
|---|---|---|
| 组织 | nesnd_org_core：nesnd_org_init_members、arm_deadline、cancel_deadline；nesnd_congress、nesnd_congress_tuning | core 只调组织契约；管成员、主导席位、基金、缴款与全局 deadline。政策可调入口。 |
| 调度 | nesnd_org_flow：nesnd_org_flow_weekly、flow_settle_agenda；会场脉冲、事件、on_actions | 连接会期、表决、登记和组织，写起义及继承记录。 |
| 会期 | nesnd_org_session：nesnd_org_register_pending、select_general、archive_decision | 调登记、组织；写 pending_*、阶段、审议、剩余席位、结果档案和会钟。 |
| 表决 | nesnd_org_ballot：nesnd_org_issue_ballots、tally、clear_round_fields | 调登记、组织；写冻结票权、序号、签署、票数及 wait。与会期互不调用。 |
| 登记 | 三目录 nesnd_org_registry，组织数值 nesnd_congress_agenda_ai_adjust | 按上下文分发给叶、返回值或名单；使用 agenda_kind 等。 |
| 议题 | nesnd_agenda_<议题>、nesnd_agenda_family_<族>，如 nesnd_agenda_sanction_register | 查资格、发措施，交回临时载荷，管议题专有记录如 russian_no_serial。 |
| 发出物 | nesnd_org_measures：nesnd_org_issue_measure；journal_entries/nesnd_congress_measures | 在措施日志写 resolution、issuer、reason、期限与对象。 |
| 界面 | nesnd_congress_window：nesnd_cw_display_*、草稿效果；data_binding/nesnd_cw_display | 窗口、日志按钮、决议经显示接口读状态、经六入口改核心，自己写选择、草稿和缓存。 |

## 3　一届怎样走
会场周／月／年脉冲调用 nesnd_org_flow_weekly、monthly、yearly，传 ORG=congress；分别管推进、成立转介、年度收付开会。
nesnd_org_open_sitting、nesnd_org_flow_select_agenda、nesnd_org_flow_progress_sitting 管 recess → review → voting；按紧急事项、程序事项、重要问题、一般议案（urgent/procedure/important/general，1–4）办理。名单存案卷持有者：实质提案在提案国，入会或违约案在相关国家，名义案在会场。record_now 指回原案卷。
flow_settle_agenda 计票、记结果、执行、算关系、归档、发回执、调结果钩子，再推进。flow_deadline_reached、flow_withdraw_pending 办逾期和撤回。

## 4　从界面或事件发命令
六入口均为国家根，带 nesnd_org_ 前缀、收 ORG。

| 入口与所在文件 | 除 ORG 外的实参、调用前准备 | 返回或写入 |
|---|---|---|
| file（session） | KIND = flag:议题、TARGET = 国家（无对象用本国占位）、DEFEATED = yes/no；按需准备 scope:<组织>_war、_selected_state、_requested_years | scope:org_filed_<组织> 为 yes/no；成功入待议名单，按条件收费、发回执 |
| cast_vote（ballot） | CHOICE = 0 弃权、1 赞成、2 反对；提供 <组织>_serial 和 <组织>_voter，截止后只接受弃权 | 记录选择，以已冻结票权更新票数和 wait |
| answer_signature（ballot） | ANSWER = 1 同意、2 拒绝；签署国提供 <组织>_serial | 资格有效时写 signature_now |
| set_voting_mode（ballot） | MODE = 0 手动、1 自动弃权、2 自动赞成；玩家国家，无预存作用域 | 更新 auto_vote，刷新参与状态 |
| withdraw（flow） | 提案国，无其他参数或预存作用域 | 合规时撤下本国待议案、发回执 |
| support（session） | NUMBER = 本届有效一般候选的登记号，无预存作用域 | 记录 support 和 support_session；过期或锁定时保持原状 |

## 12　接入第二个组织
league 需改公用层和议题效果／触发器 0 处。下表每份组织文件均取其全部定义和引用，congress 换 league（含 je_ 和快照名），nesnd_cw_ 换 nesnd_league_window_。

| 在相同目录对照的文件 | 新组织提供的定义／接法 |
|---|---|
| common/scripted_effects/nesnd_congress | nesnd_league_{default_motion,fill_docket,fallback_chair,monthly_referrals,request_peace,snapshot_result_context,clear_voter_context,close_result_context}。政策覆盖列案、补位、转介和结果；地方剧情可用空效果。 |
| common/scripted_triggers/nesnd_congress | eligible、show_member_journal、parent_play_open、can_challenge、target_holds_chair，均带新组织前缀。 |
| common/script_values/nesnd_congress_tuning、nesnd_congress | 完整后缀见下，公共调用用 nesnd_$ORG$_<名字>。 |
| common/journal_entries/nesnd_congress、nesnd_congress_measures；common/on_actions/nesnd_congress | je_nesnd_league 会场与 je_nesnd_league_{sanctions,aid,demand,aid_economic,aid_civil} 五个措施日志、组织成立、到期、席位继承。原生 on_monthly_pulse、on_revolution_start/end、on_secession_start/end、on_diplo_play_start、on_diplo_play_war_start、on_diplomatic_play_started、on_state_owner_change、on_civil_war_won 用原名订阅。例如 on_monthly_pulse = { on_actions = { nesnd_league_start } }。订阅项只写名字；其效果调用带参公共接口时才传 ORG = league。 |
| events/nesnd_congress；common/messages、static_modifiers、scripted_progress_bars、named_colors 的 nesnd_congress* | 事件 nesnd_league.{1,2,4,5,6,7,8,9,11}；组织通知 ballot_annulled、returned、review_open，修正 request_cost、sanction、aid、aid_economic、aid_civil，秩序条 order_bar 和地图色 map_*。 |
| common/diplomatic_actions、diplomatic_plays、war_goal_types 中的 nesnd_congress | nesnd_league_apply、dp_nesnd_league_challenge、wg_nesnd_league_challenge。 |
| common/scripted_effects、scripted_triggers、script_values、scripted_guis、customizable_localization 的 nesnd_congress_window；common/scripted_buttons/nesnd_congress、decisions/nesnd_congress_voting | 新建 league 的显示、草稿、界面命令、日志按钮和打开窗口决议。 |
| gui/nesnd_congress_window.gui、gui/journal_entry_widgets/nesnd_congress_entry.gui、gui/scripted_widgets/nesnd_congress_window.txt；data_binding/nesnd_cw_display.txt | 注册新窗口及日志控件。data_binding/nesnd_league_window_display.txt 的宏名例如 nesnd_league_window_display_kind_now(Prefix)，GUI 调它时实参为 'nesnd_league_'（变量前缀）。 |
| common/customizable_localization/nesnd_org_registry；localization/{english,simp_chinese}/ 的 nesnd_congress、nesnd_congress_window 语言文件 | 另建 common/customizable_localization/nesnd_league_event_text.txt，九个 nesnd_league_agenda_<选择器>_text（后缀见 §8）；GetCustom 和 scope:league_kind 接本组织事件。双语提示从全 localization 取原键，含 nesnd_ui_*；共用议题名可复用。 |

计算值后缀：votes order_value dues_per_vote monthly_dues rebate_share aid_grant two_aid_costs levy_after_raise levy_after_lower dues_after_raise dues_after_lower monthly_dues_total relation_loss anticipated_votes motion_importance days_before_last_week signature_balance ai_balance agenda_ai_adjust。

调校值后缀：application_years challenge_army_threshold interval_years founding_months review_days vote_days wait_sessions ai_lane_limit extra_cost_years extra_cooldown_years extra_influence own_motion direct_benefit concession indirect_loss keeping_faith polish_position relation_factor leader_base leader_relation_factor protect_partner offer_national offer_peace offer_assistance retry_penalty vote_positive_low vote_positive_middle vote_positive_high vote_negative_low vote_negative_middle vote_negative_high sanction_term sanction_offer sanction_infamy_support sanction_poor_support sanction_cost sanction_threshold claim_radical_share migration_share claim_exchange_years claim_exchange_core claim_exchange_outer claim_exchange_polish_supporter claim_exchange_polish_opponent aid_parent_ally aid_parent_poor guarantee_years migration_cooldown_years starting_fund dues_base dues_increment dues_great_power_votes dues_other_votes dues_income_cap rebate_fraction levy_min levy_max aid_cost aid_grant_fraction aid_years aid_heavy_debt aid_low_sol aid_low_fund_vote levy_cut_surplus levy_raise_vote levy_raise_shortfall levy_lower_vote levy_lower_shortfall review_great_power relation_loss_1 relation_loss_2 relation_loss_3 cordial_vote_2 cordial_vote_3 interval_chair interval_pending interval_sanctions。

数值不收 ORG。组织评分与调用者放本组织数值文件。议题数值允许引用纯调校常量；基金、制裁、上次被拒的对象等状态先由 nesnd_org_bind_offer_history、nesnd_org_agenda_vote_context 和族触发器按 ORG 绑定。

## 13　检查
在技能根运行 `python -B tools/check/international_org_check.py "<MOD 根或导出的快照>"`。输出定义、层间调用、议题、分发四表及问题位置。查分发覆盖和实参、会期与表决的分支及互调、窗口名单和直接读写、组织名与国家、数值读状态、变量单层写、临时名与保存名、全本地化。全过退出 0。

## 14　引擎边界
查 [engine-facts](../lookup/engine-facts.md)。名单长度先确认名单存在，再用 name 和 value 比较。期限用字面量或已定义的数值；事件 duration 沿用字面天数。GUI 的列表控件、容器和布局按本体同类组合；GetVarTimeRemaining 的接收对象传 .MakeScope。临时与保存作用域不可同名，旗标与数字等不同类型不可直接比较。候选按议题取国家／战争／州。通知保留 cc_partner、cc_new_migrants、cc_result_yes、cc_result_no。
