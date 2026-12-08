# 国际组织议题接口与实例
何时读：增改议题或族。不必读：只改组织政策。

## 5　议题文件和接口
common 下 E=scripted_effects、T=scripted_triggers、V=script_values。议题写进本组织已有的议题文件 nesnd_agenda_*.txt，E/T/V 各一处：同族的写进族文件 nesnd_agenda_family_<族>，不成族的写进性质最近的已有议题的文件，不为一个议题新建文件（nesnd-victoria3 SKILL.md §2「严格限制新建文件」）。结构检查按定义名找议题，不按文件名。K 是裸议题名，A(x)=nesnd_agenda_K_x，D(x)=nesnd_org_agenda_x。头列实参，同步 # Leaves。

| 叶接口 | 根与产物（实参见 §7） |
|---|---|
| T can_file、still_valid、offer_shown | 提案国递交、重新审查、显示对象。目标从 $TARGET$ 传入；其余可收 WAR、STATE、HOLDER、ATTACKER、YEARS、RECORD、DEFEATED。 |
| T territory_at_peace、ui_state_terms | 领土和平／所选地区条件；无限制写 always = yes。 |
| E register、enact | 登记交回 §6 上下文；通过时在提案国根执行。 |
| E candidates、ai_docket | 提案国收 AI=yes（自主）或 no（玩家／法定）。调用方备 agenda_author、清 agenda_candidates；叶添加国家或战争。ai_docket 列自主议题。 |
| E signature_context、note_opposition、settlement_text、after_result | 签署对象、反对、结算说明、后果／回执。有内容才写正文，空叶登记。after_result 的 RECEIPTS=no 在提案国处理后果，yes 在结算上下文发回执。 |
| V ai_offer、ai_adjust | 提案国给候选评分；投票国给表决加减分；无加减为 0。每种议题在 D(ai_offer) 中都有具名行。interval 显式登记值为 0 的叶，其 ai_docket 叶保持空。 |
| V 十七个属性 | lane、territorial、importance、cost、dedupe、targetless、statutory、priority、extra_request、aid_ballot、state_payload、war_payload、ui_category、ui_offer_detail、ui_grant_state、side_taking、affair；零值也登记。 |

D(side_taking) 随属性分发。卡尔斯为 1，其余为 0；站队见组织页 §3。

D(affair) 是议题所属的事务：0 无，1 波兰问题，2 莱茵邦联，3 东方大危机。只有窗口「特殊议程」的目录筛选读它：T/nesnd_congress_window.txt 第 226 行 nesnd_cw_display_matches_affair 与玩家的 nesnd_cw_affair 比较，E/nesnd_congress_window.txt 第 211、222 行建目录时调用；不进资格和计票。登记在 V/nesnd_org_registry.txt：第 16 行 # Leaves，第 435–458 行分发器；各议题 V 文件写 A(affair)，与 ui_category 相邻（副本 24bca3f）。

## 6　register 交回什么
E/nesnd_agenda_sanction 的 register 用 save_scope_value_as 交八项：$ORG$_category=1、$ORG$_form=3、$ORG$_requires_signature=no、$ORG$_injury_role=1、$ORG$_term_years=nesnd_$ORG$_sanction_term、agenda_nominal_proposer=no、agenda_cost=nesnd_agenda_sanction_cost、agenda_threshold=nesnd_$ORG$_sanction_threshold。会期存案卷和席位，表决读费用、签署及门槛，事件读类别、形式和期限。通过须赞成票 > 反对票 × 门槛。
制裁清 agenda_beneficiary，对 scope:agenda_target 用 save_scope_as = agenda_harmed；援助则绑定受益者。

## 7　每个分发器添哪一行
K=sanction 为原行，换 censure 为新行；除组织调整分，文件均为 nesnd_org_registry.txt。插在兜底前。D(describe) 与 D(settlement_text) 的调用者还需传 ORG 以绑定预览文字，叶仍只接原有实参。叶只传实耗参数；空叶= yes；多传未用参数本体无实例。

| 文件、定义 | 行 |
|---|---|
| E D(register/enact/after_result/candidates/describe/settlement_text/signature_context/note_opposition) 各一行 | 外壳 `else_if = { limit = { $KIND$ ?= flag:K } 操作 }`。依次为 `A(register) = { ORG = $ORG$ }`；`scope:agenda_proposer = { A(enact) = { ORG = $ORG$ } }`；`A(after_result) = yes`；`A(candidates) = { AI = $AI$ }`；`custom_tooltip_no_bullet = nesnd_agenda_K_desc`；后三项分别 `A(对应后缀) = yes`。 |
| E D(ai_docket)、D(ui_catalogue) | 前者直接 `A(ai_docket) = yes`；后者在期望顺序加 `nesnd_org_agenda_ui_collect = { VISIT = $VISIT$ TOPIC = K }`。这里 TOPIC 是裸名。 |
| T D(still_valid/can_file/offer_shown/territory_at_peace/ui_state_terms) 各一行 | 外壳 `trigger_else_if = { limit = { $KIND$ ?= flag:K } A(对应后缀) = 实参 }`。依次传 `{ TARGET = $TARGET$ }`、`{ ORG = $ORG$ TARGET = $TARGET$ }`、`{ TARGET = $TARGET$ }`、yes、yes。offer_shown 叶若读取成员或保护状态，调用方还须传 ORG，包含按对象国查看的两处窗口显示调用。前三者未知为否；territory_at_peace 兜底为真，ui_state_terms 无额外条件。 |
| V D(ai_offer) 和第 5 节十七个 D(属性)，各一行 | `else_if = { limit = { scope:agenda_kind ?= flag:K } value = A(对应后缀) }`。无匹配时为 0。 |
| V/nesnd_congress 的 nesnd_congress_agenda_ai_adjust | 同形，value = A(ai_adjust)。 |

共 10 E、5 T、18 公用 V、1 组织 V。契约注释按签名补 K。普通案不改 ui_collect、kind_has、vote_context。每个新议题都写 affair 一行，属于哪桩事务按它的 nesnd_agenda_K_category 分类名定：「波兰问题」写 1，「莱茵邦联」写 2，东方大危机（kars 的分类名引 $je_great_eastern_crisis$）写 3，其余分类（常设、国际援助、经费、程序事项、重要问题）写 0。

## 8　文字与名单
common/customizable_localization/nesnd_org_registry.txt 的九个 nesnd_org_agenda_<选择器>_text，均在兜底前加 `text = { trigger = { scope:congress_kind ?= flag:K } localization_key = 键 }`。键写这种议题自己的键，不写共用句式。
登记补完、槽位目录加了号（§9 演练表第一行）以后，在技能根运行 `python -B tools/check/international_org_doc_aliases.py "<副本>" --org congress`。它一次改三处：两语别名文件 localization/<语言>/replace/nesnd_congress_doc_l_<语言>.yml、events/nesnd_congress.txt 各生成区里的选键行、common/scripted_effects/nesnd_congress_doc_select.txt。再跑结构检查，第 17 关「文书别名与登记一致」须为 0。事件脚本按槽位号选别名键，不读登记（[国际组织](international-org.md) §16）。

| 选择器 | sanction → censure |
|---|---|
| economic_title | nesnd_congress_ballot_economic 共用 |
| ballot、passed、target_receipt | 保留制裁的专有原文。谴责的 ballot、passed 指向自己的 nesnd_agenda_censure_ballot、nesnd_agenda_censure_passed，这两个键内联共用句式再接本题条款（§9 演练表）；target_receipt 指向 nesnd_congress.7.passed。 |
| rejected | nesnd_congress.7.rejected 共用 |
| proposer_veto、krakow_veto | nesnd_congress_target_veto_tt 共用 |
| signature_request | nesnd_congress.8.d 共用 |
| harmed | 制裁选 nesnd_congress.9.sanctions；谴责用 nesnd_congress_event_harmed_fallback，它会显示本案名称。受损方若另有独有后果，才另写。 |

localization/{english,simp_chinese}/replace/nesnd_congress_l_<语言>.yml 两边都写 nesnd_agenda_K 本名、_desc、_ballot、_passed、_category 五键。窗口和结构检查仍按这些名字找键，其中 _ballot、_passed 可以内联共用句式再接本题条款，_category 可以只是共用键的别名。制裁另有 _recipient。按实际用途添 _terms、_button_desc、_considering_tt 等。提案／结果分别读 congress_target／congress_result_target。
窗口按 D(ui_catalogue) 排序：ui_category 0 不进目录（E/nesnd_org_registry.txt 的 nesnd_org_agenda_ui_collect 只收 > 0），1 外交、2 经济、3 援助、4 会务（增加经费、降低经费、修改会期）。0 类议题在「特殊议程」里仍按 affair 列出，灰色不可递，提示 nesnd_cw_not_petitionable（如 poland_land；T/nesnd_congress_window.txt 第 244–246 行）。无对象议题（targetless = 1：三项会务和 peace_order）只在按议题目录里递；「向一国提案」的条款判断先排除它们：T/nesnd_congress_window.txt 第 97 行 nesnd_cw_display_offer_valid、第 113 行 nesnd_cw_display_offer_shown 开头都是 NOT nesnd_cw_display_targetless_topic。有对象且沿用已有预览方式的普通议题，窗口、界面脚本、草稿和日志按钮额外改 0 处。目录开放的无对象议题须核对按议题起草、按对象国起草、预览与会场席位四条路径。按议题起草用 D(offer_shown) 重查时效，再直接预览。按对象国起草的显示和执行入口排除无对象案。传给 file 的本国占位只供接口使用。

## 9　两个实例
**制裁 sanction。** E 的 register 见 §6；enact 给对象发 je_nesnd_$ORG$_sanctions，核对 resolution 与 agenda_serial，失败置 org_enact_result_$ORG$=3。candidates 取存活外国，AI 另要求 infamous 及关系至多 poor。ai_docket 加 flag:sanction；四个后果／说明叶为空。T 的五叶见 §7，still_valid 排除自己、要求对象存活。V 的 ai_offer=nesnd_congress_sanction_offer，ai_adjust 按对象恶名、关系差加分；lane=4、importance=2、ui_category=2，cost 引 nesnd_congress_sanction_cost（0），其余为 0。

**谴责 censure。** 写进 E/T/V 已有的 nesnd_agenda_sanction.txt（与制裁同属对一国施压）；按 §7–8 补 34+9 行及契约。
1. still_valid 写 $TARGET$ = { is_country_alive = yes }，can_file 先调 nesnd_org_is_member = { ORG = $ORG$ } 再调 A(still_valid) = { TARGET = $TARGET$ }，offer_shown 也调后者。every_country 选存活国家，trigger_if 在 AI=yes 才查 `"relations(scope:agenda_author)" <= relations_threshold:poor`，再 `add_to_local_variable_list = { name = agenda_candidates target = this }`。ai_docket 写 add_to_local_variable_list = { name = agenda_offer_types target = flag:censure }。
2. register 按 §6 返回 1、3、no、1、nesnd_$ORG$_censure_years、no、0、1；clear_saved_scope = agenda_beneficiary，scope:agenda_target ?= { save_scope_as = agenda_harmed }。enact 在 scope:agenda_target 执行 `add_modifier = { name = nesnd_$ORG$_censure years = nesnd_$ORG$_censure_years }`。四空效果、两恒真触发器照旧。
3. ai_offer 给关系差的合格候选正分（用 nesnd_congress_sanction_offer），ai_adjust=0；lane=4，示例取 importance=1、ui_category=1，其余十四项（含 cost、side_taking、affair）均为 0。
4. 纸面演练用下表。每种语言写一项名字和确有差异的后果文字。其余只接别名、目录和登记行。若发出修正，修正名可以引用议题名，说明引用独有后果。原例的修正和两年数值仍在本组织的修正文件及数值表定义。

| 谴责的接线 | 展开结果及新作者须写的内容 |
|---|---|
| 稳定文字目录与名字 | 在现有 21 槽之后追加 TOPIC=censure、INDEX=22，将末槽检查改为 22。中英分别写 nesnd_agenda_censure 为「谴责」／“Censure”。这是演练编号，实际新增时取当时的下一个。 |
| 选票及窗口 | ballot 选本题的 nesnd_agenda_censure_ballot，写成 `"$nesnd_congress_text_named_ballot$$nesnd_agenda_censure_desc$"`。_desc 写专有后果，例如作用对象、持续时间或修正；_desc 不能再转引 _ballot，否则循环。选票得到「法国提出『谴责』议案」及该后果。_category 引同类分类键。 |
| 结果 | passed 选本题的 nesnd_agenda_censure_passed，写成 `"$nesnd_congress_text_resolution$$nesnd_agenda_censure_passed_terms$"`。_passed_terms 给出通过后的实际后果；与 _desc 的叙述时点、作用域和措辞都一致才转引同一键。得到「大会通过了『谴责』决议案」及该后果。 |
| 收件与站队 | target_receipt 和 harmed 分别选 nesnd_congress.7.passed 和 nesnd_congress_event_harmed_fallback。二者自动带「谴责」。普通谴责的 side_taking=0，不产生站队通知；演练中用同一名词载荷展开已有通知也会显示「谴责」。 |
| 合计 | 五个必备接口键保留。每种语言要写的是一份名字、议题独有的说明／后果，以及选票和结果各一行内联。无需为这项议题另写完整选票、通过、对象回执、受损方来函或站队通知。 |

**同族议题。** 四族文件为 nesnd_agenda_family_<族>。
| 族、成员 | 参数与分工 |
|---|---|
| bilateral：kars、mazovia、rhine_withdrawal、claim_exchange | 共同结果用 MIGRANTS、MOTION、ORG、RECEIPTS；前三个候选收 AI、EXCLUDE_RUSSIA、MOTION，claim_exchange 有自己的候选叶。 |
| polish_result：poland_land、poland_guarantee、poland_migration | 共同 after_result 收 ORG、RECEIPTS；俄方反对标记由该族处理。 |
| levy：levy_raise、levy_lower | enact 用 CHANGE=1/-1、ORG；候选用 AI、MOTION、ORG；有效性用 MOTION、ORG；投票差异绑定 BASE、SHORTFALL。 |
| aid：aid_military、aid_economic、aid_civil | 见军援例。 |

**照军援增一成员 K。** E 留 A(register)，T 留 A(ai_recipient)、A(ui_state_terms)，V 写十七属性。军援 lane=4、importance=1、cost=nesnd_congress_aid_cost、dedupe=2、aid_ballot=1、ui_category=3，其余 0。登记照军援调用 aid 族叶：
- E enact(JOURNAL=本措施的 je_nesnd_$ORG$_…、ORG)；candidates(AI、MOTION=K、ORG、SOLVENT)，军援 SOLVENT=yes、其余 no；settlement_text、ai_docket 传 MOTION；signature_context、note_opposition、after_result 无参。register、describe、ui_catalogue 仍按成员登记。
- T can_file(ORG,TARGET)，still_valid(ORG,SELF_RULE,TARGET)；军援／民事取族 foreign_target，经济援助取自己的 revalidation_target；offer_shown(TARGET)，territory_at_peace 无参，ui_state_terms 走成员。T/D(vote_context) 的援助 OR 加 flag:K，调用族 bind_vote_context。
- V 两种评分指向族 ai_offer、ai_adjust。补族头、# Leaves、九项选文和双语；需要新的持续措施时提供组织日志、修正及文字。援助的 ballot、passed、target_receipt 和 harmed 四个位置各选本题的键，写成 `$nesnd_congress_text_aid_<句式>_lead$[Localize('nesnd_agenda_K')]$nesnd_congress_text_aid_<句式>_tail$`，前三个再接 `\n$nesnd_agenda_K_terms$`；只有本题 _terms 给出实际条款。

## 10　数值放哪里
调校见 V/nesnd_congress_tuning。议题 V 写属性、评分；D(vote_context) 绑状态。事件 duration 写字面天数。

## 11　写之前回答
| 问题 | 将答案放入 |
|---|---|
| 谁能递、对谁递、什么时候仍有效 | can_file、still_valid、offer_shown、candidates |
| 谁受损、谁受益、对象是否签署 | register 的 injury_role、agenda_harmed、agenda_beneficiary、requires_signature；signature_context |
| 花多少经费，多少票通过 | cost、agenda_cost、agenda_threshold |
| 通过做什么、持续多久、怎样发出 | form、term_years、enact；按需接日志／修正 |
| 通过、否决、撤回后还有什么 | after_result、note_opposition、settlement_text |
| AI 何时想递、怎样投 | candidates(AI)、ai_docket、ai_offer、ai_adjust |
| 常设还是哪桩事务，在哪条通道、如何呈现 | category、affair、lane、importance、ui_category、describe、九项文字选择 |
| 去重、法定、优先、无对象或紧急？存地区／战争？和平失败时站队？ | dedupe、statutory、targetless、priority、extra_request、state_payload、war_payload、aid_ballot、territorial、ui_grant_state、ui_offer_detail、side_taking |

## 15　需要引擎钩子的议题

| 安放位置 | 写法与核对方法 |
|---|---|
| 集体防御的 enact 和 on_play | enact 在对象国写带期限的保护变量，同时添加同期限的可见修正。组织的 on_diplomatic_play_started 回调将 ORG 传给议题 on_play。在外交博弈根，检查 initiator 为非成员、target 为当前受保护成员。 |
| 增援与通知 | 在议题叶绑定 <组织>_side_play、side_ally、side_opponent、side_kind。每个候选国绑定 side_candidate，调用 nesnd_org_flow_join_side(ORG,NOTICE)。这个效果和 nesnd_org_flow_side_eligible 共管入场与逐国豁免，两边的回执都在确认本方已有该国后发。通知按保存在此次通知的议题旗标取名。 |
| 和平令的发起限制 | enact 写唯一带期限的组织全局变量。先查能追加到所有博弈类型的成对条件。1.15.2 使用单条 REPLACE:can_start_diplomatic_plays_against，检查发起者和 scope:target_country 的现时成员资格。把本体版本和原规则位置写在文件头。新版本剔除包装及新增条件后，逐字节对比原规则。 |
| 正式投票弃权 | D(register) 先清 agenda_abstention_policy。需要额外弃权的叶才交回策略值，1 同时读战事与负债，2 只读战事。正式发票取额外权重 E，先按 E/(W+E) 抽取，再让余票沿用表决事件的原三项权重 W。签署和审议各走原入口。 |
| 提案与表决的输入 | 若提案分依赖全体成员，candidates(AI,ORG) 在提案国根依本次名单计算、保存分数，下一次先清再算。若表决分依赖成员，登记层 vote_context 按 ORG 调议题的 bind_vote。无参的数值叶只读本次快照。 |
| 离线与实机 | 先从递案、核票、通过跑到生效和到期，并分别从发起者／目标方向测试。普通发起规则不保证约束引擎的脚本建局。支持者能否退出、通知插值和到期显示用实机核对。 |
