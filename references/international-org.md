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
成员退出走 nesnd_org_flow_leave（调度层，国家根，ORG）：照 prune_members 的顺序释放本国事务、移出名单，记 left_recently（五年内 register_application 与入会议题都不收），年度计数 exits_this_year 加 1，名单里的附属国随同退出、不占名额，再对全体成员发 member_left。玩家经决议 nesnd_<组织>_leave → 隐藏事件 .13 调用（决议效果会被预览执行，所以不直接调），AI 由 nesnd_org_flow_ai_leave 在年度结算里按固定条件调用；名额由 nesnd_org_exit_quota_open 判。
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

提案入口都在窗口里（scripted_guis/nesnd_congress_window.txt：按议题 nesnd_cw_choose_topic 第 200 行、特殊议程 nesnd_cw_affair_draft 第 277 行、训令 nesnd_cw_instructions 第 284 行），会场日志不挂议题按钮：je_nesnd_congress 没有 scripted_button 行，第 19 行的挂件gui/journal_entry_widgets/nesnd_congress_entry.gui 放「进入大会会场」（第 10–17 行）和状态行（第 32 行）。两个决议（decisions/nesnd_congress_voting.txt 第 4 行「给代表的训令」、第 14 行「进入大会会场」）的 is_shown 带 NOT nesnd_congress_show_member_journal（第 5、15 行；scripted_triggers/nesnd_congress.txt 第 32–35 行：成员且未交默认票），只给看不到会场日志的国家；接第二个组织时照此（副本 24bca3f）。

## 12　接入第二个组织
league 需改公用层和议题效果／触发器 0 处。各文件全量换名，congress 换 league（含 je_ 和快照名），nesnd_cw_ 换 nesnd_league_window_。

| 对照文件（同目录） | 新组织提供的定义／接法 |
|---|---|
| common/scripted_effects/nesnd_congress | nesnd_league_{default_motion,fill_docket,fallback_chair,monthly_referrals,request_peace,snapshot_result_context,clear_voter_context,close_result_context}。政策覆盖列案、补位、转介和结果。实现解散后另提供 nesnd_league_on_dissolve、nesnd_league_window_forget 和通知 nesnd_league_dissolved，会场日志第一个结局写解散结局（[解散与改组](international-org-lifecycle.md)）。采用表决站队的组织另在外交政策文件提供 nesnd_league_side_record_kind，读取提案国保存的议题旗标。旧存档缺旗标时按本组织当时开放的议题恢复。秩序条另要两个：nesnd_league_order_shift = { AMOUNT }，对会场日志的秩序条 add_progress，由议题层记积怨处（bilateral 族、polish_result 族、poland_sanction）和会期闭幕（nesnd_org_recess）经 nesnd_$ORG$_order_shift 调用；nesnd_league_count_wars = yes，重算会场日志上的欧洲战事数，由会场日志 immediate、组织事件 .12（战争开始、结束的次日）和年度结算（nesnd_org_flow_yearly）调用。 |
| common/scripted_triggers/nesnd_congress | eligible、show_member_journal、parent_play_open、can_challenge、target_holds_chair、order_firm、order_loose、may_leave、exit_quota_open，均带新组织前缀。order_loose：秩序条低于 50，读处为挑战主导权的博弈、退出决议、会费封顶，公用层 nesnd_org_flow_ai_leave 经 nesnd_$ORG$_order_loose 读；may_leave、exit_quota_open 是退出决议的条件（界面层不能直接调 nesnd_org_*）。order_firm：会场日志的秩序条高于 80，由公用层议题（poland_land 的 enact）经 nesnd_$ORG$_order_firm = yes 读。 |
| common/script_values/nesnd_congress_tuning、nesnd_congress | 后缀见下，调用用 nesnd_$ORG$_<名字>。秩序条另要 close_order_shift：（本届通过率 − 50）÷ 5，由 nesnd_org_recess 作为 order_shift 的 AMOUNT 传入。退出另要 exits_per_year（nesnd_org_exit_quota_open 读）。 |
| common/journal_entries/nesnd_congress、nesnd_congress_measures；common/on_actions/nesnd_congress | je_nesnd_league 会场与 je_nesnd_league_{sanctions,aid,demand,aid_economic,aid_civil} 五个措施日志、组织成立、到期、席位继承。on_monthly_pulse、on_revolution_start/end、on_secession_start/end、on_diplo_play_start、on_diplo_play_war_start、on_war_end、on_diplomatic_play_started、on_state_owner_change、on_civil_war_won 用原名订阅。例如 on_monthly_pulse = { on_actions = { nesnd_league_start } }。订阅项只写名字；其效果调用带参公共接口时才传 ORG = league。 |
| events/nesnd_congress；common/messages、static_modifiers、scripted_progress_bars、named_colors 的 nesnd_congress* | 事件 nesnd_league.{1,2,4,5,6,7,8,9,11,12,13,14}；组织通知 ballot_annulled、returned、review_open、side_joined、collective_joined、member_left，修正 request_cost、sanction、aid、aid_economic、aid_civil、collective_defence，秩序条 order_bar 和地图色 map_*。 |
| common/diplomatic_actions、diplomatic_plays、war_goal_types 中的 nesnd_congress | nesnd_league_apply、dp_nesnd_league_challenge、wg_nesnd_league_challenge。 |
| common/scripted_effects、scripted_triggers、script_values、scripted_guis、customizable_localization 的 nesnd_congress_window；common/scripted_buttons/nesnd_congress、decisions/nesnd_congress_voting | 新建 league 的显示、草稿、界面命令、日志按钮和打开窗口决议。 |
| gui/nesnd_congress_window.gui、gui/journal_entry_widgets/nesnd_congress_entry.gui、gui/scripted_widgets/nesnd_congress_window.txt；data_binding/nesnd_cw_display.txt | 注册新窗口及日志控件。data_binding/nesnd_league_window_display.txt 的宏名例如 nesnd_league_window_display_kind_now(Prefix)，GUI 调它时实参为 'nesnd_league_'（变量前缀）。 |
| common/customizable_localization/nesnd_org_registry；common/scripted_effects/nesnd_congress_doc_select；localization/{english,simp_chinese}/replace/ 的 nesnd_congress、nesnd_congress_window、nesnd_congress_doc 语言文件 | 另建 common/customizable_localization/nesnd_league_event_text.txt，九个 nesnd_league_agenda_<选择器>_text（后缀见 §8），行按 scope:league_kind 写，每行指向这种议题自己的键。它只是对照来源，游戏里不调用。事件 nesnd_league.{1,2,7,8,9} 照 §16 的例子放生成区标记和兜底行，.2 的两处否决提示调用 nesnd_league_doc_select_{proposer_veto,krakow_veto}。运行 `tools/check/international_org_doc_aliases.py "<根>" --org league --registry common/customizable_localization/nesnd_league_event_text.txt`，一次写三处：别名文件 localization/<语言>/replace/nesnd_league_doc_l_<语言>.yml、事件生成区、选键效果文件 nesnd_league_doc_select.txt。另提供本组织的名称片段，见 §16；槽位宏 nesnd_congress_text_kind 以前缀为参数，传 'nesnd_league_' 即可。双语提示从全 localization 取原键，含 nesnd_ui_*；共用议题名可复用。 |

花括号逐项展开。

计算值：votes order_value dues_{per_vote,after_raise,after_lower} monthly_dues rebate_share aid_grant two_aid_costs levy_{after_raise,after_lower} monthly_dues_total relation_loss anticipated_votes motion_importance days_before_last_week signature_balance ai_balance agenda_ai_adjust side_{ai_adjust,weak_threshold,war_weight,debt_weight,weak_weight,regular_weight,abstain_chance} motion_abstain_{weight,chance} ballot_balance。

调校值：application_years challenge_army_threshold interval_{years,chair,pending,sanctions} founding_months review_{days,great_power} vote_{days,positive_low,positive_middle,positive_high,negative_low,negative_middle,negative_high} wait_sessions ai_lane_limit extra_{cost_years,cooldown_years,influence} own_motion direct_benefit concession indirect_loss keeping_faith polish_position relation_{factor,loss_1,loss_2,loss_3} leader_{base,relation_factor} protect_partner offer_{national,peace,assistance} retry_penalty sanction_{term,offer,infamy_support,poor_support,cost,threshold} claim_{radical_share,exchange_years,exchange_core,exchange_outer,exchange_polish_supporter,exchange_polish_opponent} migration_share aid_{parent_ally,parent_poor,cost,grant_fraction,years,heavy_debt,low_sol,low_fund_vote} guarantee_years migration_cooldown_years starting_fund dues_{base,increment,great_power_votes,other_votes,income_cap} rebate_fraction levy_{min,max,cut_surplus,raise_vote,raise_shortfall,lower_vote,lower_shortfall} cordial_{vote_2,vote_3} side_{taking_years,alliance,friendly,war_abstain,debt_abstain,weak_abstain,debt_threshold,weak_ratio} collective_{defence_years,offer,alliance,friendly,claim,war,hostile,weak_ratio} peace_order_{years,offer_threat,offer_weak,weak_ratio,vote_dispute,vote_peace,war_abstain}。

数值不收 ORG。组织评分与调用者放本组织数值文件。议题数值允许引用纯调校常量；基金、制裁、上次被拒的对象等状态先由 nesnd_org_bind_offer_history、nesnd_org_agenda_vote_context 和族触发器按 ORG 绑定。

## 13　检查
技能根： `python -B tools/check/international_org_check.py "<MOD 根或导出的快照>"`。输出定义、层间调用、议题、分发四表。核对分发及实参、层间边界、窗口名单、组织名、固定国家、数值取值、单层写入、作用域和本地化；第 14 关把持久写入与[状态键表](international-org-state.md)逐键比对，加 --state-skeleton 只打印抽出的键。第 15 关「预览读法」从事件选项、scripted_buttons 的 effect、决议 when_taken 和以 ExecuteTooltip 调用的 scripted_gui effect 出发，找同链先写后读：变量后读一律算问题；保存作用域只在写入不支配读取（写在 if 分支或循环里、读在外面）时算问题，其余列为提示；set_variable 等的 value 不算；加 --preview 只跑这一关。第 16 关「提示读法」从会生成条件提示的入口（scripted_gui 的 IsValidTooltip、scripted_button 和决议的 possible、事件选项的 trigger）出发，找在 hidden_trigger 里保存、在外面读取的作用域：不守护的读取算问题，?= 左边的列为提示；加 --tooltip 只跑这一关，写法见 engine-facts「界面预览会走效果」。第 17 关「文书别名与登记一致」核对三处生成内容：nesnd_congress_doc_l_<语言>.yml（文件存在、每语键数为选择器数乘议题数、每键指向登记同一行、两语键集相同）、events/nesnd_congress.txt 的生成区（每个事件选择器一区，行与登记和槽位目录一致、按槽位号排列）、nesnd_congress_doc_select.txt（与生成结果一致，事件里有调用）；不一致就用 tools/check/international_org_doc_aliases.py 重生成（§16）。第 18 关「嵌套取键不读 SCOPE」：经 Localize、SelectLocalization 的键名参数、Localize(Concatenate(…))、GetCustom 能取到的键，把 `$键$` 内联和 data_binding 宏展开后不得出现 SCOPE.。第 19 关「会场日志不放限时变量」：会场日志作用域里不得有带期限的 set_variable。第 20 关「SetRoot 取作用域」：界面、显示宏和本地化里每个 SetRoot 的实参展开宏后须以 .MakeScope 结尾（本体 53 处全是），取回变量的补 .Get<类型>.MakeScope。第 21 关「本地化数据上下文」：按键挂在哪里（JE status_desc、reason、名称、_goal，进度条 name／desc 与增减项 desc，事件 title／desc／flavor／option，custom_tooltip，按钮，决议，自定义本地化行（按 type 分格），界面）查裸上下文，本体同一挂处没有先例的报出；status_desc 只有 ROOT、SCOPE，没有 JournalEntry，日志要从会场取（nesnd_cw_display_venue('nesnd_congress_').GetJournalEntry…）。界面里只放行 datamodel／datacontext 提供的对象、类型与模板定义里的对象，以及日志挂件里的 JournalEntry。本地化按行首任意空白读（本体有不缩进的文件，如 ip4_misc_01、ip5_06、ip5_07；只认一个空格时英文少读一万七千多个键，先例表缺格）。自定义本地化行的裸上下文 X，若本地化或界面里有一处调用 X.…GetCustom('定义名')（调用链的头同名），就沿用调用处，不报（本体 interfaces_l_english.yml:4315 以 Law.GetCountry.GetCustom('impose_law_error') 调用，被调出的行直接写 [Law.…]）；X 在调用处有没有来源，由本关界面部分与第 20、23 关去查；找不到这样的调用就按 type 先例表判。已知局限：同一定义有多个调用头时，任一调用头相符即放行，不要求每个调用处都提供（现有 nesnd_power_power_name 一例，调用头有 ROOT 与 GetPlayer）。第 22 关「界面文字属性」：text 只能是单个键或单个 [ ] 表达式，其余改 raw_text；fontsize_min 须小于 fontsize，按「类型 < using 模板（按序）< 本块直写」算。第 23 关「观察者取玩家」：观察者没有玩家国家，GetPlayer 是空的；界面里每个把 GetPlayer 交给 scripted_gui（IsValid、IsShown、Execute、ExecuteTooltip）或 SetRoot 的属性（展开宏后看），值本身、所在元素的 visible 或任一上层容器的 visible 要有 GetMetaPlayer.IsObserver 或 GetPlayer.IsValid（本体 gui/country_panel.gui:281、gui/culture_info_panel.gui:590）；enabled 不算，按钮灰掉照样取文字和提示；类型定义里没有判的，看类型的每个使用处。漏判时引擎记 `untyped trigger [ Scoped object of type 'country' is not valid ]`，位置 <unknown>:0（F19）。只读显示照常给观察者看，加判加在最近一层容器上，不逐个改调用。依据见 engine-facts「嵌套取到的键看不到 SCOPE」「会场日志上的限时变量不倒数」，查的范围见 tools/check/README.md。第 21、22 关要本体目录和 logs/data_types（--game、--data-types）。第 24 关「本地化只放 replace」：localization/<语言>/replace/ 之外有 yml 即报出（作者 2026-11-22），查整个根，不受 --paths 影响。第 20–23 关只查组织命名的文件，--paths <清单> 另加清单里的文件；每批带 --paths 跑，清单取本批改动的全部文件（git diff --name-only <开工提交> HEAD）。全过退出 0。

## 14　引擎边界
查 [engine-facts](../lookup/engine-facts.md)。名单先判存在，再以 name/value 比长度。期限用字面量或已定义数值，事件 duration 写字面天数。GUI 控件遵循本体嵌套，GetVarTimeRemaining 接收 .MakeScope，会场日志没有持有国，计时从主导国读。会场日志上不放限时变量（不倒数），会期的钟是带期限的全局变量。读 SCOPE 的文字只作顶层键或经 `$键$` 内联（§16）。界面入口里同链先写、后读的变量写 `var:X ?= 值`（engine-facts「界面预览会走效果」）。临时名与保存名分开；旗标与数字不可直接比较。候选按议题取国家／战争／州。通知保留 cc_partner、cc_new_migrants、cc_result_yes、cc_result_no。

## 16　文字中的组织名和议题名

共用选票、结果、回执和通知用本组织的两个片段。大陆会议的组织名用 `$nesnd_congress_org_name$`，议题名用 `$nesnd_congress_motion_name$`。两种语言分别在自己的 nesnd_congress 语言文件定义。会场日志的名字键 je_nesnd_congress 是组织正式名称的来源。简称「大会」、已发生事件的历史叙述和措施的具体后果按原义保留。

| 场合 | 名称从哪里来 |
|---|---|
| 发事件或发通知 | 在发送处调用 nesnd_org_bind_text(ORG,KIND)。它保存会场日志 <组织>_venue 和本封文书的 <组织>_motion_index。只有组织、没有案件的入口用 nesnd_org_bind_text_venue(ORG)。申请等由引擎生成的标签或提示可直接从实际会场取名；会场尚未成立时回到日志名字键。 |
| 窗口和草案预览 | D(describe) 和 D(settlement_text) 都收 KIND、ORG，先调 nesnd_org_preview_text。它存与文书同一对作用域 <组织>_venue、<组织>_motion_index，不写持久变量，所以窗口和文书共用下面的本地化。待议名单的每一行另外读取该行案卷的 pending_kind，先查 IsSet，再从旗标取名。 |
| 发生换案、连续发两封文书 | E/nesnd_org_text_payload 的 nesnd_org_text_catalogue 给每种议题一个稳定编号。0 号是 nesnd_text_none：没有已知议题的文书读到它，名字键 nesnd_agenda_nesnd_text_none 写通用名。会场日志变量 nesnd_<组织>_motion_N 保存本议题旗标，已经存在的槽不再重写。新增议题在末尾登记一次，并将初始化快速检查中的末槽编号提高到新编号。既有编号不重排、不复用。 |
| 事件文书按议题选文 | 在事件脚本里选键，不在本地化里选：嵌套取到的键看不到 SCOPE（[engine-facts](../lookup/engine-facts.md)）。事件的 title／desc 用 first_valid，每种议题一行 `triggered_desc = { trigger = { scope:<组织>_motion_index ?= N } desc = nesnd_<组织>_doc_<选择器>_K }`，末行是兜底键；用 custom_tooltip 显示的文书（.2 的两处否决）调用 nesnd_<组织>_doc_select_<选择器>。这些行、别名文件和选键效果都由 tools/check/international_org_doc_aliases.py 从登记和槽位目录生成。手工只写生成区的两行标记（可带「条件：」，原样放进每行 trigger）和兜底行。改了登记或目录就重生成，结构检查第 17 关核对。 |
| 议题名 | 一层表达式，只经 `$nesnd_<组织>_motion_name$` 内联进顶层键：`SelectLocalization(SCOPE.sJournalEntry('<组织>_venue').IsValid, Concatenate('nesnd_agenda_', 槽位旗标名), 兜底键)`。槽位旗标用 data_binding/nesnd_cw_text_payload.txt 的 nesnd_congress_text_kind 宏读会场上第 <组织>_motion_index 号槽位。SelectLocalization 自己对选中的键取一次本地化；取到的 nesnd_agenda_K 是静态名字，不读 SCOPE。没有会场的旧文书显示「这项议案」／“this motion”。组织名片段 $nesnd_congress_org_name$ 经 GetCustom，那个自定义本地化只判断全局变量 venue。 |
| 共用句式和各议题的条款 | 共用句式（nesnd_congress_text_named_ballot、_resolution、_our_resolution、_target_resolution）只写句子，名字用 $nesnd_congress_motion_name$。议题自己的键内联句式，再接自己的条款：`"$nesnd_congress_text_resolution$$nesnd_agenda_K_passed_terms$"`。援助一族的句式拆成 _lead、_tail 两段，中间 `[Localize('nesnd_agenda_K')]` 取静态名字。登记的每一行指向议题自己的键，不指向共用句式。读 SCOPE 的条款键不用 Localize(Concatenate(…)) 去拼。金额、国家、地区、签署和效果仍由相应字段取值。 |
| 固定用途的按钮、措施名及日志 | 按钮尚未递案，持续措施也不随以后收到的文书换名。使用本身对应的议题名字键，从 Localize 取名，专有后果取本措施的键。纸面演练见议题页 §9。 |

例子：选票正文，副本 c8225fb 的 events/nesnd_congress.txt 第 45–74 行。

```
desc = {
	first_valid = {
		# 生成区开始：ballot（international_org_doc_aliases.py 生成，勿手改）
		triggered_desc = { trigger = { scope:congress_motion_index ?= 1 } desc = nesnd_congress_doc_ballot_admission }
		…
		# 生成区结束：ballot
		desc = nesnd_congress_event_ballot_fallback
	}
	triggered_desc = { trigger = { scope:congress_warning > 0 } desc = nesnd_congress_vote_loss }
	…
}
```

.2 的通过和未通过排在同一个 first_valid 里，两个标记分别写「条件：scope:congress_result = 1」「条件：scope:congress_result = 2」，工具把它放进每行 trigger（第 137、162 行）。否决提示在第 202、206 行调用 common/scripted_effects/nesnd_congress_doc_select.txt 的两个效果。别名如 nesnd_congress_doc_l_simp_chinese.yml 第 45 行 `nesnd_congress_doc_ballot_sanction:0 "$nesnd_agenda_sanction_ballot$"`。localization/simp_chinese/nesnd_congress_l_simp_chinese.yml 第 286 行的议题名、第 231 行的会期案结果（援助选票的两段写法见第 90 行）：

```
nesnd_congress_motion_name:0 "[SelectLocalization(SCOPE.sJournalEntry('congress_venue').IsValid,Concatenate('nesnd_agenda_',nesnd_congress_text_kind('nesnd_congress_','congress_venue','congress_motion_index').GetFlagName),'nesnd_congress_motion_name_fallback')]"
nesnd_agenda_interval_passed:0 "$nesnd_congress_text_resolution$$nesnd_agenda_interval_passed_terms$"
```

## 17　组织的解散与改组

组织的解散与改组见 [international-org-lifecycle.md](international-org-lifecycle.md)。
