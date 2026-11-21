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
| common/scripted_effects/nesnd_congress | nesnd_league_{default_motion,fill_docket,fallback_chair,monthly_referrals,request_peace,snapshot_result_context,clear_voter_context,close_result_context}。政策覆盖列案、补位、转介和结果。实现解散后另提供 nesnd_league_on_dissolve、nesnd_league_window_forget 和通知 nesnd_league_dissolved，会场日志第一个结局写解散结局（[解散与改组](international-org-lifecycle.md)）。采用表决站队的组织另在外交政策文件提供 nesnd_league_side_record_kind，读取提案国保存的议题旗标。旧存档缺旗标时按本组织当时开放的议题恢复。 |
| common/scripted_triggers/nesnd_congress | eligible、show_member_journal、parent_play_open、can_challenge、target_holds_chair，均带新组织前缀。 |
| common/script_values/nesnd_congress_tuning、nesnd_congress | 后缀见下，调用用 nesnd_$ORG$_<名字>。 |
| common/journal_entries/nesnd_congress、nesnd_congress_measures；common/on_actions/nesnd_congress | je_nesnd_league 会场与 je_nesnd_league_{sanctions,aid,demand,aid_economic,aid_civil} 五个措施日志、组织成立、到期、席位继承。on_monthly_pulse、on_revolution_start/end、on_secession_start/end、on_diplo_play_start、on_diplo_play_war_start、on_diplomatic_play_started、on_state_owner_change、on_civil_war_won 用原名订阅。例如 on_monthly_pulse = { on_actions = { nesnd_league_start } }。订阅项只写名字；其效果调用带参公共接口时才传 ORG = league。 |
| events/nesnd_congress；common/messages、static_modifiers、scripted_progress_bars、named_colors 的 nesnd_congress* | 事件 nesnd_league.{1,2,4,5,6,7,8,9,11}；组织通知 ballot_annulled、returned、review_open、side_joined、collective_joined，修正 request_cost、sanction、aid、aid_economic、aid_civil、collective_defence，秩序条 order_bar 和地图色 map_*。 |
| common/diplomatic_actions、diplomatic_plays、war_goal_types 中的 nesnd_congress | nesnd_league_apply、dp_nesnd_league_challenge、wg_nesnd_league_challenge。 |
| common/scripted_effects、scripted_triggers、script_values、scripted_guis、customizable_localization 的 nesnd_congress_window；common/scripted_buttons/nesnd_congress、decisions/nesnd_congress_voting | 新建 league 的显示、草稿、界面命令、日志按钮和打开窗口决议。 |
| gui/nesnd_congress_window.gui、gui/journal_entry_widgets/nesnd_congress_entry.gui、gui/scripted_widgets/nesnd_congress_window.txt；data_binding/nesnd_cw_display.txt | 注册新窗口及日志控件。data_binding/nesnd_league_window_display.txt 的宏名例如 nesnd_league_window_display_kind_now(Prefix)，GUI 调它时实参为 'nesnd_league_'（变量前缀）。 |
| common/customizable_localization/nesnd_org_registry；localization/{english,simp_chinese}/ 的 nesnd_congress、nesnd_congress_window、nesnd_congress_doc 语言文件 | 另建 common/customizable_localization/nesnd_league_event_text.txt，九个 nesnd_league_agenda_<选择器>_text（后缀见 §8），行按 scope:league_kind 写。它只是对照来源，游戏里不调用。运行 `tools/check/international_org_doc_aliases.py "<根>" --org league --registry common/customizable_localization/nesnd_league_event_text.txt` 生成 nesnd_league_doc_l_<语言>.yml；nesnd_league 语言文件照下节的例子写九个 nesnd_league_event_<选择器> 及其 _bound、doc 键，事件 desc 引用前者。另提供本组织的名称片段，见下节；槽位宏 nesnd_congress_text_kind 以前缀为参数，传 'nesnd_league_' 即可。双语提示从全 localization 取原键，含 nesnd_ui_*；共用议题名可复用。 |

花括号逐项展开。

计算值：votes order_value dues_{per_vote,after_raise,after_lower} monthly_dues rebate_share aid_grant two_aid_costs levy_{after_raise,after_lower} monthly_dues_total relation_loss anticipated_votes motion_importance days_before_last_week signature_balance ai_balance agenda_ai_adjust side_{ai_adjust,weak_threshold,war_weight,debt_weight,weak_weight,regular_weight,abstain_chance} motion_abstain_{weight,chance} ballot_balance。

调校值：application_years challenge_army_threshold interval_{years,chair,pending,sanctions} founding_months review_{days,great_power} vote_{days,positive_low,positive_middle,positive_high,negative_low,negative_middle,negative_high} wait_sessions ai_lane_limit extra_{cost_years,cooldown_years,influence} own_motion direct_benefit concession indirect_loss keeping_faith polish_position relation_{factor,loss_1,loss_2,loss_3} leader_{base,relation_factor} protect_partner offer_{national,peace,assistance} retry_penalty sanction_{term,offer,infamy_support,poor_support,cost,threshold} claim_{radical_share,exchange_years,exchange_core,exchange_outer,exchange_polish_supporter,exchange_polish_opponent} migration_share aid_{parent_ally,parent_poor,cost,grant_fraction,years,heavy_debt,low_sol,low_fund_vote} guarantee_years migration_cooldown_years starting_fund dues_{base,increment,great_power_votes,other_votes,income_cap} rebate_fraction levy_{min,max,cut_surplus,raise_vote,raise_shortfall,lower_vote,lower_shortfall} cordial_{vote_2,vote_3} side_{taking_years,alliance,friendly,war_abstain,debt_abstain,weak_abstain,debt_threshold,weak_ratio} collective_{defence_years,offer,alliance,friendly,claim,war,hostile,weak_ratio} peace_order_{years,offer_threat,offer_weak,weak_ratio,vote_dispute,vote_peace,war_abstain}。

数值不收 ORG。组织评分与调用者放本组织数值文件。议题数值允许引用纯调校常量；基金、制裁、上次被拒的对象等状态先由 nesnd_org_bind_offer_history、nesnd_org_agenda_vote_context 和族触发器按 ORG 绑定。

## 13　检查
技能根： `python -B tools/check/international_org_check.py "<MOD 根或导出的快照>"`。输出定义、层间调用、议题、分发四表。核对分发及实参、层间边界、窗口名单、组织名、固定国家、数值取值、单层写入、作用域和本地化；第 14 关把持久写入与[状态键表](international-org-state.md)逐键比对，加 --state-skeleton 只打印抽出的键。第 15 关「预览读法」从事件选项、scripted_buttons 的 effect、决议 when_taken 和以 ExecuteTooltip 调用的 scripted_gui effect 出发，找同链先写后读：变量后读一律算问题；保存作用域只在写入不支配读取（写在 if 分支或循环里、读在外面）时算问题，其余列为提示；set_variable 等的 value 不算；加 --preview 只跑这一关。第 16 关「提示读法」从会生成条件提示的入口（scripted_gui 的 IsValidTooltip、scripted_button 和决议的 possible、事件选项的 trigger）出发，找在 hidden_trigger 里保存、在外面读取的作用域：不守护的读取算问题，?= 左边的列为提示；加 --tooltip 只跑这一关，写法见 engine-facts「界面预览会走效果」。第 17 关「文书别名与登记一致」核对 nesnd_congress_doc_l_<语言>.yml：文件存在、每语键数为选择器数乘议题数、每键指向登记同一行、两语键集相同；不一致就用 tools/check/international_org_doc_aliases.py 重生成（§16）。全过退出 0。

## 14　引擎边界
查 [engine-facts](../lookup/engine-facts.md)。名单先判存在，再以 name/value 比长度。期限用字面量或已定义数值，事件 duration 写字面天数。GUI 控件遵循本体嵌套，GetVarTimeRemaining 接收 .MakeScope，会场日志没有持有国，计时从主导国读。界面入口里同链先写、后读的变量写 `var:X ?= 值`（engine-facts「界面预览会走效果」）。临时名与保存名分开；旗标与数字不可直接比较。候选按议题取国家／战争／州。通知保留 cc_partner、cc_new_migrants、cc_result_yes、cc_result_no。

## 16　文字中的组织名和议题名

共用选票、结果、回执和通知用本组织的两个片段。大陆会议的组织名用 `$nesnd_congress_org_name$`，议题名用 `$nesnd_congress_motion_name$`。两种语言分别在自己的 nesnd_congress 语言文件定义。会场日志的名字键 je_nesnd_congress 是组织正式名称的来源。简称「大会」、已发生事件的历史叙述和措施的具体后果按原义保留。

| 场合 | 名称从哪里来 |
|---|---|
| 发事件或发通知 | 在发送处调用 nesnd_org_bind_text(ORG,KIND)。它保存会场日志 <组织>_venue 和本封文书的 <组织>_motion_index。只有组织、没有案件的入口用 nesnd_org_bind_text_venue(ORG)。申请等由引擎生成的标签或提示可直接从实际会场取名；会场尚未成立时回到日志名字键。 |
| 窗口和草案预览 | D(describe) 和 D(settlement_text) 都收 KIND、ORG，先调 nesnd_org_preview_text。它存与文书同一对作用域 <组织>_venue、<组织>_motion_index，不写持久变量，所以窗口和文书共用下面的本地化。待议名单的每一行另外读取该行案卷的 pending_kind，先查 IsSet，再从旗标取名。 |
| 发生换案、连续发两封文书 | E/nesnd_org_text_payload 的 nesnd_org_text_catalogue 给每种议题一个稳定编号。会场日志变量 nesnd_<组织>_motion_N 保存本议题旗标，已经存在的槽不再重写。新增议题在末尾登记一次，并将初始化快速检查中的末槽编号提高到新编号。既有编号不重排、不复用。 |
| 取值与兜底 | 议题名和文书不经 GetCustom：自定义本地化看不到事件的保存作用域（[engine-facts](../lookup/engine-facts.md)）。本地化先判 `SCOPE.sJournalEntry('<组织>_venue').IsValid`，再用 data_binding/nesnd_cw_text_payload.txt 的 nesnd_congress_text_kind 宏读会场上第 <组织>_motion_index 号槽位，IsSet 成立才 GetFlagName，拼成 nesnd_agenda_K 后 Localize。缺会场或索引的旧文书显示「这项议案」／“this motion”。组织名片段 $nesnd_congress_org_name$ 仍经 GetCustom，实际取的是全局变量 venue 那一行。 |
| 事件文书按议题选文 | 九个 nesnd_<组织>_event_<选择器> 同样两步判断，再 Localize 别名键 nesnd_<组织>_doc_<选择器>_K。别名文件由 tools/check/international_org_doc_aliases.py 从登记生成；登记是唯一对照来源，改了登记就重生成，结构检查第 17 关核对。 |
| 独有的第二段 | 当选文分发器指向共用句式时，句式可用同一载荷拼出本题的 _terms、_desc、_ballot_terms、_passed_terms 或 _recipient_terms。选了哪种句式，就提供它要读的后缀键。金额、国家、地区、签署和效果仍由相应字段取值。空载荷的后缀为空。 |
| 固定用途的按钮、措施名及日志 | 按钮尚未递案，持续措施也不随以后收到的文书换名。使用本身对应的议题名字键，从 Localize 取名，专有后果取本措施的键。纸面演练见议题页 §9。 |

例子：选票正文，副本 27e2480 的 localization/simp_chinese/nesnd_congress_l_simp_chinese.yml 第 255–257 行，events/nesnd_congress.txt 第 21 行 `desc = nesnd_congress_event_ballot`。

```
nesnd_congress_event_ballot: "[SelectLocalization(SCOPE.sJournalEntry('congress_venue').IsValid,'nesnd_congress_doc_ballot_bound','nesnd_congress_event_ballot_fallback')]"
nesnd_congress_doc_ballot_bound:0 "[SelectLocalization(nesnd_congress_text_kind('nesnd_congress_','congress_venue','congress_motion_index').IsSet,'nesnd_congress_doc_ballot','nesnd_congress_event_ballot_fallback')]"
nesnd_congress_doc_ballot:0 "[Localize(Concatenate('nesnd_congress_doc_ballot_',nesnd_congress_text_kind('nesnd_congress_','congress_venue','congress_motion_index').GetFlagName))]"
```

生成的别名如 nesnd_congress_doc_l_simp_chinese.yml 第 45 行 `nesnd_congress_doc_ballot_sanction:0 "$nesnd_agenda_sanction_ballot$"`。议案名 nesnd_congress_motion_name 同理，见 nesnd_congress_l_simp_chinese.yml 第 314、317、318 行。

## 17　组织的解散与改组

组织的解散与改组见 [international-org-lifecycle.md](international-org-lifecycle.md)。
