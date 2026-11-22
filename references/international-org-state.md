# 国际组织持久状态键表
何时读：新增或删除组织状态、写组织的解散、核对某个键由谁写谁清。不必读：只改文字或数值。

共 188 行（188 个键，同一键的变量与修正各占一行）：组织 17、调度 11、会期 81、表决 25、议题 11、发出物 22、界面 20、外部 1。依据大陆会议开发副本 L1（解散与改组写进代码：dissolved 进调度层、dissolve_pending 进议题层、nesnd_congress_rebloc 进组织层，「待实现」一节撤销）。更早依据 O2（调度层加成员退出的 nesnd_$ORG$_left_recently、nesnd_$ORG$_exits_this_year）。更早依据 33f24cf（O1：删调度层 nesnd_$ORG$_order、议题层 nesnd_$ORG$_grievances，组织层加会场日志上的 nesnd_congress_order_wars）。更早依据 24bca3f（U1；与 c8225fb 相比：界面层加特殊议程的事务筛选 nesnd_cw_affair、事务名单 nesnd_cw_affair_topics 和会务类名单 nesnd_cw_group_4，nesnd_cw_begin_affair 写 step，catalogued 改由 nesnd_cw_open_catalogue 写）。

收录：组织文件（[国际组织](international-org.md) §2、§12 所列各层及会议的事件、on_actions、日志、按钮、决议）写下的国家变量、全局变量、变量名单、全局变量名单、日志变量、修正（add_modifier 与日志的 modifiers_while_active）和组织建立的日志；以及组织文件以外写入名字含 congress 或 $ORG$ 的键。不收局部变量、临时名单和作用域。键照源码写；只在 congress 文件写死的键写 congress 原名。

- 解散时只用：删除、移除修正、结束日志、随日志结束、退回（写明用哪个现有通知）、保留（写理由）。执行顺序见[解散与改组](international-org-lifecycle.md)。
- 新增状态必须同时加一行；写入方不止一个的全部列出。结构检查第 14 关逐键比对（缺行、多行、种类不符、写入不全、键的写法、解散用词）。
- 重生成骨架：技能根运行 `python -B tools/check/international_org_check.py "<副本>" --state-skeleton`，按层打印前三栏，后三栏留空。
- 会场日志（context = none）上不放带期限的变量：不倒数（[engine-facts](../lookup/engine-facts.md)「会场日志上的限时变量不倒数」）。计时放全局变量或成员国，结构检查第 19 关查。旧存档留在会场日志上的 clock、annual_clock、before_last_week 由 nesnd_org_drop_venue_timers 在周脉冲里移除。
- 装国家的名单要有清掉已灭亡国家的办法：已灭亡的国家连同自己的变量一起消失，不会自己移出。members 由 nesnd_org_flow_prune_members 每月清；uprisings、applications 用「只留存活国家」的重建（变量名单 nesnd_org_flow_keep_living_countries，全局名单 nesnd_org_keep_living_global_countries）；四条通道的待议名单每届选案时撤回无效案卷；relation_settled 随案卷清除，只查是否在名单里；side_yes、side_no 带期限，到期自清，逐项先查是否存活成员，不重建（重加会重新计时）；nesnd_cw_candidates 每次起草重建。
- 判断一个键「只读不写」要全 MOD 搜写入，不能只搜会议文件。nesnd_poland_sanctions_claim 写在 common/scripted_effects/nesnd_poland_civil.txt 第 128 行（波兰秘密网络被揭发时），R6 只查了会议文件，把它误记为没有写入。

## 组织层（nesnd_org_core、nesnd_org_text_payload、组织政策与开局）

| 键 | 种类 | 持有者 | 写入（文件：定义） | 平时何时清 | 解散时 |
|---|---|---|---|---|---|
| nesnd_$ORG$_applications | 全局变量名单 | — | nesnd_org_core：nesnd_org_register_application、nesnd_org_keep_living_global_countries | 入会、移除成员或入会案未通过时移出；每年复核申请前只留存活国家 | 退回（nesnd_org_close_application；无现有通知） |
| nesnd_$ORG$_breaches | 国家变量 | 违约国 | nesnd_org_core：nesnd_org_record_breach、nesnd_org_close_breach | 每结束一项违约减一，归零删（nesnd_org_close_breach） | 删除 |
| nesnd_$ORG$_chair | 全局变量 | — | nesnd_org_core：nesnd_org_fill_chair、nesnd_org_transfer_chair | 主导国失去资格时删后重选（nesnd_org_fill_chair） | 删除 |
| nesnd_$ORG$_collection_month | 全局变量 | — | nesnd_org_core：nesnd_org_collect_dues | 常驻，每月收费覆盖 | 删除 |
| nesnd_$ORG$_deadline | 全局变量（带期限） | — | nesnd_org_core：nesnd_org_arm_deadline | 到期；计票、重置或闭幕时删（nesnd_org_cancel_deadline） | 删除 |
| nesnd_$ORG$_fund | 全局变量 | — | nesnd_org_core：nesnd_org_fund_add、nesnd_org_fund_spend | 常驻 | 删除 |
| nesnd_$ORG$_last_close | 全局变量 | — | nesnd_org_core：nesnd_org_pay_rebate | 常驻，每年返还覆盖 | 删除 |
| nesnd_$ORG$_levy | 全局变量 | — | nesnd_org_core：nesnd_org_init_members、nesnd_org_change_levy | 常驻 | 删除 |
| nesnd_$ORG$_members | 全局变量名单 | — | nesnd_org_core：nesnd_org_init_members、nesnd_org_admit | 移除成员时移出 | 删除 |
| nesnd_$ORG$_motion_$INDEX$ | 日志变量 | 会场日志 | nesnd_org_text_payload：nesnd_org_seed_text_slot | 常驻，已有的槽不重写 | 随日志结束 |
| nesnd_congress_order_wars | 日志变量 | 会场日志 | nesnd_congress：nesnd_congress_count_wars | 常驻，战争开始、结束和年度结算时重算 | 随日志结束 |
| nesnd_congress_rebloc | 国家变量 | 改组时原集团成员和会议成员 | nesnd_congress：nesnd_congress_on_dissolve | 同一效果第④步加回后删 | 删除 |
| nesnd_$ORG$_paid | 国家变量 | 成员国 | nesnd_org_core：nesnd_org_succeed_seat、nesnd_org_open_account、nesnd_org_collect_dues、nesnd_org_pay_rebate | 每年返还归零；移除成员时删 | 删除 |
| nesnd_$ORG$_rebate_last | 国家变量 | 成员国 | nesnd_org_core：nesnd_org_open_account、nesnd_org_pay_rebate | 每年返还覆盖；移除成员时删 | 删除 |
| nesnd_$ORG$_rebate_total | 全局变量 | — | nesnd_org_core：nesnd_org_pay_rebate | 同一次返还算完即删 | 删除 |
| nesnd_$ORG$_started | 全局变量 | — | nesnd_org_core：nesnd_org_init_members | 常驻 | 删除 |
| nesnd_$ORG$_wait_years | 国家变量 | 合格的非成员国 | nesnd_org_core：nesnd_org_review_applications | 递交申请、入会、移除或不再合格时删 | 删除 |

## 调度层（nesnd_org_flow、会场日志、事件、on_actions）

| 键 | 种类 | 持有者 | 写入（文件：定义） | 平时何时清 | 解散时 |
|---|---|---|---|---|---|
| je_nesnd_congress | 日志 | 会场（context = none 的全局日志，没有持有国） | journal_entries/nesnd_congress：je_nesnd_congress（nesnd_congress_started 成立后由引擎按 possible 建立） | 不结束（无结局） | 结束日志 |
| nesnd_$ORG$_dissolved | 全局变量 | — | nesnd_org_flow：nesnd_org_flow_dissolve | 解散时写，不带期限，此后常驻 | 保留（理由：会场日志结局读它；成立检查读它，防止解散后重新成立） |
| nesnd_$ORG$_exits_this_year | 全局变量 | — | nesnd_org_flow：nesnd_org_flow_leave、nesnd_org_flow_yearly | 年度结算时删（nesnd_org_flow_yearly） | 删除 |
| nesnd_$ORG$_left_recently | 国家变量（带期限） | 退出的国家（连同随宗主国退出的附属国） | nesnd_org_flow：nesnd_org_flow_leave_one | 到期（五年） | 删除 |
| nesnd_$ORG$_parent_held_seat | 国家变量 | 起义国 | nesnd_org_flow：nesnd_org_flow_prune_members、nesnd_org_flow_record_uprising | 起义结束时删（nesnd_org_flow_finish_uprising） | 删除 |
| nesnd_$ORG$_succession_close | 国家变量 | 起义国 | nesnd_org_flow：nesnd_org_flow_prune_members | 起义结束时删 | 删除 |
| nesnd_$ORG$_succession_paid | 国家变量 | 起义国 | nesnd_org_flow：nesnd_org_flow_prune_members | 起义结束时删 | 删除 |
| nesnd_$ORG$_uprising_kind | 国家变量 | 起义国 | nesnd_org_flow：nesnd_org_flow_record_uprising | 起义结束时删 | 删除 |
| nesnd_$ORG$_uprising_parent | 国家变量 | 起义国 | nesnd_org_flow：nesnd_org_flow_record_uprising | 起义结束时删 | 删除 |
| nesnd_$ORG$_uprisings | 变量名单 | 起义所出的母国 | nesnd_org_flow：nesnd_org_flow_record_uprising、nesnd_org_flow_keep_living_countries | 起义结束时移出；会场周脉冲和内战胜方处理末尾只留存活国家（起义国不经引擎内战回调就灭亡时，它自己移不出去） | 删除 |
| nesnd_congress_venue | 全局变量 | — | journal_entries/nesnd_congress：je_nesnd_congress | 常驻 | 删除 |

## 会期层（nesnd_org_session）

| 键 | 种类 | 持有者 | 写入（文件：定义） | 平时何时清 | 解散时 |
|---|---|---|---|---|---|
| nesnd_$ORG$_sitting_start_age | 全局变量 | — | nesnd_org_session_minutes：nesnd_org_begin_minutes | 开会时记会场日龄，休会即删 | 删除 |
| nesnd_$ORG$_minutes | 全局变量名单 | — | nesnd_org_session_minutes：nesnd_org_copy_minute | 下一届开会时清空 | 删除 |
| nesnd_$ORG$_kind_minutes_$LANE$ | 全局变量 | — | nesnd_org_session_minutes：nesnd_org_copy_minute | 每通道每届至多一项，下一届开会时清除 | 删除 |
| nesnd_$ORG$_result_minutes_$LANE$ | 全局变量 | — | nesnd_org_session_minutes：nesnd_org_copy_minute | 每通道每届至多一项，下一届开会时清除 | 删除 |
| nesnd_$ORG$_signature_minutes_$LANE$ | 全局变量 | — | nesnd_org_session_minutes：nesnd_org_copy_minute | 每通道每届至多一项，下一届开会时清除 | 删除 |
| nesnd_$ORG$_proposer_minutes_$LANE$ | 全局变量 | — | nesnd_org_session_minutes：nesnd_org_copy_minute | 每通道每届至多一项，下一届开会时清除 | 删除 |
| nesnd_$ORG$_target_minutes_$LANE$ | 全局变量 | — | nesnd_org_session_minutes：nesnd_org_copy_minute | 每通道每届至多一项，下一届开会时清除 | 删除 |
| nesnd_$ORG$_state_minutes_$LANE$ | 全局变量 | — | nesnd_org_session_minutes：nesnd_org_copy_minute | 每通道每届至多一项，下一届开会时清除 | 删除 |
| nesnd_$ORG$_years_minutes_$LANE$ | 全局变量 | — | nesnd_org_session_minutes：nesnd_org_copy_minute | 每通道每届至多一项，下一届开会时清除 | 删除 |
| nesnd_$ORG$_migrants_minutes_$LANE$ | 全局变量 | — | nesnd_org_session_minutes：nesnd_org_copy_minute | 每通道每届至多一项，下一届开会时清除 | 删除 |
| nesnd_$ORG$_$LANE$_pending | 全局变量名单 | — | nesnd_org_session：nesnd_org_return_to_lane | LANE 取四条通道；逾期退回时重排，办理或撤回时移出 | 退回（同下四行） |
| nesnd_$ORG$_ai_review_month | 全局变量 | — | nesnd_org_session：nesnd_org_open_sitting | 常驻，每届开会覆盖 | 删除 |
| nesnd_$ORG$_annual_clock | 全局变量（带期限） | — | nesnd_org_session：nesnd_org_advance_calendar | 到期；改会期间隔时删 | 删除 |
| nesnd_$ORG$_annual_year | 全局变量 | — | nesnd_org_session：nesnd_org_reset_session、nesnd_org_advance_calendar、nesnd_org_set_interval | 常驻 | 删除 |
| nesnd_$ORG$_attacker_last | 全局变量 | — | nesnd_org_session：nesnd_org_archive_current | 下一案归档前删（nesnd_org_clear_recent_seat）后覆盖 | 删除 |
| nesnd_$ORG$_attacker_now | 全局变量 | — | nesnd_org_session：nesnd_org_open_lane | 本案办完时删（nesnd_org_clear_current_seat） | 删除 |
| nesnd_$ORG$_before_last_week | 全局变量（带期限） | — | nesnd_org_session：nesnd_org_open_lane | 本案截止前一周到期；休会时删（nesnd_org_recess） | 删除 |
| nesnd_$ORG$_best_support | 国家变量 | 参加审议的 AI 成员国 | nesnd_org_session：nesnd_org_review_ai_candidate、nesnd_org_score_candidates | 每届选案时删（nesnd_org_select_general） | 删除 |
| nesnd_$ORG$_clock | 全局变量（带期限） | — | nesnd_org_session：nesnd_org_set_deadline、nesnd_org_advance_after_item | 到期；休会时删（nesnd_org_recess） | 删除 |
| nesnd_$ORG$_clock_serial | 全局变量 | — | nesnd_org_session：nesnd_org_reset_session、nesnd_org_set_deadline | 常驻 | 删除 |
| nesnd_$ORG$_cost_last | 全局变量 | — | nesnd_org_session：nesnd_org_archive_current | 下一案归档前删（nesnd_org_clear_recent_seat）后覆盖 | 删除 |
| nesnd_$ORG$_cost_now | 全局变量 | — | nesnd_org_session：nesnd_org_open_lane | 本案办完时删（nesnd_org_clear_current_seat） | 删除 |
| nesnd_$ORG$_decisions | 全局变量 | — | nesnd_org_session：nesnd_org_count_decision、nesnd_org_archive_decision、nesnd_org_open_sitting、nesnd_org_begin_voting | 每届开会、开始表决时归零 | 删除 |
| nesnd_$ORG$_defeated_now | 全局变量 | — | nesnd_org_session：nesnd_org_open_lane | 本案办完时删（nesnd_org_clear_current_seat） | 删除 |
| nesnd_$ORG$_display_clock | 国家变量（带期限） | 全体现任成员国（nesnd_$ORG$_members） | nesnd_org_session：nesnd_org_set_deadline、nesnd_org_advance_after_item | 到期；休会时从全体成员删（nesnd_org_recess）；离会不删 | 删除 |
| nesnd_$ORG$_foundation_due | 全局变量 | — | nesnd_org_session：nesnd_org_reset_session | 首届开会时删 | 删除 |
| nesnd_$ORG$_general_pending | 全局变量名单 | — | nesnd_org_session：nesnd_org_list_pending | 办理或撤回时移出 | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_harmed_last | 全局变量 | — | nesnd_org_session：nesnd_org_archive_current | 下一案归档前删（nesnd_org_clear_recent_seat）后覆盖 | 删除 |
| nesnd_$ORG$_harmed_now | 全局变量 | — | nesnd_org_session：nesnd_org_open_lane | 本案办完时删（nesnd_org_clear_current_seat） | 删除 |
| nesnd_$ORG$_important_pending | 全局变量名单 | — | nesnd_org_session：nesnd_org_list_pending | 办理或撤回时移出 | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_interval | 全局变量 | — | nesnd_org_session：nesnd_org_reset_session、nesnd_org_set_interval | 常驻 | 删除 |
| nesnd_$ORG$_kind_last | 全局变量 | — | nesnd_org_session：nesnd_org_archive_current | 下一案归档前删（nesnd_org_clear_recent_seat）后覆盖 | 删除 |
| nesnd_$ORG$_kind_now | 全局变量 | — | nesnd_org_session：nesnd_org_open_lane | 本案办完时删（nesnd_org_clear_current_seat） | 删除 |
| nesnd_$ORG$_lane | 全局变量 | — | nesnd_org_session：nesnd_org_recess、nesnd_org_reset_session、nesnd_org_open_sitting、nesnd_org_open_lane | 常驻，闭幕归零 | 删除 |
| nesnd_$ORG$_last_rate | 全局变量 | — | nesnd_org_session：nesnd_org_recess | 常驻，每届闭幕覆盖 | 删除 |
| nesnd_$ORG$_last_regular_year | 全局变量 | — | nesnd_org_session：nesnd_org_open_sitting、nesnd_org_set_interval | 常驻 | 删除 |
| nesnd_$ORG$_migrants_last | 全局变量 | — | nesnd_org_session：nesnd_org_archive_decision | 下一案归档前删（nesnd_org_clear_recent_seat）后覆盖 | 删除 |
| nesnd_$ORG$_migrants_now | 全局变量 | — | nesnd_org_session：nesnd_org_archive_decision | 本案办完时删（nesnd_org_clear_current_seat） | 删除 |
| nesnd_$ORG$_no_last | 全局变量 | — | nesnd_org_session：nesnd_org_archive_decision、nesnd_org_archive_timeout | 下一案归档前删（nesnd_org_clear_recent_seat）后覆盖 | 删除 |
| nesnd_$ORG$_nominal_proposer_last | 全局变量 | — | nesnd_org_session：nesnd_org_archive_current | 下一案归档前删（nesnd_org_clear_recent_seat）后覆盖 | 删除 |
| nesnd_$ORG$_nominal_proposer_now | 全局变量 | — | nesnd_org_session：nesnd_org_open_lane | 本案办完时删（nesnd_org_clear_current_seat） | 删除 |
| nesnd_$ORG$_passed | 全局变量 | — | nesnd_org_session：nesnd_org_count_decision、nesnd_org_archive_decision、nesnd_org_open_sitting、nesnd_org_begin_voting | 每届开会、开始表决时归零 | 删除 |
| nesnd_$ORG$_pending | 国家或日志变量 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_register_pending | 结算、撤回或持有者起义时删（nesnd_org_clear_petition） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_pending_attacker | 国家或日志变量 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_register_pending | 结算、撤回或持有者起义时删（nesnd_org_clear_petition） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_pending_cost | 国家或日志变量 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_register_pending | 结算、撤回或持有者起义时删（nesnd_org_clear_petition） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_pending_defeated | 国家或日志变量 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_register_pending | 结算、撤回或持有者起义时删（nesnd_org_clear_petition） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_pending_harmed | 国家或日志变量 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_register_pending | 结算、撤回或持有者起义时删（nesnd_org_clear_petition） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_pending_kind | 国家或日志变量 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_register_pending | 结算、撤回或持有者起义时删（nesnd_org_clear_petition） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_pending_lane | 国家或日志变量 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_register_pending | 结算、撤回或持有者起义时删（nesnd_org_clear_petition） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_pending_nominal_proposer | 国家或日志变量 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_register_pending、nesnd_org_mark_nominal_petition | 结算、撤回或持有者起义时删（nesnd_org_clear_petition） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_pending_order | 国家或日志变量 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_register_pending | 结算、撤回或持有者起义时删（nesnd_org_clear_petition） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_pending_proposer | 国家或日志变量 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_register_pending | 结算、撤回或持有者起义时删（nesnd_org_clear_petition） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_pending_requires_signature | 国家或日志变量 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_register_pending | 结算、撤回或持有者起义时删（nesnd_org_clear_petition） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_pending_score | 国家或日志变量 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_score_candidates | 每届选案时删；案卷清除时删 | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_pending_state | 国家或日志变量 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_register_pending | 结算、撤回或持有者起义时删（nesnd_org_clear_petition） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_pending_target | 国家或日志变量 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_register_pending | 结算、撤回或持有者起义时删（nesnd_org_clear_petition） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_pending_threshold | 国家或日志变量 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_register_pending | 结算、撤回或持有者起义时删（nesnd_org_clear_petition） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_pending_wait | 国家或日志变量 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_register_pending、nesnd_org_select_lane、nesnd_org_select_general、nesnd_org_reset_petition_wait | 结算、撤回或持有者起义时删（nesnd_org_clear_petition） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_pending_war | 国家或日志变量 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_register_pending | 结算、撤回或持有者起义时删（nesnd_org_clear_petition） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_pending_years | 国家或日志变量 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_register_pending | 结算、撤回或持有者起义时删（nesnd_org_clear_petition） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_phase | 全局变量 | — | nesnd_org_session：nesnd_org_recess、nesnd_org_reset_session、nesnd_org_open_sitting、nesnd_org_begin_voting | 常驻 | 删除 |
| nesnd_$ORG$_procedure_pending | 全局变量名单 | — | nesnd_org_session：nesnd_org_list_pending | 办理或撤回时移出 | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_proposer_last | 全局变量 | — | nesnd_org_session：nesnd_org_archive_current | 下一案归档前删（nesnd_org_clear_recent_seat）后覆盖 | 删除 |
| nesnd_$ORG$_proposer_now | 全局变量 | — | nesnd_org_session：nesnd_org_open_lane | 本案办完时删（nesnd_org_clear_current_seat） | 删除 |
| nesnd_$ORG$_record_now | 全局变量 | — | nesnd_org_session：nesnd_org_open_lane | 本案办完时删（nesnd_org_release_current_record） | 删除 |
| nesnd_$ORG$_registration | 全局变量 | — | nesnd_org_session：nesnd_org_register_pending、nesnd_org_reset_session | 常驻 | 删除 |
| nesnd_$ORG$_relation_settled | 变量名单 | 案卷持有者（提案国、入会／违约国或会场日志） | nesnd_org_session：nesnd_org_charge_nonsupport | 案卷清除时清空（nesnd_org_clear_petition） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_remaining | 全局变量 | — | nesnd_org_session：nesnd_org_recess、nesnd_org_reset_session、nesnd_org_select_lane、nesnd_org_forget_selection、nesnd_org_select_general、nesnd_org_advance_after_item | 常驻，闭幕归零 | 删除 |
| nesnd_$ORG$_request_cooldown | 国家变量（带期限） | 递案国 | nesnd_org_session：nesnd_org_file | 到期 | 删除 |
| nesnd_$ORG$_request_cost | 修正（add_modifier，带期限） | 递案国 | nesnd_org_session：nesnd_org_file | 到期 | 移除修正 |
| nesnd_$ORG$_requires_signature_last | 全局变量 | — | nesnd_org_session：nesnd_org_archive_current | 下一案归档前删（nesnd_org_clear_recent_seat）后覆盖 | 删除 |
| nesnd_$ORG$_requires_signature_now | 全局变量 | — | nesnd_org_session：nesnd_org_open_lane | 本案办完时删（nesnd_org_clear_current_seat） | 删除 |
| nesnd_$ORG$_result_last | 全局变量 | — | nesnd_org_session：nesnd_org_archive_decision、nesnd_org_archive_timeout | 下一案归档前删（nesnd_org_clear_recent_seat）后覆盖 | 删除 |
| nesnd_$ORG$_result_now | 全局变量 | — | nesnd_org_session：nesnd_org_archive_decision | 本案办完时删（nesnd_org_clear_current_seat） | 删除 |
| nesnd_$ORG$_selected_$LANE$ | 全局变量 | — | nesnd_org_session：nesnd_org_select_lane | 开始办理或撤下时删（nesnd_org_open_lane、nesnd_org_forget_selection） | 删除 |
| nesnd_$ORG$_selected_general | 全局变量 | — | nesnd_org_session：nesnd_org_score_candidates、nesnd_org_select_general | 开始办理或撤下时删 | 删除 |
| nesnd_$ORG$_signature_last | 全局变量 | — | nesnd_org_session：nesnd_org_archive_decision | 下一案归档前删（nesnd_org_clear_recent_seat）后覆盖 | 删除 |
| nesnd_$ORG$_state_last | 全局变量 | — | nesnd_org_session：nesnd_org_archive_current | 下一案归档前删（nesnd_org_clear_recent_seat）后覆盖 | 删除 |
| nesnd_$ORG$_state_now | 全局变量 | — | nesnd_org_session：nesnd_org_open_lane | 本案办完时删（nesnd_org_clear_current_seat） | 删除 |
| nesnd_$ORG$_support | 国家变量 | 成员国 | nesnd_org_session：nesnd_org_review_ai_candidate、nesnd_org_score_candidates、nesnd_org_support | 每届选案时删 | 删除 |
| nesnd_$ORG$_support_session | 国家变量 | 成员国 | nesnd_org_session：nesnd_org_support | 每届选案时删 | 删除 |
| nesnd_$ORG$_target_last | 全局变量 | — | nesnd_org_session：nesnd_org_archive_current | 下一案归档前删（nesnd_org_clear_recent_seat）后覆盖 | 删除 |
| nesnd_$ORG$_target_now | 全局变量 | — | nesnd_org_session：nesnd_org_open_lane | 本案办完时删（nesnd_org_clear_current_seat） | 删除 |
| nesnd_$ORG$_threshold_last | 全局变量 | — | nesnd_org_session：nesnd_org_archive_current | 下一案归档前删（nesnd_org_clear_recent_seat）后覆盖 | 删除 |
| nesnd_$ORG$_threshold_now | 全局变量 | — | nesnd_org_session：nesnd_org_open_lane | 本案办完时删（nesnd_org_clear_current_seat） | 删除 |
| nesnd_$ORG$_urgent_pending | 全局变量名单 | — | nesnd_org_session：nesnd_org_list_pending | 办理或撤回时移出（nesnd_org_unlist_pending） | 退回（随案卷：nesnd_org_flow_withdraw_pending 发撤回回执） |
| nesnd_$ORG$_war_last | 全局变量 | — | nesnd_org_session：nesnd_org_archive_current | 下一案归档前删（nesnd_org_clear_recent_seat）后覆盖 | 删除 |
| nesnd_$ORG$_war_now | 全局变量 | — | nesnd_org_session：nesnd_org_open_lane | 本案办完时删（nesnd_org_clear_current_seat） | 删除 |
| nesnd_$ORG$_years_last | 全局变量 | — | nesnd_org_session：nesnd_org_archive_current | 下一案归档前删（nesnd_org_clear_recent_seat）后覆盖 | 删除 |
| nesnd_$ORG$_years_now | 全局变量 | — | nesnd_org_session：nesnd_org_open_lane | 本案办完时删（nesnd_org_clear_current_seat） | 删除 |
| nesnd_$ORG$_yes_last | 全局变量 | — | nesnd_org_session：nesnd_org_archive_decision、nesnd_org_archive_timeout | 下一案归档前删（nesnd_org_clear_recent_seat）后覆盖 | 删除 |

## 表决层（nesnd_org_ballot）

| 键 | 种类 | 持有者 | 写入（文件：定义） | 平时何时清 | 解散时 |
|---|---|---|---|---|---|
| nesnd_$ORG$_ai_balance | 国家变量 | AI 投票国或签署国 | nesnd_org_ballot：nesnd_org_store_ai_balance | 常驻，下次发票覆盖 | 删除 |
| nesnd_$ORG$_auto_vote | 国家变量 | 玩家国家 | nesnd_org_ballot：nesnd_org_set_voting_mode | 改回手动时删 | 删除 |
| nesnd_$ORG$_ballot | 国家变量 | 领票的成员国 | nesnd_org_ballot：nesnd_org_issue_ballots | 常驻至下一轮；作废或继承时删（nesnd_org_clear_paper） | 删除 |
| nesnd_$ORG$_ballot_known_vacancy | 全局变量 | — | nesnd_org_ballot：nesnd_org_observe_ballot_chair | 计票、重置或主导国恢复时删 | 删除 |
| nesnd_$ORG$_delegate | 国家变量 | 由宗主代投的附属国 | nesnd_org_ballot：nesnd_org_issue_ballots | 常驻至下一轮；离开时删（nesnd_org_release_departing_voter） | 删除 |
| nesnd_$ORG$_delegated_round | 国家变量 | 由宗主代投的附属国 | nesnd_org_ballot：nesnd_org_issue_ballots | 同上 | 删除 |
| nesnd_$ORG$_delegations_round | 全局变量 | — | nesnd_org_ballot：nesnd_org_issue_ballots | 常驻 | 删除 |
| nesnd_$ORG$_instruction_round | 国家变量 | 设自动投票的玩家国家 | nesnd_org_ballot：nesnd_org_issue_ballots | 离开时删 | 删除 |
| nesnd_$ORG$_no_now | 全局变量 | — | nesnd_org_ballot：nesnd_org_issue_ballots、nesnd_org_check_ballot_chair、nesnd_org_cast_vote、nesnd_org_tally、nesnd_org_release_departing_voter | 常驻，下一轮发票归零 | 删除 |
| nesnd_$ORG$_result | 国家变量 | 提案国 | nesnd_org_ballot：nesnd_org_execution_failed、nesnd_org_apply_verdict、nesnd_org_note_withdrawal | 常驻，下一案覆盖 | 删除 |
| nesnd_$ORG$_revote_month | 全局变量 | — | nesnd_org_ballot：nesnd_org_check_ballot_chair | 计票、重开或重置时删 | 删除 |
| nesnd_$ORG$_serial | 全局变量 | — | nesnd_org_ballot：nesnd_org_issue_ballots、nesnd_org_start_ballot_serial | 常驻 | 删除 |
| nesnd_$ORG$_serial_now | 全局变量 | — | nesnd_org_ballot：nesnd_org_issue_ballots | 本案办完时删（nesnd_org_clear_round_fields） | 删除 |
| nesnd_$ORG$_side_kind | 国家变量（带期限） | 提案国 | nesnd_org_ballot：nesnd_org_record_side_ballot | 到期（默认五年）；新案替换 | 删除 |
| nesnd_$ORG$_side_no | 变量名单（带期限） | 提案国 | nesnd_org_ballot：nesnd_org_record_side_ballot | 到期；新案清空 | 删除 |
| nesnd_$ORG$_side_serial | 国家变量（带期限） | 提案国 | nesnd_org_ballot：nesnd_org_record_side_ballot | 到期；新案替换 | 删除 |
| nesnd_$ORG$_side_target | 国家变量（带期限） | 提案国 | nesnd_org_ballot：nesnd_org_record_side_ballot | 到期；新案替换 | 删除 |
| nesnd_$ORG$_side_yes | 变量名单（带期限） | 提案国 | nesnd_org_ballot：nesnd_org_record_side_ballot | 到期；新案清空 | 删除 |
| nesnd_$ORG$_signature_now | 全局变量 | — | nesnd_org_ballot：nesnd_org_issue_ballots、nesnd_org_answer_signature | 发票、作废或本案办完时删 | 删除 |
| nesnd_$ORG$_vote_choice | 国家变量 | 投票国 | nesnd_org_ballot：nesnd_org_cast_vote | 常驻至下一轮；作废或继承时删 | 删除 |
| nesnd_$ORG$_vote_weight | 国家变量 | 领票的成员国 | nesnd_org_ballot：nesnd_org_issue_ballots | 常驻，下一轮覆盖；继承时删（nesnd_org_clear_inherited_ballot） | 删除 |
| nesnd_$ORG$_voted | 国家变量 | 投票国 | nesnd_org_ballot：nesnd_org_cast_vote | 常驻至下一轮；作废或继承时删 | 删除 |
| nesnd_$ORG$_voting | 全局变量 | — | nesnd_org_ballot：nesnd_org_issue_ballots | 计票、作废或重置时删 | 删除 |
| nesnd_$ORG$_wait | 全局变量 | — | nesnd_org_ballot：nesnd_org_issue_ballots、nesnd_org_check_ballot_chair、nesnd_org_cast_vote、nesnd_org_release_departing_voter | 重置时删（nesnd_org_reset_ballot） | 删除 |
| nesnd_$ORG$_yes_now | 全局变量 | — | nesnd_org_ballot：nesnd_org_issue_ballots、nesnd_org_check_ballot_chair、nesnd_org_cast_vote、nesnd_org_tally、nesnd_org_release_departing_voter | 常驻，下一轮发票归零 | 删除 |

## 议题层（nesnd_agenda_*）

| 键 | 种类 | 持有者 | 写入（文件：定义） | 平时何时清 | 解散时 |
|---|---|---|---|---|---|
| nesnd_agenda_poland_migration_cooldown | 国家变量（带期限） | 权利交换案的提案国；移民案的对象国 | nesnd_agenda_claim_exchange：nesnd_agenda_claim_exchange_enact；nesnd_agenda_poland_migration：nesnd_agenda_poland_migration_enact | 到期 | 删除 |
| nesnd_$ORG$_collective_defence | 国家变量（带期限） | 受保护的成员国 | nesnd_agenda_collective_defence：nesnd_agenda_collective_defence_enact | 到期 | 删除 |
| nesnd_$ORG$_collective_defence | 修正（add_modifier，带期限） | 受保护的成员国 | nesnd_agenda_collective_defence：nesnd_agenda_collective_defence_enact | 到期 | 移除修正 |
| nesnd_$ORG$_dissolve_pending | 全局变量 | — | nesnd_agenda_family_dissolution：nesnd_agenda_family_dissolution_enact、nesnd_agenda_family_dissolution_clear_pending | 常驻至解散 | 删除 |
| nesnd_$ORG$_last_rejected_kind | 国家变量（带期限） | 议案被否决的提案国 | nesnd_agenda_family_bilateral：nesnd_agenda_family_bilateral_after_result | 到期（五年） | 删除 |
| nesnd_$ORG$_last_rejected_partner | 国家变量（带期限） | 议案被否决的提案国 | nesnd_agenda_family_bilateral：nesnd_agenda_family_bilateral_after_result | 到期（五年） | 删除 |
| nesnd_$ORG$_peace_order_active | 全局变量（带期限） | — | nesnd_agenda_peace_order：nesnd_agenda_peace_order_enact | 到期 | 删除 |
| nesnd_$ORG$_russian_no_serial | 国家变量 | 俄国（投反对票时） | nesnd_agenda_poland_guarantee：nesnd_agenda_poland_guarantee_note_opposition；nesnd_agenda_poland_land：nesnd_agenda_poland_land_note_opposition；nesnd_agenda_poland_migration：nesnd_agenda_poland_migration_note_opposition | 波兰案结算时删（nesnd_agenda_family_polish_result_clear_mark） | 删除 |
| nesnd_poland_$ORG$_rising_mandate | 国家变量（带期限） | 克拉科夫（KRA） | nesnd_agenda_family_polish_result：nesnd_agenda_family_polish_result_after_result；nesnd_agenda_poland_sanction：nesnd_agenda_poland_sanction_after_result | 到期；波兰议会起事时删（nesnd_poland_diet：nesnd_poland_begin_rising） | 保留（已发生的历史记录：波兰议会 nesnd_poland_diet 读取并自行清除） |
| nesnd_poland_vetoed_agenda | 国家变量 | 俄国 | nesnd_agenda_family_polish_result：nesnd_agenda_family_polish_result_after_result | 常驻 | 保留（已发生的历史记录：ce_tsar_gendarme_of_europe 按钮读取） |
| nesnd_poland_withdrawn_claims | 变量名单（带期限） | 权利交换案的对象国 | nesnd_agenda_claim_exchange：nesnd_agenda_claim_exchange_enact | 到期 | 保留（已发生的历史记录：ce_poland_scripted_buttons 读取） |

## 发出物层（nesnd_org_measures、措施日志）

| 键 | 种类 | 持有者 | 写入（文件：定义） | 平时何时清 | 解散时 |
|---|---|---|---|---|---|
| je_nesnd_$ORG$_aid | 日志 | 受援国 | nesnd_org_measures：nesnd_org_issue_measure | 到期 | 结束日志 |
| je_nesnd_$ORG$_aid_civil | 日志 | 受援国 | nesnd_org_measures：nesnd_org_issue_measure | 到期 | 结束日志 |
| je_nesnd_$ORG$_aid_economic | 日志 | 受援国 | nesnd_org_measures：nesnd_org_issue_measure | 到期 | 结束日志 |
| je_nesnd_$ORG$_demand | 日志 | 停战要求的双方 | nesnd_org_measures：nesnd_org_issue_demand | 到期或履约、违约结局 | 结束日志 |
| je_nesnd_$ORG$_sanctions | 日志 | 被制裁国 | nesnd_org_measures：nesnd_org_issue_measure | 到期（due_age） | 结束日志 |
| nesnd_congress_aid | 修正（je_nesnd_congress_aid 的 modifiers_while_active） | 受援国 | journal_entries/nesnd_congress_measures：je_nesnd_congress_aid | 日志结束 | 随日志结束 |
| nesnd_congress_aid_civil | 修正（je_nesnd_congress_aid_civil 的 modifiers_while_active） | 受援国 | journal_entries/nesnd_congress_measures：je_nesnd_congress_aid_civil | 日志结束 | 随日志结束 |
| nesnd_congress_aid_economic | 修正（je_nesnd_congress_aid_economic 的 modifiers_while_active） | 受援国 | journal_entries/nesnd_congress_measures：je_nesnd_congress_aid_economic | 日志结束 | 随日志结束 |
| nesnd_$ORG$_defender | 日志变量 | 停战要求日志 | nesnd_org_measures：nesnd_org_issue_demand | 日志结束 | 随日志结束 |
| nesnd_$ORG$_due_age | 日志变量 | 措施日志 | nesnd_org_measures：nesnd_org_set_term | 日志结束 | 随日志结束 |
| nesnd_$ORG$_initiator | 日志变量 | 停战要求日志 | nesnd_org_measures：nesnd_org_issue_demand | 日志结束 | 随日志结束 |
| nesnd_$ORG$_issuer | 日志变量 | 措施日志 | nesnd_org_measures：nesnd_org_set_term | 日志结束 | 随日志结束 |
| nesnd_$ORG$_last_mandate | 全局变量 | — | nesnd_org_measures：nesnd_org_conclude_demand | 常驻，下一次结案覆盖 | 删除 |
| nesnd_$ORG$_last_responsible | 全局变量 | — | nesnd_org_measures：nesnd_org_conclude_demand | 常驻，下一次结案覆盖 | 删除 |
| nesnd_$ORG$_last_verdict | 全局变量 | — | nesnd_org_measures：nesnd_org_conclude_demand | 常驻，下一次结案覆盖 | 删除 |
| nesnd_$ORG$_other | 日志变量 | 停战要求日志 | nesnd_org_measures：nesnd_org_issue_demand | 日志结束 | 随日志结束 |
| nesnd_$ORG$_reason | 日志变量 | 措施日志 | nesnd_org_measures：nesnd_org_set_term | 日志结束 | 随日志结束 |
| nesnd_$ORG$_resolution | 日志变量 | 措施日志（制裁、三种援助、停战要求） | nesnd_org_measures：nesnd_org_set_term | 日志结束 | 随日志结束 |
| nesnd_congress_sanction | 修正（je_nesnd_congress_sanctions 的 modifiers_while_active） | 被制裁国 | journal_entries/nesnd_congress_measures：je_nesnd_congress_sanctions | 日志结束 | 随日志结束 |
| nesnd_$ORG$_verdict | 日志变量 | 停战要求日志（对方一份） | nesnd_org_measures：nesnd_org_conclude_demand | 日志结束 | 随日志结束 |
| nesnd_$ORG$_void | 日志变量 | 停战要求日志 | nesnd_org_measures：nesnd_org_void_unpaired_demand | 日志结束 | 随日志结束 |
| nesnd_$ORG$_war | 日志变量 | 停战要求日志 | nesnd_org_measures：nesnd_org_issue_demand | 日志结束 | 随日志结束 |

## 界面层（nesnd_congress_window）

| 键 | 种类 | 持有者 | 写入（文件：定义） | 平时何时清 | 解散时 |
|---|---|---|---|---|---|
| nesnd_cw_affair | 国家变量 | 玩家国家 | nesnd_congress_window：nesnd_cw_begin_affair | 重置草稿时删（nesnd_cw_reset） | 删除 |
| nesnd_cw_affair_topics | 变量名单 | 玩家国家 | nesnd_congress_window：nesnd_cw_group_topic | 重置草稿时清（nesnd_cw_reset） | 删除 |
| nesnd_cw_candidates | 变量名单 | 玩家国家 | nesnd_congress_window：nesnd_cw_begin_draft | 重置草稿时清（nesnd_cw_reset） | 删除 |
| nesnd_cw_catalogued | 国家变量 | 玩家国家 | nesnd_congress_window：nesnd_cw_open_catalogue、nesnd_cw_start_aid_draft | 重置草稿时删（nesnd_cw_reset） | 删除 |
| nesnd_cw_group_1 | 变量名单 | 玩家国家 | nesnd_congress_window：nesnd_cw_group_topic | 重置草稿时清（nesnd_cw_reset） | 删除 |
| nesnd_cw_group_2 | 变量名单 | 玩家国家 | nesnd_congress_window：nesnd_cw_group_topic | 重置草稿时清（nesnd_cw_reset） | 删除 |
| nesnd_cw_group_3 | 变量名单 | 玩家国家 | nesnd_congress_window：nesnd_cw_group_topic | 重置草稿时清（nesnd_cw_reset） | 删除 |
| nesnd_cw_group_4 | 变量名单 | 玩家国家 | nesnd_congress_window：nesnd_cw_group_topic | 重置草稿时清（nesnd_cw_reset） | 删除 |
| nesnd_cw_holder | 国家变量 | 玩家国家 | nesnd_congress_window：nesnd_cw_choose_exchange_state；scripted_guis/nesnd_congress_window：nesnd_cw_country | 重置草稿时删（nesnd_cw_reset） | 删除 |
| nesnd_cw_kind | 国家变量 | 玩家国家 | nesnd_congress_window：nesnd_cw_start_aid_draft、nesnd_cw_set_named_kind；scripted_guis/nesnd_congress_window：nesnd_cw_offer、nesnd_cw_choose_topic | 重置草稿时删（nesnd_cw_reset） | 删除 |
| nesnd_cw_opened_by_decision | 国家变量（带期限） | 玩家国家 | nesnd_congress_window：nesnd_cw_mark_opened_by_decision | 一天后到期；关窗或确认打开时删 | 删除 |
| nesnd_cw_options_$TOPIC$ | 变量名单 | 玩家国家 | nesnd_congress_window：nesnd_cw_catalogue_kind | 重置草稿时清（nesnd_cw_clear_topic） | 删除 |
| nesnd_cw_seen | 国家变量 | 玩家国家 | nesnd_congress_window：nesnd_cw_inspect | 下次查看时删 | 删除 |
| nesnd_cw_state | 国家变量 | 玩家国家 | scripted_guis/nesnd_congress_window：nesnd_cw_state | 重置草稿时删（nesnd_cw_reset） | 删除 |
| nesnd_cw_step | 国家变量 | 玩家国家 | nesnd_congress_window：nesnd_cw_begin_draft、nesnd_cw_begin_affair、nesnd_cw_preview、nesnd_cw_choose_exchange_state、nesnd_cw_start_aid_draft；scripted_guis/nesnd_congress_window：nesnd_cw_country、nesnd_cw_state、nesnd_cw_choose_topic | 重置草稿时删（nesnd_cw_reset） | 删除 |
| nesnd_cw_target | 国家变量 | 玩家国家 | nesnd_congress_window：nesnd_cw_choose_exchange_state；scripted_guis/nesnd_congress_window：nesnd_cw_country、nesnd_cw_war、nesnd_cw_choose_topic | 重置草稿时删（nesnd_cw_reset） | 删除 |
| nesnd_cw_topics | 变量名单 | 玩家国家 | nesnd_congress_window：nesnd_cw_load_topics | 重置草稿时清（nesnd_cw_reset） | 删除 |
| nesnd_cw_view | 国家变量 | 玩家国家 | nesnd_congress_window：nesnd_cw_inspect | 常驻，下次查看覆盖 | 删除 |
| nesnd_cw_war | 国家变量 | 玩家国家 | scripted_guis/nesnd_congress_window：nesnd_cw_war | 重置草稿时删（nesnd_cw_reset） | 删除 |
| nesnd_cw_wars | 变量名单 | 玩家国家 | nesnd_congress_window：nesnd_cw_begin_draft | 重置草稿时清（nesnd_cw_reset） | 删除 |

## 外部（组织文件以外写入的会议键）

| 键 | 种类 | 持有者 | 写入（文件：定义） | 平时何时清 | 解散时 |
|---|---|---|---|---|---|
| nesnd_congress_established | 全局变量 | — | history/countries/fra - france：COUNTRIES | 常驻 | 删除 |
