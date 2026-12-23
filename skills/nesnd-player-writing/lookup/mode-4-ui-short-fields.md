# 档位 4 短字段真迹样本：日志、进度条、按钮、提示、修正、事件标题与选项

> 何时读：撰写或审校 UI 短字段（日志名、状态行、进度条名与条面、按钮名、按钮效果与条件提示、修正名、事件标题、事件选项名）时。不必读：只写大段叙事 `.d` / `.f` / `_reason` 时。
> 来源说明：本页全部条目均自 Victoria 3 原版（`game/localization/simp_chinese/` 与 `english/`）及作者原作（出处见 `nesnd-victoria3` 技能的 `lookup/paths.md`「向谁学」）**逐字原样摘录**，未作任何改写。`original-20261030` 条目成对录出以供参照作者中文短句与起名语感，英文母语语体一律以原版 `game/localization/english/` 条目为准。

---

## 附：原版按钮冷却与一次性的实现及显示方式（1.15 实核记录）

核查 `game/common/scripted_buttons/scripted_buttons.md`、`00_*.txt` 及 `game/localization/{simp_chinese,english}/interfaces_l_*.yml` 结果如下：

1. **按钮冷却（Cooldown）**：原版并存两种写法：
   - **原生 `cooldown = { days = ... }` 属性**（如 `00_christ_of_europe_buttons.txt:7`、`00_colonial_administration_buttons.txt:17`、`00_scripted_buttons.txt:270`）：冷却期间由**引擎自动在条件栏显示** `SCRIPTED_BUTTON_IS_ON_COOLDOWN_DESC`（`"@red_cross!冷却至[Date.GetString|v]"` / `"@red_cross! On cooldown until [Date.GetString|v]"`），绝大多数原版按钮不在本地化里另写冷却提示；仅少数早期按钮（如 `00_scripted_buttons.txt:10` 巴黎公社、`content_204` 实证主义）在 `effect` 额外挂一条“某决议将在 X 时间后再次可用”（见第 5 节 `cooldown_three_months_tt`、`cooldown_year_tt`）。
   - **限时变量控制冷却**（`set_variable = { name = ... days = ... }`，如 `00_balkan_wars_buttons.txt:19-36`、巴西、波斯、多瑙邦联）：不在 `effect` 写冷却，而是在 **`possible` 条件栏挂 `custom_tooltip`**，本地化陈述“在过去 X 时间内未使用过该行动/决议/某互动”或“我们只能每 X 年改变一次立场”（见第 5 节）。
2. **一次性按钮（One-time）**：原版并存三种写法，未查到在 `effect` 栏写“只能按一次”的用例：
   - 点击后设变量并在 `visible` 中隐藏按钮，本地化不写一次性说明；
   - 点击后保留按钮，用 `selected = { has_variable = ... }` 触发**引擎自动在标题旁追加** `#i (已选)#!` / `#i (Selected)#!`（目标型按钮为 `#i (已完成)#!` / `#i (Completed)#!`，见 `interfaces_l_english.yml:11873-11875`），同时在 **`possible` 条件栏挂 `custom_tooltip`**（如 `not_already_used_this_interaction_tt` `"#b 未#!使用过该互动"`、`already_asked_for_extension_tt` `"尚未请求延期"`）；
   - 多路线切换限制同一项不可二次启用时，在 `possible` 的 `trigger_if` 中挂条件提示（如 `cannot_choose_bonapartist_twice_tt` `"你不能多次转到鼓励波拿巴派"`）。

---

## 1. 日志名（Journal Entry Titles，15 条）

- `je_abolish_monarchy`（`game/localization/{simp_chinese,english}/content_1_l_*.yml`）
  - ZH: `"消灭君主制"`
  - EN: `"Stamp Out Monarchism"`
- `je_alaska`（`game/localization/{simp_chinese,english}/content_304_l_*.yml`）
  - ZH: `"阿拉斯加领土取得"`
  - EN: `"The Acquisition of Alaska"`
- `je_king_in_parliament`（`game/localization/{simp_chinese,english}/ip3_misc_01_l_*.yml`）
  - ZH: `"议会中的[ROOT.GetCountry.GetRuler.GetPrimaryRoleTitle]"`
  - EN: `"The [ROOT.GetCountry.GetRuler.GetPrimaryRoleTitle]-in-Parliament"`
- `je_panama_canal`（`game/localization/{simp_chinese,english}/canals_l_*.yml`）
  - ZH: `"修建巴拿马运河"`
  - EN: `"Construct the Panama Canal"`
- `je_ig_suppression_1`（`game/localization/{simp_chinese,english}/content_104_l_*.yml`）
  - ZH: `"稳固权力"`
  - EN: `"Securing the Power"`
- `je_chinese_concessions`（`game/localization/{simp_chinese,english}/sphere_of_influence_lobbies_great_game_l_*.yml`）
  - ZH: `"获得满洲特许权"`
  - EN: `"Acquire Manchurian Concessions"`
- `je_consolidate_persia`（`game/localization/{simp_chinese,english}/sphere_of_influence_persia_l_*.yml`）
  - ZH: `"整合波斯"`
  - EN: `"Consolidate Persia"`
- `je_sick_man_education`（`game/localization/{simp_chinese,english}/content_1_l_*.yml`）
  - ZH: `"坦齐马特：教育改革"`
  - EN: `"Tanzimat: Education Reform"`
- `je_suffragists`（`game/localization/{simp_chinese,english}/content_105_l_*.yml`）
  - ZH: `"呼吁女性选举权"`
  - EN: `"Call for Women’s Suffrage"`
- `je_the_red_scare`（`game/localization/{simp_chinese,english}/content_204_l_*.yml`）
  - ZH: `"红色恐慌"`
  - EN: `"The Red Scare"`
- `je_peru_bolivia`（`game/localization/{simp_chinese,english}/content_1_l_*.yml`）
  - ZH: `"秘鲁‑玻利维亚邦联"`
  - EN: `"The Peru-Bolivian Confederation"`
- `je_new_republic`（`game/localization/{simp_chinese,english}/content_204_l_*.yml`）
  - ZH: `"新[ROOT.GetCountry.GetCustom('brz_republic_or_state')]"`
  - EN: `"The New [ROOT.GetCountry.GetCustom('brz_republic_or_state')]"`
- `je_ce_unstable_imperium`（`original-20261030:localization/{simp_chinese,english}/replace/ce_french_empire_journals_l_*.yml`）
  - ZH: `"维持拿破仑王朝"`
  - EN: `"Maintaining the Napoleonic Dynasty"`
- `je_ce_republican_movement`（`original-20261030:localization/{simp_chinese,english}/replace/ce_french_empire_journals_l_*.yml`）
  - ZH: `"共和派在行动"`
  - EN: `"Republicans in Action"`
- `ce_cne_land_reform`（`original-20261030:localization/{simp_chinese,english}/replace/ce_cne_events_l_*.yml`）
  - ZH: `"地权革命"`
  - EN: `"Land Rights Revolution"`

---

## 2. 日志状态行（Journal Status Lines，14 条）

- `je_acw_reconstruction_status`（`game/localization/{simp_chinese,english}/acw_text_l_*.yml`）
  - ZH: `"在内战分裂后重建国家。"`
  - EN: `"Rebuild the nation after the divisive Civil War."`
- `je_dreyfus_status`（`game/localization/{simp_chinese,english}/agitators_2_l_*.yml`）
  - ZH: `"当前的案件强度为[SCOPE.GetRootScope.GetCountry.GetCustom('dynamic_dreyfus_case_strength')]"`
  - EN: `"The current strength of the case is [SCOPE.GetRootScope.GetCountry.GetCustom('dynamic_dreyfus_case_strength')]"`
- `je_government_petition_status`（`game/localization/{simp_chinese,english}/agitators_4_l_*.yml`）
  - ZH: `"[SCOPE.gsInterestGroup('government_petition_ig').GetName]请愿通过[SCOPE.sLaw('government_petition_law').GetName]。"`
  - EN: `"The [SCOPE.gsInterestGroup('government_petition_ig').GetName] are petitioning for [SCOPE.sLaw('government_petition_law').GetName] to pass."`
- `je_set_up_grain_import_status`（`game/localization/{simp_chinese,english}/content_105_l_*.yml`）
  - ZH: `"降低我们[concept_market]内的$grain$价格。"`
  - EN: `"Reduce the price of $grain$ within our [concept_market]."`
- `je_strike_promise_status`（`game/localization/{simp_chinese,english}/content_1_l_*.yml`）
  - ZH: `"通过或扩大向工会许诺的法律或机构。"`
  - EN: `"Pass the law or expand the institution that was promised to the Trade Unions."`
- `je_sick_man_syria_status`（`game/localization/{simp_chinese,english}/content_1_l_*.yml`）
  - ZH: `"针对埃及发起外交博弈会引来欧洲[Concept('concept_great_power', '$concept_great_powers|q$')]的支持。"`
  - EN: `"Starting a diplomatic play against Egypt may result in support from the European [Concept('concept_great_power', '$concept_great_powers|q$')]."`
- `je_schleswig_holstein_question_status`（`game/localization/{simp_chinese,english}/content_1_l_*.yml`）
  - ZH: `"石勒苏益格-荷尔斯泰因问题必须得到解决，如此德国才有实现统一的希望。"`
  - EN: `"The Schleswig-Holstein Question must be resolved before German unification can seriously be entertained."`
- `je_north_german_status`（`game/localization/{simp_chinese,english}/content_1_l_*.yml`）
  - ZH: `"如果我们能够成为唯一的[concept_unification_candidate]，北德意志小国将与我们合并。"`
  - EN: `"The North German minor nations will unify with us if we can become the sole [concept_unification_candidate]."`
- `central_america_breakup_status`（`game/localization/{simp_chinese,english}/content_1_l_*.yml`）
  - ZH: `"高动乱的中美洲地区可能会脱离"`
  - EN: `"Central American states with high turmoil may secede"`
- `je_the_first_carlist_war_status`（`game/localization/{simp_chinese,english}/ip4_carlist_war_l_*.yml`）
  - ZH: `"这场战争处于[concept_guerilla_war]阶段"`
  - EN: `"The war is in the [concept_guerilla_war] Phase"`
- `je_cuba_neutral_status_desc`（`game/localization/{simp_chinese,english}/ip4_cuba_l_*.yml`）
  - ZH: `"通往自由的道路尚未确定"`
  - EN: `"The path to freedom is undecided"`
- `je_spanish_new_world_dummy_status_desc`（`game/localization/{simp_chinese,english}/ip4_spain_l_*.yml`）
  - ZH: `"新大陆的命运悬而未决。"`
  - EN: `"The Fate of the New World has yet to be decided."`
- `je_five_year_plan_drafting_status`（`game/localization/{simp_chinese,english}/ip5_04_l_*.yml`）
  - ZH: `"起草#v $je_five_year_plan$#!（剩余[ROOT.GetCountry.MakeScope.Var('five_year_plan_drafting_var').GetValue|v0]个月）"`
  - EN: `"Drafting #v $je_five_year_plan$#! ([ROOT.GetCountry.MakeScope.Var('five_year_plan_drafting_var').GetValue|v0] months remaining)"`
- `je_ce_subpress_republican_movement_desc`（`original-20261030:localization/{simp_chinese,english}/replace/ce_french_empire_journals_l_*.yml`）
  - ZH: `"共和派呼声达到#r 100%#!后，我们将会失去大量稳定度"`
  - EN: `"When Republican Cry reaches #r 100%#!, we will lose a large amount of stability"`

---

## 3. 进度条名、条面（顶层 `desc` / `second_desc`）与周期明细行（16 条）

- `austrian_neo_absolutism_constitutional_pressure_progress_bar_desc`［单边条顶层 `desc`］（`game/localization/{simp_chinese,english}/ip3_austria_hungary_l_*.yml`）
  - ZH: `"[concept_austrian_constitutional_pressure]：#v [JournalEntry.GetCurrentBarProgress(ScriptedProgressBar.Self)|%]#!（[JournalEntry.GetCurrentBarValue(ScriptedProgressBar.Self)|1]/100）"`
  - EN: `"[concept_austrian_constitutional_pressure]: #v [JournalEntry.GetCurrentBarProgress(ScriptedProgressBar.Self)|%]#! ([JournalEntry.GetCurrentBarValue(ScriptedProgressBar.Self)|1]/100)"`
- `grunderzeit_progress_bar`［条名 `name`］（`game/localization/{simp_chinese,english}/ip3_austria_hungary_l_*.yml`）
  - ZH: `"奠基时代"`
  - EN: `"Gründerzeit"`
- `grunderzeit_progress_bar_desc`［单边条顶层 `desc`］（`game/localization/{simp_chinese,english}/ip3_austria_hungary_l_*.yml`）
  - ZH: `"近期达成[Concept('concept_gdp', '$concept_gdp_short|q$')]目标：#v [JournalEntry.GetCurrentBarValue(ScriptedProgressBar.Self)|0]/4#!"`
  - EN: `"Recent [Concept('concept_gdp', '$concept_gdp_short|q$')] Goals Met: #v [JournalEntry.GetCurrentBarValue(ScriptedProgressBar.Self)|0]/4#!"`
- `rlit_prestige_bar`［条名 `name`］（`game/localization/{simp_chinese,english}/rlit_l_*.yml`）
  - ZH: `"文学声望"`
  - EN: `"Literary Prestige"`
- `rlit_prestige_bar_desc`［单边条顶层 `desc`］（`game/localization/{simp_chinese,english}/rlit_l_*.yml`）
  - ZH: `"文学声望：#v [JournalEntry.GetCurrentBarValue(ScriptedProgressBar.Self)|0]#!/[ScriptedProgressBar.GetMaxValue|0]"`
  - EN: `"Literary Prestige: #v [JournalEntry.GetCurrentBarValue(ScriptedProgressBar.Self)|0]#!/[ScriptedProgressBar.GetMaxValue|0]"`
- `je_rus_prov_gov_bar_desc`［单边条顶层 `desc`］（`game/localization/{simp_chinese,english}/ip5_07_l_*.yml`）
  - ZH: `"稳定度：（[JournalEntry.GetCurrentBarValue(ScriptedProgressBar.Self)]/60）"`
  - EN: `"Stability: ([JournalEntry.GetCurrentBarValue(ScriptedProgressBar.Self)]/60)"`
- `bularia_military_progress_bar_desc`［单边条顶层 `desc`］（`game/localization/{simp_chinese,english}/ip3_bulgaria_l_*.yml`）
  - ZH: `"[concept_army_power_projection]：[SCOPE.GetRootScope.GetCountry.GetArmyPowerProjection|0]/1000"`
  - EN: `"[concept_army_power_projection]: [SCOPE.GetRootScope.GetCountry.GetArmyPowerProjection|0] / 1000"`
- `je_the_first_carlist_war_score_bar_desc`［双边条左端 `desc`］（`game/localization/{simp_chinese,english}/ip4_carlist_war_l_*.yml`）
  - ZH: `"克里斯蒂娜派分数：[GetGlobalVariable('spa_carlist_war_score').GetValue|v0]"`
  - EN: `"Cristino Score: [GetGlobalVariable('spa_carlist_war_score').GetValue|v0]"`
- `je_the_first_carlist_war_score_bar_second_desc`［双边条右端 `second_desc`］（`game/localization/{simp_chinese,english}/ip4_carlist_war_l_*.yml`）
  - ZH: `"卡洛斯派分数：[GetGlobalVariable('spc_carlist_war_score').GetValue|v0]"`
  - EN: `"Carlist Score: [GetGlobalVariable('spc_carlist_war_score').GetValue|v0]"`
- `rlit_freedom_bar_desc`［双边条左端 `desc`］（`game/localization/{simp_chinese,english}/rlit_l_*.yml`）
  - ZH: `"审查：#v [JournalEntry.GetCurrentBarProgress(ScriptedProgressBar.Self)|%]#!（[JournalEntry.GetCurrentBarValue(ScriptedProgressBar.Self)|1]/100）"`
  - EN: `"Censorship: #v [JournalEntry.GetCurrentBarProgress(ScriptedProgressBar.Self)|%]#! ([JournalEntry.GetCurrentBarValue(ScriptedProgressBar.Self)|1]/100)"`
- `rlit_freedom_bar_second_desc`［双边条右端 `second_desc`］（`game/localization/{simp_chinese,english}/rlit_l_*.yml`）
  - ZH: `"自由"`
  - EN: `"Freedom"`
- `austrian_neo_absolutism_interest_groups_opposing`［周期增减明细 `desc`］（`game/localization/{simp_chinese,english}/ip3_austria_hungary_l_*.yml`）
  - ZH: `"反对[GetLawType('law_autocracy').GetName]的[Concept('concept_interest_group','$concept_interest_groups|q$')]的[concept_clout]"`
  - EN: `"[concept_clout] of [Concept('concept_interest_group','$concept_interest_groups|q$')] opposing [GetLawType('law_autocracy').GetName]"`
- `ryukyu_influence_progress_china_dominant_navy`［周期增减明细 `desc`］（`game/localization/{simp_chinese,english}/ep2_01_l_*.yml`）
  - ZH: `"中国拥有比日本更高的[concept_naval_power_projection]"`
  - EN: `"China has greater [concept_naval_power_projection] than Japan"`
- `ce_monarchists_bonapartist_stability_progress_bar_name`［条名 `name`］（`original-20261030:localization/{simp_chinese,english}/replace/ce_french_empire_journals_l_*.yml`）
  - ZH: `"王朝稳定度"`
  - EN: `"Dynastic Stability"`
- `ce_polish_reconquest_energy_bar_desc`［单边条顶层 `desc`］（`original-20261030:localization/{simp_chinese,english}/replace/ce_poland_l_*.yml`）
  - ZH: `"复国运动进度: [JournalEntry.GetCurrentBarValue(ScriptedProgressBar.Self)|0]/100"`
  - EN: `"Movement strength: [JournalEntry.GetCurrentBarValue(ScriptedProgressBar.Self)|0]/100"`
- `ce_incor_state_avg_sol`［周期增减明细 `desc`］（`original-20261030:localization/{simp_chinese,english}/replace/ce_french_empire_journals_l_*.yml`）
  - ZH: `"#b 已整合#!地区的[concept_sol]"`
  - EN: `"[concept_sol] in #b Incorporated#! States"`

---

## 4. 按钮名（Scripted Button Names，15 条）

- `je_the_balkan_league_invite_vassals_button`（`game/localization/{simp_chinese,english}/ip3_serbia_l_*.yml`）
  - ZH: `"扩大同盟"`
  - EN: `"Expand the league"`
- `je_colonial_administration_button_senegal`（`game/localization/{simp_chinese,english}/content_3_l_*.yml`）
  - ZH: `"在[SCOPE.sStateRegion('senegal_region_scope').GetStrategicRegion.GetName]建立殖民地"`
  - EN: `"Establish Colony in [SCOPE.sStateRegion('senegal_region_scope').GetStrategicRegion.GetName]"`
- `je_cuba_independence_war`（`game/localization/{simp_chinese,english}/ip4_cuba_l_*.yml`）
  - ZH: `"准备开战"`
  - EN: `"Prepare for War"`
- `je_state_and_revolution_bourgeois_specialists_button_name`（`game/localization/{simp_chinese,english}/ip5_04_l_*.yml`）
  - ZH: `"雇佣资产阶级专家"`
  - EN: `"Employ Bourgeois Specialists"`
- `je_five_year_plan_reduce_objectives_button_name`（`game/localization/{simp_chinese,english}/ip5_04_l_*.yml`）
  - ZH: `"降低经济目标"`
  - EN: `"Reduce Economic Objectives"`
- `bonapartist_button`（`game/localization/{simp_chinese,english}/agitators_3_l_*.yml`）
  - ZH: `"鼓励波拿巴派"`
  - EN: `"Encourage Bonapartists"`
- `je_positivist_movement_embrace_positivism_button`（`game/localization/{simp_chinese,english}/content_204_l_*.yml`）
  - ZH: `"推动实证主义哲学"`
  - EN: `"Sponsor Positivist Philosophy"`
- `je_the_grand_collapse_bribe_politicians_button`（`game/localization/{simp_chinese,english}/ip3_serbia_l_*.yml`）
  - ZH: `"游说重要人士"`
  - EN: `"Lobby Notables"`
- `golden_law_button`（`game/localization/{simp_chinese,english}/brazil_2_l_*.yml`）
  - ZH: `"出台黄金法"`
  - EN: `"Issue the Golden Law"`
- `je_slave_trade_end_suppression_button`（`game/localization/{simp_chinese,english}/brazil_2_l_*.yml`）
  - ZH: `"允许无节制的奴隶贸易"`
  - EN: `"Allow Unchecked Slave Trading"`
- `je_consolidate_afghanistan_amu_darya_line`（`game/localization/{simp_chinese,english}/sphere_of_influence_lobbies_great_game_l_*.yml`）
  - ZH: `"提议以阿姆河为界"`
  - EN: `"Propose Amu Darya Line"`
- `je_consolidate_afghanistan_offer_compensation`（`game/localization/{simp_chinese,english}/sphere_of_influence_lobbies_great_game_l_*.yml`）
  - ZH: `"提供补偿"`
  - EN: `"Offer Compensation"`
- `ce_french_republican_hit_economy`（`original-20261030:localization/{simp_chinese,english}/replace/ce_french_empire_journals_l_*.yml`）
  - ZH: `"秘密集资"`
  - EN: `"Secret Fundraising"`
- `ce_french_freeze_republican_movement_with_institution_1`（`original-20261030:localization/{simp_chinese,english}/replace/ce_french_empire_journals_l_*.yml`）
  - ZH: `"颁布警务津贴"`
  - EN: `"Issue Policing Subsidies"`
- `ce_french_against_dynasty_button`（`original-20261030:localization/{simp_chinese,english}/replace/ce_french_empire_journals_l_*.yml`）
  - ZH: `"向共和进发"`
  - EN: `"March Towards the Republic"`

---

## 5. 按钮效果与条件提示（含冷却、一次性、可用条件的说法，16 条）

- `SCRIPTED_BUTTON_IS_ON_COOLDOWN_DESC`［引擎原生 `cooldown` 自动提示］（`game/localization/{simp_chinese,english}/interfaces_l_*.yml`）
  - ZH: `"@red_cross!冷却至[Date.GetString|v]"`
  - EN: `"@red_cross! On cooldown until [Date.GetString|v]"`
- `migration_button_cooldown_tt`［`possible` 变量冷却提示］（`game/localization/{simp_chinese,english}/brazil_1_l_*.yml`）
  - ZH: `"在过去#Bold 5#!年内没有使用过该行动"`
  - EN: `"Has not used this action in the last #Bold 5#! years"`
- `je_the_balkan_league_muster_button_cooldown_tt`［`possible` 变量冷却提示］（`game/localization/{simp_chinese,english}/ip3_serbia_l_*.yml`）
  - ZH: `"在过去#bold 6年#!内未使用该决议。"`
  - EN: `"Has not used this decision in the past #bold six years#!."`
- `danubian_federation_button_cooldown_tt`［`possible` 行为冷却提示］（`game/localization/{simp_chinese,english}/ip3_misc_01_l_*.yml`）
  - ZH: `"在过去#v 180天#!内#b 未#!整合过[concept_culture]"`
  - EN: `"Has #b not#! integrated a [concept_culture] in the past #v 180 days#!"`
- `slave_trade_button_cooldown_tt`［`possible` 频率冷却提示］（`game/localization/{simp_chinese,english}/brazil_2_l_*.yml`）
  - ZH: `"我们只能每#variable 2#!年改变一次立场。"`
  - EN: `"We may only change our stance every #variable 2#! years."`
- `cooldown_year_tt`［`effect` 复可用提示］（`game/localization/{simp_chinese,english}/content_204_l_*.yml`）
  - ZH: `"#bold 实证主义舞台#!决议将在#bold 一年#!后再次可用"`
  - EN: `"The #bold Positive Stage#! decisions will become available again in #bold one year#!"`
- `not_already_used_this_interaction_tt`［`possible` 一次性提示］（`game/localization/{simp_chinese,english}/ip3_misc_01_l_*.yml`）
  - ZH: `"#b 未#!使用过该互动"`
  - EN: `"Has #b not#! already used this interaction"`
- `already_asked_for_extension_tt`［`possible` 一次性提示］（`game/localization/{simp_chinese,english}/agitators_4_l_*.yml`）
  - ZH: `"尚未请求延期"`
  - EN: `"Has not already asked for an extension"`
- `cannot_choose_bonapartist_twice_tt`［`possible` 禁二次切换提示］（`game/localization/{simp_chinese,english}/agitators_3_l_*.yml`）
  - ZH: `"你不能多次转到鼓励波拿巴派"`
  - EN: `"You cannot switch to encourage Bonapartists more than once"`
- `five_year_plan_agriculture_price_tt`［`possible` 市场价格条件］（`game/localization/{simp_chinese,english}/ip5_04_l_*.yml`）
  - ZH: `"我们[concept_market]的[GetGoods('grain').GetName]#b 不#!高于[concept_base_price]"`
  - EN: `"[GetGoods('grain').GetName] is #b not#! above [concept_base_price] in our [concept_market]"`
- `federalization_was_signed_tt`［`possible` 立法前置条件］（`game/localization/{simp_chinese,english}/ip3_misc_01_l_*.yml`）
  - ZH: `"#b 联邦化#!已被[ROOT.GetCountry.GetAdjectiveNoFlag]议会签署成为法律"`
  - EN: `"#b Federalization#! has been signed into law by the [ROOT.GetCountry.GetAdjectiveNoFlag] Diet"`
- `je_five_year_plan_reduce_objectives_button_tt_3`［`effect` 嵌入 `$键名$` 效果］（`game/localization/{simp_chinese,english}/ip5_04_l_*.yml`）
  - ZH: `"完成#v $je_five_year_plan$#!的#bold 奖励#!将#r 减半#!"`
  - EN: `"The #bold rewards#! for completing #v $je_five_year_plan$#! will be #r halved#!"`
- `bonapartist_progress_increase_10_tt`［`effect` 进度增减提示］（`game/localization/{simp_chinese,english}/agitators_1_l_*.yml`）
  - ZH: `"#bold 波拿巴派#!的#bold 进度#!#bold 提升#!#variable 10#!点"`
  - EN: `"#bold Increases#! the #bold Progress#! of the #bold Bonapartists#! by #variable 10#!"`
- `highveld_offer_griqua_confederation_effect_tt`［`effect` 吞并结果提示］（`game/localization/{simp_chinese,english}/content_2_l_*.yml`）
  - ZH: `"[ROOT.GetCountry.GetNameNoFlag]会吞并一个相邻[SCOPE.sCulture('griqua_culture').GetName]国家"`
  - EN: `"[ROOT.GetCountry.GetNameNoFlag] will annex a neighboring [SCOPE.sCulture('griqua_culture').GetName] country"`
- `ce_adult_monarch`［`possible` 君主条件］（`original-20261030:localization/{simp_chinese,english}/replace/ce_french_empire_journals_l_*.yml`）
  - ZH: `"统治者成年且非摄政"`
  - EN: `"Ruler is an adult and not a regent"`
- `ce_orl_law_request_trade`［`possible` 法律条件］（`original-20261030:localization/{simp_chinese,english}/replace/ce_french_empire_journals_l_*.yml`）
  - ZH: `"没有[GetLawType('law_free_trade').GetName]"`
  - EN: `"Does not have [GetLawType('law_free_trade').GetName]"`

---

## 6. 修正名（Static Modifier Names，15 条）

- `modifier_ryukyu_rivalry_secured_neutrality`（`game/localization/{simp_chinese,english}/ep2_ryukyu_rivalry_l_*.yml`）
  - ZH: `"确保中立"`
  - EN: `"Secured Neutrality"`
- `modifier_consulted_headsmen`（`game/localization/{simp_chinese,english}/ep2_02_l_*.yml`）
  - ZH: `"村庄特许"`
  - EN: `"Village Concessions"`
- `modifier_military_industrial_supply_chain`（`game/localization/{simp_chinese,english}/ep2_04_l_*.yml`）
  - ZH: `"供应链保障者"`
  - EN: `"Guarantors of the Supply Chain"`
- `bowed_to_hunger_strike`（`game/localization/{simp_chinese,english}/ip2_misc_03_l_*.yml`）
  - ZH: `"向绝食抗议低头"`
  - EN: `"Bowed to Hunger Strike"`
- `utilitarian_malus`（`game/localization/{simp_chinese,english}/ip2_misc_02_l_*.yml`）
  - ZH: `"破碎的许诺"`
  - EN: `"Broken Promises"`
- `modifier_disapproving_of_unqualified_autocracy`（`game/localization/{simp_chinese,english}/ip3_austria_hungary_l_*.yml`）
  - ZH: `"反对不受约束的专制"`
  - EN: `"Opposing Unfettered Autocracy"`
- `modifier_revolutionary_king`（`game/localization/{simp_chinese,english}/ip3_austria_hungary_l_*.yml`）
  - ZH: `"弗里吉亚王冠"`
  - EN: `"The Phrygian Crown"`
- `modifier_citizenship_compromises`（`game/localization/{simp_chinese,english}/ip3_misc_01_l_*.yml`）
  - ZH: `"受保护的贵族头衔"`
  - EN: `"Protected Noble Titles"`
- `modifier_entrenchment_of_local_power`（`game/localization/{simp_chinese,english}/ip4_spain_l_*.yml`）
  - ZH: `"孤立的权力中心"`
  - EN: `"Isolated Power Centers"`
- `modifier_spanish_infamy_reduction`（`game/localization/{simp_chinese,english}/ip4_spain_l_*.yml`）
  - ZH: `"新大陆外交倡议"`
  - EN: `"New World Diplomatic Initiatives"`
- `spc_state_fueros_restored`（`game/localization/{simp_chinese,english}/ip4_carlist_war_l_*.yml`）
  - ZH: `"恢复巴斯克法权"`
  - EN: `"Basque Fueros Restored"`
- `modifier_reformed_captaincy_general`（`game/localization/{simp_chinese,english}/ip4_spain_l_*.yml`）
  - ZH: `"改革都督府"`
  - EN: `"Reformed Captaincy General"`
- `FRA_ce_french_internal_victory`（`original-20261030:localization/{simp_chinese,english}/replace/ce_french_empire_journals_l_*.yml`）
  - ZH: `"拿破仑繁荣"`
  - EN: `"Napoleonic Prosperity"`
- `CNE_land_draft_debuff`（`original-20261030:localization/{simp_chinese,english}/replace/ce_cne_events_l_*.yml`）
  - ZH: `"军功集团把握地权"`
  - EN: `"Land Rights Held by the Military Merit Bloc"`
- `USM_change_of_wind`（`original-20261030:localization/{simp_chinese,english}/replace/ce_usm_events_l_*.yml`）
  - ZH: `"瓜分政治遗产"`
  - EN: `"Partitioning the Political Inheritance"`

---

## 7. 事件标题（Event Titles，15 条）

- `exiles_more_events.2.t`（`game/localization/{simp_chinese,english}/agitators_1_l_*.yml`）
  - ZH: `"有争议的干预措施"`
  - EN: `"Debatable Intervention"`
- `bp1_patagonia.1.t`（`game/localization/{simp_chinese,english}/brazil_1_l_*.yml`）
  - ZH: `"一个不可能的王国"`
  - EN: `"An Unlikely Kingdom"`
- `expedition_events.504.t`（`game/localization/{simp_chinese,english}/content_101_l_*.yml`）
  - ZH: `"探险队开拔"`
  - EN: `"The Expedition Embarks"`
- `prohibition.3.t`（`game/localization/{simp_chinese,english}/content_104_l_*.yml`）
  - ZH: `"对生意不利"`
  - EN: `"Bad for Business"`
- `africa_colonial_events.55.t`（`game/localization/{simp_chinese,english}/content_105_l_*.yml`）
  - ZH: `"不可信的宣称"`
  - EN: `"A Dubious Claim"`
- `1848.4.t`（`game/localization/{simp_chinese,english}/content_1_l_*.yml`）
  - ZH: `"人民之春"`
  - EN: `"The Springtime of the Peoples"`
- `monarchy_law_events.1.t`（`game/localization/{simp_chinese,english}/content_2_l_*.yml`）
  - ZH: `"众望所归"`
  - EN: `"Popular Acclamation"`
- `russia_monarchy.4.t`（`game/localization/{simp_chinese,english}/content_304_l_*.yml`）
  - ZH: `"亚历山大三世登基"`
  - EN: `"The Accession of Alexander III"`
- `tanzimat_events.2.t`（`game/localization/{simp_chinese,english}/content_3_l_*.yml`）
  - ZH: `"奥斯曼土地法"`
  - EN: `"An Ottoman Land Code"`
- `meiji.14.t`（`game/localization/{simp_chinese,english}/ep2_sakoku_l_*.yml`）
  - ZH: `"维新一场空"`
  - EN: `"The Empty Restoration"`
- `hungary_events.8.t`（`game/localization/{simp_chinese,english}/ip3_austria_hungary_l_*.yml`）
  - ZH: `"特兰西瓦尼亚叛乱"`
  - EN: `"Transylvanian Revolt"`
- `fra_unrest.4.t`（`original-20261030:localization/{simp_chinese,english}/replace/ce_french_empire_journals_l_*.yml`）
  - ZH: `"异梦同床"`
  - EN: `"Strange Bedfellows"`
- `fra_unrest.10.t`（`original-20261030:localization/{simp_chinese,english}/replace/ce_french_empire_journals_l_*.yml`）
  - ZH: `"一篇来自[SCOPE.sCharacter('partisan_character').GetFullName]的诘问"`
  - EN: `"A Question from [SCOPE.sCharacter('partisan_character').GetFullName]"`
- `flavorCNE.12.t`（`original-20261030:localization/{simp_chinese,english}/replace/ce_cne_events_l_*.yml`）
  - ZH: `"牧仲棠逝世"`
  - EN: `"Death of Mu Zhongtang"`
- `flavorUSM.1.t`（`original-20261030:localization/{simp_chinese,english}/replace/ce_usm_events_l_*.yml`）
  - ZH: `"百年明祚终难延"`
  - EN: `"A Century of Ming Fortune Nears Its End"`

---

## 8. 事件选项名（Event Option Names，15 条）

- `technocracy.1.a`（`game/localization/{simp_chinese,english}/agitators_3_l_*.yml`）
  - ZH: `"一次公共救助应该能解决这个问题。"`
  - EN: `"A public bailout will resolve the matter."`
- `coup_aftermath_events.3.b`（`game/localization/{simp_chinese,english}/agitators_4_l_*.yml`）
  - ZH: `"派代表安抚他们。"`
  - EN: `"Send a representative to reassure them."`
- `historical_agitators.10.b`（`game/localization/{simp_chinese,english}/agitators_4_l_*.yml`）
  - ZH: `"一个失败的亲王能做什么？"`
  - EN: `"What could a failed prince do?"`
- `agitator_legal_events.15.a`（`game/localization/{simp_chinese,english}/agitators_6_l_*.yml`）
  - ZH: `"给印刷商送去更正的内容。"`
  - EN: `"Send a correction to the printers."`
- `caucasuswar.5.b`（`game/localization/{simp_chinese,english}/caucasus_l_*.yml`）
  - ZH: `"这一措施将使山区永远无法治理。"`
  - EN: `"This measure will make the mountains forever ungovernable."`
- `council_republic_law_events.2.b`（`game/localization/{simp_chinese,english}/content_101_l_*.yml`）
  - ZH: `"我们需要停止这种事。"`
  - EN: `"We need to shut this down."`
- `welfare_laws.10.a`（`game/localization/{simp_chinese,english}/content_105_l_*.yml`）
  - ZH: `"这项提案是关于分享财富，不是减少财富。"`
  - EN: `"This proposal is about sharing the wealth, not diminishing it."`
- `oregon.4.a`（`game/localization/{simp_chinese,english}/content_1_l_*.yml`）
  - ZH: `"要是他们不愿意拱手送出，那我们就只能用武力豪夺了。"`
  - EN: `"If they will not hand it over, we will seize it by force."`
- `german_unification.3.a`（`game/localization/{simp_chinese,english}/content_1_l_*.yml`）
  - ZH: `"任命俾斯麦为首相。"`
  - EN: `"Appoint Bismarck as Chancellor."`
- `poland_events.2.c`（`game/localization/{simp_chinese,english}/content_3_l_*.yml`）
  - ZH: `"立即召集宪兵。"`
  - EN: `"Call up the gendarmes, promptly."`
- `healthcare_laws.2.a`（`game/localization/{simp_chinese,english}/content_4_l_*.yml`）
  - ZH: `"从税金中扣除。"`
  - EN: `"Take it from the tax funds."`
- `fra_unrest.4.a`（`original-20261030:localization/{simp_chinese,english}/replace/ce_french_empire_journals_l_*.yml`）
  - ZH: `"若要摧毁建制，当求各方团结一致。"`
  - EN: `"To destroy the establishment, all parties must unite."`
- `fra_unrest.16.1`（`original-20261030:localization/{simp_chinese,english}/replace/ce_french_empire_journals_l_*.yml`）
  - ZH: `"有人要被畏罪自杀了。"`
  - EN: `"Someone is about to 'commit suicide' to escape punishment."`
- `flavorCNE.6.2`（`original-20261030:localization/{simp_chinese,english}/replace/ce_cne_events_l_*.yml`）
  - ZH: `"惩处相关人员"`
  - EN: `"Punish all responsible parties"`
- `flavorCNE.13.2`（`original-20261030:localization/{simp_chinese,english}/replace/ce_cne_events_l_*.yml`）
  - ZH: `"南方未定，西秦扰攘。当立长君！"`
  - EN: `"The south is unsettled and Western Qin still stirs. A mature ruler must be enthroned!"`
