# 本 MOD 修改的原版文件

> 何时读：游戏更新时复查与原版同名的副本；新增或撤回同名副本时。不必读：只改本 MOD 自有文件。重新生成：`python tools/lookup/vanilla_overrides.py`（见 [tools.md](../references/tools.md)）。

对照 Victoria 3 1.15.3，Steam build 27028128。文件夹从 MOD 根目录或原版 `game/` 起算，拼上文件名即可定位双方文件。

新增、撤回同名副本，或完成版本迁移时，按源目录中的运行文件与本机原版重新比对，并同步技能副本。独立文件中的 `REPLACE:` 按覆盖的定义另行比对；例如秀全的通用选人条件对应 `common/scripted_triggers/00_ep2_victoria_scripted_triggers.txt` 中的 `character_is_valid_for_events`。

## 科举投票制涉及的单条原版覆盖（1.15.3 已核：四个原版对象在 1.15.2、1.15.3 均未改动）

| 原版文件 | 单条覆盖键 | MOD 文件 | 复查内容 |
| --- | --- | --- | --- |
| `common/laws/00_distribution_of_power.txt` | `law_wealth_voting` | `common/laws/nesnd_keju_voting_overrides.txt` | 保留原版整条，仅加文化、实业家与现行法显隐 |
| `common/laws/02_rights_of_women.txt` | `law_womens_suffrage` | `common/laws/nesnd_keju_voting_overrides.txt` | 解锁清单加入科举 |
| `common/amendments/00_amendments_historical_04.txt` | `amendment_electoral_clientelism`、`amendment_tradition_of_free_elections` | `common/amendments/nesnd_keju_voting_overrides.txt` | 两条适用法律清单分别加入科举 |
| `common/scripted_triggers/00_ep2_victoria_scripted_triggers.txt` | `country_is_abolishing_bakufu` | `common/scripted_triggers/nesnd_keju_voting.txt` | 废除幕府的颁布判断加入科举 |

## AI 触发器的单条原版覆盖（1.15.3 已核，2026-11-14 由同名副本改来）

MOD 不再放原版 `common/scripted_triggers/00_ai_triggers.txt` 的同名副本。MOD 文件 `common/scripted_triggers/ce_ai_triggers.txt` 用 `REPLACE:` 只替换下面 4 个键，原版其余 71 个触发器照常加载。版本更新时，把这 4 个键与新原版逐条比对，再把 MOD 的改动合并进去。

| 单条覆盖键 | 与原版的差异 |
| --- | --- |
| `ai_has_reasons_to_not_oppose_law` | `imposed_law ?= scope:law`（原版写的是 `scope:law.type`） |
| `ai_has_enact_weight_modifier_journal_entries` | 东学党三条法律直接按法律类型比较 |
| `has_je_conquest_reason` | 昭昭天命加南北大垣两州；阿拉斯加改为 `nesnd_is_aixue_state`；加勃利 |
| `has_je_subjugation_reason` | 加勃利 |

## 开局数据不跟原版（作者 2026-11-19）

`common/history/` 下的同名副本（开局建筑、国家开局设置、城市中心生产方式、开局贸易）承载 MOD 的架空格局。版本更新时原版改了这些文件，**不合入原版的开局数据**，只合入其中的机制性改动（例如对新机制必需的写法）。开局贸易 `common/history/trade/00_historical_trade.txt` 全部注释、保留空的 `TRADE = { }`，不能删，删了原版表会加载。其余仍保留的同名副本（AI、战略区、地理区、战争目标、GUI、地图等，见下文清单）版本更新时照常三方合并；支持关键字的文件夹不再新建同名副本（references/project-editing.md）。

## 其他用 `REPLACE:` 覆盖、1.15.2 原版改过的对象（2026-11-19 迁移时逐个比对）

| 原版对象（文件） | MOD 文件 | 1.15.2 的处理 |
| --- | --- | --- |
| `subject_type_tributary`、`_dominion`、`_protectorate`、`_puppet`（`common/subject_types/00_subject_types.txt`） | `common/subject_types/ce_subject_types.txt` |  |
| `company_foochow_arsenal`（`common/company_types/00_companies_china.txt`） | `common/company_types/nesnd_fujian_company_location_overrides.txt` | 原版 `possible` 加「福建已并入」，MOD 照加，州为北福建 |
| `je_the_eastern_border_treaty_of_beijing`、`_russia_chuguchak_protocol`、`_treaty_of_aigun`（`common/scripted_buttons/04_russia_buttons.txt`） | `common/scripted_buttons/nesnd_rus_regional_compat.txt` | `possible` 两边都改，保留 MOD。所属日志 `je_the_eastern_border`（`common/journal_entries/nesnd_rus_regional_compat.txt`）作者 2026-11-19 定为停用，按钮不出现 |
| `je_tp_tsar_gendarme_of_europe`（`common/journal_entries/08_tsarpoints.txt`） | `common/journal_entries/CE_08_tsar_gendarme_disabled.txt` | MOD 已停用，原版只改地图配色，不跟 |
| `je_great_game_control`（`common/journal_entries/00_player_objectives_great_game.txt`） | `common/journal_entries/nesnd_disable_great_game.txt` | MOD 为停用空壳，不跟 |

## 用 `REPLACE:`/`INJECT:` 覆盖、1.15.3 原版改过的对象（2026-12-04 迁移时逐个比对）

| 原版对象（文件） | MOD 文件 | 1.15.3 的处理 |
| --- | --- | --- |
| `law_chiefdom`、`law_colonial_administration`、`law_theocracy`、`law_corporate_state`（`common/laws/00_governance_principles.txt`） | `common/laws/nesnd_sha_governance_lock.txt` | 登莱解锁条件保留 |
| `law_peasant_proprietorship`（`common/laws/01_land_reform.txt`） | `common/laws/nesnd_cne_ai_agenda_overrides.txt` |  |
| `guarantee_independence`（`common/treaty_articles/02_guarantee_independence.txt`） | `common/treaty_articles/nesnd_egypt_guarantee_overrides.txt` |  |
| `law_religious_schools`（`common/laws/01_education_system.txt`） | `common/laws/nesnd_education_system.txt` | MOD 只 `INJECT` 了 `is_visible` |
| `law_presidential_republic`（`common/laws/00_governance_principles.txt`） | `common/laws/nesnd_sha_governance_lock.txt` | 定义照原版，MOD 只 `INJECT` 了 `modifier` 一键：`state_decree_cost_mult = -0.15`（作者 2026-12-29） |

## 远南开局日志涉及的单条原版覆盖（2026-12-18，对照 1.15.3）

| 原版对象（文件） | MOD 文件 | 改了什么 |
| --- | --- | --- |
| `law_homesteading`（`common/laws/01_land_reform.txt`） | `common/laws/nesnd_land_reform.txt` | 整条照原版，`is_visible` 加「没有私有化屯垦卫所、不是远南」 |
| `law_interventionism`、`law_laissez_faire`（`common/laws/01_economic_system.txt`） | `common/laws/nesnd_economic_system_overrides.txt` | 整条照原版，各加 `can_enact`：农本主义带修正案 `amendment_nesnd_yn_agrarian_capitalism` 时不能改行 |
| `law_peasant_proprietorship`（已有覆盖） | `common/laws/nesnd_cne_ai_agenda_overrides.txt` | `is_visible` 再加「没有私有化屯垦卫所、不是远南」 |
| `law_guild_system`（`common/laws/02_labour_associations.txt`） | `common/laws/nesnd_labour_associations.txt` | MOD 只 `INJECT` 了 `is_visible`：远南只在已施行行会制度时显示，其余时候由法治主义代替（作者 2026-12-27） |
| `ai_has_reasons_to_not_oppose_law`、`ai_has_enact_weight_modifier_journal_entries`（已有覆盖） | `common/scripted_triggers/ce_ai_triggers.txt` | 各加 `nesnd_yn_ai_wants_petition_law = yes` |
| `building_manor_house`（`common/buildings/11_private_infrastructure.txt`） | `common/buildings/nesnd_consumer_industries.txt`，`REPLACE:` 整条 | `investment_scores` 加 `bg_light_industry` 一项，`bg_mining` 加条件分：施行私有化屯垦卫所时各 0.5 |

## 法律变体补进原版名单（2026-12-20，对照 1.15.3）

原版的 `has_law`、`is_enacting_law` 和生产方式、修正案、法律的名单只认写出来的法律，不认 `parent =` 变体（原版把宅地法逐个写进这些地方）。MOD 变体要和父法律同样生效时，把变体补进这些单条覆盖。原版这几条改动时，照新原版重抄，再补上变体。调查见工作台 `reports/2026-12-20-law-variants/`。

| 原版文件 | 单条覆盖键 | MOD 文件 | 复查内容 |
| --- | --- | --- | --- |
| `common/production_methods/04_plantations.txt` | `worker_exploitation_sugar`、`_coffee`、`_cotton`、`_dye`、`_banana`、`_tea`、`_rubber`、`_tobacco` | `common/production_methods/nesnd_rice_harvesting.txt` | 禁用名单在农民产权之后加国有土地 |
| `common/production_methods/12_subsistence.txt` | `pm_peasant_proprietorship_building_subsistence` | `common/production_methods/nesnd_rice_harvesting.txt` | 解锁名单加国有土地 |
| `common/pop_types/farmers.txt` | `farmers` | `common/pop_types/nesnd_pop_type_overrides.txt` | 政治参与的农民产权 ×1.25 改为农民产权或国有土地 |
| `common/laws/01_economic_system.txt` | `law_laissez_faire` | `common/laws/nesnd_economic_system_overrides.txt` | 禁用名单加法治主义（该条覆盖原已存在） |

## 附属类型藩属国、自治军政府涉及的单条原版覆盖（2026-12-23，对照 1.15.3）

新类型 `subject_type_nesnd_fanshu`、`subject_type_nesnd_junta`（协定 `nesnd_fanshu`、`nesnd_junta`）在原版按名字列附属类型的名单里照自治领算。下列覆盖都是 `REPLACE:` 整条照原版，只有「改了什么」一栏不同；原版改动时，照新原版重抄，再补上这一栏。

| 原版对象（文件） | MOD 文件 | 改了什么 |
| --- | --- | --- |
| `diplomatic_play_has_no_relations_blocker_with_overlord`（`common/scripted_triggers/00_scripted_triggers.txt`） | `common/scripted_triggers/ce_scripted_triggers.txt` | 两段 `limit` 各加一个 `NOT`：发起国是藩属国或自治军政府、且与目标同一个直属宗主时，不查与宗主的关系 |
| `can_impose_law_default`（`common/scripted_triggers/00_scripted_triggers.txt`） | `common/scripted_triggers/ce_scripted_triggers.txt` | 宗主能强加法律的附属类型加两个新类型 |
| `remove_subject_diplomatic_pact`（`common/scripted_effects/00_scripted_effects.txt`） | `common/scripted_effects/ce_scripted_effects.txt` | 在 `dominion` 一段之后照样加两段，解除两份新协定 |
| `pro_overlord_lobby_starting_appeasement`、`anti_overlord_lobby_starting_appeasement`（`common/script_values/lobby_values.txt`） | `common/script_values/nesnd_south.txt` | 含自治领的 `OR` 各加两个新类型 |
| `liberty_desire_weekly_change`（`common/script_values/00_diplomacy_values.txt`） | `common/script_values/nesnd_south.txt` | 约 1000 行，只加 4 行：`#prestige` 与 `#army projection power` 两段里含 `dominion` 的 `OR` 各加 `is_diplomatic_action_type = nesnd_fanshu`、`= nesnd_junta` |
| `je_take_subject`（`common/journal_entries/00_player_objectives_hegemon.txt`） | `common/journal_entries/nesnd_native_error_bans_overrides.txt` | 五个附属国的计数加两份新协定 |
| `subject_type_tributary`、`_dominion`、`_protectorate`、`_vassal`（`common/subject_types/00_subject_types.txt`，已有覆盖） | `common/subject_types/ce_subject_types.txt` | 前三个 `autonomy_level` 由 2 改 3；朝贡国的削减名单、附庸的提高名单首位加藩属国 |

## 南洋诸藩可成立国家涉及的单条原版覆盖（2026-12-23，对照 1.15.3）

除 `dei_breakup.1` 外都是 `REPLACE:` 整条。原版改动时，照新原版重抄，再补上「改了什么」一栏；三本吕宋日志是停用壳，不用重抄。

| 原版对象（文件） | MOD 文件 | 改了什么 |
| --- | --- | --- |
| `IDN`（`common/country_formation/00_formable_countries.txt`） | `common/country_formation/CE_major_formables.txt` | 科技要求由 `pan-nationalism` 改为 `nationalism` |
| `BUR`（`common/country_definitions/00_countries.txt`） | `common/country_definitions/ce_countries.txt` | `cultures` 加 `mon`、`kachin`、`shan`、`ce_xinan` |
| `KLT`（`common/country_definitions/00_countries.txt`） | `common/country_definitions/ce_countries.txt` | `tier` 由公国改为王国；`cultures` 加 `hakka`（显示名改为婆罗洲） |
| `BUR`（`common/country_creation/00_releasable_countries.txt`） | `common/country_creation/nesnd_releasable_countries.txt` | `use_culture_states` 改为写死五州（丹那沙林、克钦、曼德勒、勃固、若开），免得随上面加的文化把四川、云南等州算进来 |
| `je_philippines_development`、`je_philippines_main`、`je_filipino_ethnogenesis`（`common/journal_entries/06_philippines_je.txt`） | `common/journal_entries/nesnd_native_error_bans_overrides.txt` | 停用：换成不出现的空条目 |
| `unification_claims_effect`（`common/scripted_effects/00_scripted_effects.txt`） | `common/scripted_effects/ce_scripted_effects.txt` | 两处州域筛选各加一段 `trigger_if`：成立的是 `BUR`、`KLT`、`ICF`、`NYF`、`IDN` 时，只给 `region_indochina`、`region_indonesia` 的州宣称 |
| `dei_breakup.1`（`events/dei_breakup.txt`，同名副本） | `events/dei_breakup.txt` | 停用：改成永不触发的隐藏空壳，原版 `on_monthly_pulse_country` 仍列着它。它原来代发的 `independence.2` 改由 `common/on_actions/nesnd_small_states.txt` 触发 |

## 公司扩充：原版公司的单条覆盖（1.15.3，2026-12-14，31 段）

文件 `common/company_types/nesnd_vanilla_companies_overrides.txt`，全部用 `REPLACE_OR_CREATE:`。改动只有：初始与可选产业、通用名贵及其 `prestige_goods_trigger`、合并日志的母公司加的「没有合并公司」条件、两处图标。其余照 1.15.3 原版。游戏更新后逐段与新原版比对，把原版的新改动并进来。

| 原版文件（`common/company_types/`） | 公司 |
| --- | --- |
| `00_companies_asia.txt` | `company_sunhwaguk`、`company_b_grimm`、`company_nam_dinh`、`company_san_miguel`、`company_william_sandford` |
| `00_companies_china.txt` | `company_hanyang_arsenal`、`company_jingdezhen`、`company_kaiping_mining` |
| `00_companies_ep2.txt` | `company_noda_shoyu`、`company_oriental_consolidated_mining`、`company_tokyo_electric_light_company`、`company_a_markwald_and_company`、`company_guthrie`、`company_siam_electrical_company_limited`、`company_societe_francaise_charbonnages_du_tonkin`、`company_broken_hill_proprietary_company`、`company_sumitomo` |
| `00_companies_europe.txt` | `company_nederlandse_petroleum` |
| `00_companies_ip2.txt` | `company_bombay_burmah_trading_corporation`、`company_steel_brothers` |
| `00_companies_japan.txt` | `company_mantetsu` |
| `00_companies_mp1.txt` | `company_jiangnan_weaving_bureaus`、`company_ong_lung_sheng_tea_company`、`company_kinkozan_sobei`、`company_lanfang_kongsi` |
| `00_companies_soi.txt` | `company_kirgizian_mining_company`、`company_moscow_irrigation_company`、`company_tashkent_railroad`、`company_west_ural_petroleum`、`company_hanseong_jeongi_hoesa` |

## 公司扩充其余 15 区：原版公司的单条覆盖（1.15.3，2026-12-15，160 段）

同一文件 `common/company_types/nesnd_vanilla_companies_overrides.txt`，接在上一节 31 段后面，全部用 `REPLACE_OR_CREATE:`。改动只有：初始与可选产业、通用名贵及其 `prestige_goods_trigger`、15 个合并日志的母公司加的「没有合并公司」条件（`company_schneider_creusot`、`company_putilov_company` 只加这一条）。苏伊士、巴拿马两家运河公司的产业去掉了贸易中心。游戏更新后逐段与新原版比对。

| 原版文件（`common/company_types/`） | 公司 |
| --- | --- |
| `00_companies_africa.txt` | `company_misr`、`company_suez_company`、`company_egyptian_rail` |
| `00_companies_americas.txt` | `company_hbc`、`company_fundidora_monterrey`、`company_panama_company`、`company_el_aguila`、`company_caribbean_petroleum`、`company_peruvian_amazon`、`company_csfa`、`company_la_rosada`、`company_famae`、`company_bunge_born`、`company_kablin` |
| `00_companies_asia.txt` | `company_imperial_tobacco`、`company_tata`、`company_great_indian_railway`、`company_imperial_arsenal`、`company_allatini_mills`、`company_orient_express`、`company_ottoman_tobacco_regie` |
| `00_companies_austria_hungary.txt` | `company_mav`、`company_manfred_weiss`、`company_galician_carpathian_oil`、`company_oevg` |
| `00_companies_cots.txt` | `company_electricidad_de_caracas`、`company_estanifera_llallagua`、`company_eea`、`company_sao_paulo_railway`、`company_estaleiro_maua`、`company_pernambuco_textiles`、`company_fundicao_ipanema`、`company_rossi`、`company_sudamericana_de_vapores`、`company_cordoba_railway` |
| `00_companies_ep2.txt` | `company_ferranti_ltd`、`company_van_vlissingen_en_dudok_van_heel`、`company_white_star_line`、`company_ramirez`、`company_maschinenfabrik_oerlikon` |
| `00_companies_europe.txt` | `company_basileiades`、`company_kouppas`、`company_zastava`、`company_romanian_star`、`company_cfr`、`company_mozambique_company`、`company_ccci`、`company_franco_belge`、`company_john_cockerill`、`company_philips`、`company_altos_hornos_de_vizcaya`、`company_duro_y_compania`、`company_espana_industrial`、`company_trubia`、`company_ursus`、`company_lilpop`、`company_ericsson`、`company_lkab`、`company_gotaverken`、`company_aker_mek`、`company_nokia`、`company_chr_hansens`、`company_ap_moller` |
| `00_companies_france.txt` | `company_societe_mokta_el_hadid`、`company_schneider_creusot`、`company_dmc`、`company_cgv`、`company_saint_etienne`、`company_fcm`、`company_mines_anzin` |
| `00_companies_germany.txt` | `company_krupp`、`company_schichau`、`company_siemens_and_halske`、`company_basf`、`company_prussian_state_railways` |
| `00_companies_great_britain.txt` | `company_j_p_coats`、`company_armstrong_whitworth`、`company_john_brown`、`company_bolckow_vaughan`、`company_gwr` |
| `00_companies_ip2.txt` | `company_bengal_coal_company`、`company_bombay_dyeing_company`、`company_david_sassoon`、`company_madura_mills`、`company_assam_company`、`company_wadia_shipbuilders`、`company_ralli_brothers`、`company_calcutta_electric` |
| `00_companies_ip3.txt` | `company_mate_gavrilovic`、`company_stabilimento_tecnico_di_fiume`、`company_klanicko_drustvo`、`company_united_tobacco_factories`、`company_jakub_klein`、`company_elso_budapesti_gozmalom`、`company_witkowitzer_bergbau_und_huttengewerkschaft`、`company_oesterreichisch_alpine_montangesellschaft`、`company_getzner_mutter`、`company_erste_brunner` |
| `00_companies_ip4.txt` | `company_gran_azucarera`、`company_rodriguez_arguelles_y_cia`、`company_bacardi`、`company_office_cherifien_des_phosphates`、`company_douro_wine_company`、`company_secn`、`company_pedro_domecq`、`company_hispano_suiza` |
| `00_companies_ip5.txt` | `company_malaxa`、`company_maslosoyuz`、`company_kreenholmi_manufaktuur`、`company_poznanski_cotton_products`、`company_dobrush_paper`、`company_grodno_tobacco`、`company_kharitonenko_and_son`、`company_russo-baltic_wagon_factory` |
| `00_companies_italy.txt` | `company_ilva`、`company_ansaldo`、`company_ricordi`、`company_fiat`、`company_stt` |
| `00_companies_mp1.txt` | `company_lee_wilson`、`company_colt_firearms`、`company_massey_harris`、`company_compania_sansinena_de_carnes_congeladas`、`company_de_beers`、`company_imperial_ethiopian_railways`、`company_john_holt`、`company_maison_worth`、`company_maple_and_co`、`company_anglo_sicilian_sulphur_company`、`company_mantero_seta`、`company_ludwig_moser_and_sons`、`company_konigliche_porzellan_manufaktur_meissen`、`company_gebruder_thonet`、`company_norsk_hydro`、`company_paradox` |
| `00_companies_russia.txt` | `company_branobel`、`company_vodka_monopoly`、`company_putilov_company`、`company_izhevsk_arms_plant`、`company_savva_morozov`、`company_john_hughes` |
| `00_companies_soi.txt` | `company_da_afghan_nassaji_sherkat`、`company_sherkat_shemali`、`company_opium_export_monopoly`、`company_sherkate_eslamiya`、`company_turkish_petroleum`、`company_anglo_persian_oil`、`company_national_iranian_oil`、`company_iranian_state_railway`、`company_persshelk`、`company_perskhlopok`、`company_nicolas_portalis`、`company_guinness` |
| `00_companies_totally_normal.txt` | `company_ingolstadt_electrical_company` |
| `00_companies_usa.txt` | `company_united_fruit`、`company_us_steel`、`company_general_electric`、`company_william_cramp`、`company_ford_motor`、`company_standard_oil` |

其余原版覆盖：

| 原版内容 | MOD 位置 | 改了什么 |
| --- | --- | --- |
| `prestige_good_sikorsky_aeroplanes`（`common/prestige_goods/00_prestige_goods.txt`） | 名字在 `replace/nesnd_national_companies_l_*.yml`；贴图同路径 `gfx/interface/icons/goods_icons/prestige_goods/sikorsky_aeroplanes.dds` | 键不变，改成通用「安全飞行器」，解锁日志 `je_prestige_goods_nesnd_aeroplanes` |
| `PRU_august_von_der_heydt`（`common/character_templates/country_pru.txt`） | `common/character_templates/nesnd_national_company_executives.txt` | `INJECT:` 只加 `company_prussian_state_railways` 的 `executive_usage`（1849–1862） |
| `POR_alfredo_da_silva`（`common/character_templates/country_por.txt`） | `common/character_templates/nesnd_national_company_executives.txt` | `INJECT:` 只加 `company_uniao_fabril` 的 `executive_usage`（1898.4.22–1942.8.22） |
| `EGY_talaat_harb`（`common/character_templates/country_egy.txt`） | `common/character_templates/nesnd_national_company_executives.txt` | `REPLACE_OR_CREATE:` 整段照原版，公司条件改为 `company_misr` 或 `company_nesnd_talaat_harb`，latest 改为卒日 1941.8.13 |
| `usa_jp_morgan_character_template`（`common/character_templates/country_usa.txt`） | `common/character_templates/nesnd_national_company_executives.txt` | `INJECT:` 只加 `company_nesnd_morgan` 的 `executive_usage`（1871–1913.3.31），其余照原版 |
| `prestige_good_generic_fish`、`_artillery`、`_small_arms`、`_groceries`、`_explosives`（`localization/*/goods_l_*.yml`） | `replace/nesnd_national_companies_l_*.yml` | 只改中英文名：优质海鲜、精工火炮、精工枪械、精加工食品、安全炸药 |

### 借用原版四种专属名贵的键改成通用（2026-12-14）

每种基础商品最多 3 种名贵（引擎上限），这四种商品已满，所以键不变，只换名字（`replace/`）、图标（同路径贴图）和解锁条件（拥有者的 `prestige_goods_trigger`；2026-12-15 起写在它们的整段覆盖里）。解锁日志在 `common/journal_entries/nesnd_prestige_goods.txt`。

| 原版名贵的键 | 现在的名字 | 原版拥有者 |
| --- | --- | --- |
| `prestige_good_oerlikon_engines` | 精工发动机 | `company_maschinenfabrik_oerlikon` |
| `prestige_good_ferranti_radios` | 标准电子元件 | `company_ferranti_ltd` |
| `prestige_good_baku_oil` | 优质油料 | `company_branobel` |
| `prestige_good_sea_island_cotton` | 优质布料 | `company_lee_wilson` |

另有两种改成 MOD 公司的专属，原来的拥有者用 `REPLACE_OR_CREATE:` 整段覆盖，改挂通用（只换名贵、加解锁条件）：

| 原版名贵的键 | 现在的名字和公司 | 原版拥有者（原版文件），改挂 |
| --- | --- | --- |
| `prestige_good_brunn_type_engines` | 小型煤动电机，快进社 | `company_erste_brunner`（`00_companies_ip3.txt`），精工发动机 |
| `prestige_good_philips_chapel_radio` | 真空二极管，标准电工 | `company_philips`（`00_companies_europe.txt`），标准电子元件 |

## 意识形态：同名副本改为单条覆盖（1.15.3，作者 2026-12-19）

原版 `common/ideologies` 的五个文件不再整份复制。只有 NESND 改过的条目写进 MOD 自有文件，其余照原版加载：
- `ce_ig_ideologies.txt`：IG 与运动意识形态。只加 NESND 法律组（明朝门第、吴国防籍、汉苏等级制、唐律分等，或儒生的分权、教育组）的用 `INJECT:`，块里只写新增的法律组；删改过原版内容的用 `REPLACE:` 整条（士绅主义、考迪罗主义、殖民主义者）。
- `ce_leader_ideologies.txt`：人物意识形态 41 条，全用 `REPLACE:`（权重里的 `hidden_trigger`/`custom_tooltip` 包装、`interest_group ?=` 等）。
- 游戏更新时，把这些条目逐条与新原版比对，合并原版改动。

## on_action：同名副本改为追加（1.15.3，作者 2026-12-19）

原版 `common/on_actions/00_code_on_actions.txt` 不再整份复制（规则见 references/script-safety.md §2）。NESND 的挂钩和逻辑都在 `ce_code_on_actions.txt` 末尾：
- 远南五个挂钩（开局、建成、开始扩建、扩建完成、州易手）同名追加 `on_actions`。
- 原来插进原版 effect 的四段写成自有 on_action：`nesnd_law_activated_extensions`（禁烟解除、科举投票清除春季革命变量）、`nesnd_usm_revolution_republican_demand`、`nesnd_yn_election_self_government`。
- 原版每月随机事件和法律检查点仍列着 `native_resettlement.1`、`meiji.4/5/6`；MOD 的 `events/native_resettlement.txt`、`events/meiji_restoration.txt` 是清空原版事件的同名覆盖，末尾补了这四个永不触发的隐藏空壳，免得引用落空。
- 游戏更新时，看原版 `on_law_activated` 里春季革命那段的法律列表有没有变。

## 关键字文件夹：同名副本改为单条 `REPLACE:`（1.15.3，作者 2026-12-19）

下列文件夹在 wiki 支持关键字的列表里（[wiki-keyword-folders.md](wiki-keyword-folders.md)），原版同名副本已删，NESND 改过的条目整条写成 `REPLACE:`，其余照原版加载：

| 文件夹 | 写在哪个 MOD 文件 |
| --- | --- |
| `common/achievements` | `nesnd_aixue.txt` |
| `common/buildings` | `nesnd_consumer_industries.txt` |
| `common/character_interactions` | `nesnd_premier.txt` |
| `common/country_creation` | `nesnd_releasable_countries.txt` |
| `common/country_formation` | `CE_major_formables.txt` |
| `common/decisions` | `nesnd_external_decisions.txt` |
| `common/diplomatic_actions` | `ce_21_subject_dominion.txt` |
| `common/dynamic_country_names` | `ce_dynamic_country_names.txt`（`CLM` 写成一个 `trigger = { always = no }` 的国名，等于删去原版新格拉纳达名） |
| `common/flag_definitions` | `ce_flag_definitions.txt` |
| `common/journal_entries` | 原版日志的停用壳与报错修正在 `nesnd_native_error_bans_overrides.txt`；北美、阿拉斯加在 `nesnd_north_america.txt`；美好年代在 `ce_french_empire.txt`；蒙面保护国由 `nesnd_egypt_independence.txt` 覆盖 |
| `common/objectives` | `nesnd_objectives.txt` |
| `common/power_bloc_names` | `nesnd_power_bloc_names.txt` |
| `common/scripted_buttons` | 明治按钮在 `nesnd_japan.txt` |
| `common/scripted_effects` | `ce_scripted_effects.txt`；日本相关在 `nesnd_japan.txt` |
| `common/scripted_triggers` | `ce_scripted_triggers.txt` |
| `common/war_goal_types` | `ce_war_goals.txt`：`conquer_state`、`return_state` 两条，只在 `on_enforced` 加 HUS 的 `nesnd_hus_west_territorial_award`（2026-12-20） |

- 以后再改这些文件夹的原版条目：在同主题的已有文件里加 `REPLACE:` 整条（只加新块且原条目没有该块时才可 `INJECT:`）；先确认该键没有别的关键字写法（不用行首 grep，见 references/script-safety.md §2）。
- 本 MOD 已删去的原版事件（明治、印第安人迁移、蒙面保护国）仍被原版日志、按钮、脚本效果引用的，这些条目都必须保持 `REPLACE:`：`je_seminole_wars`、三个 `je_meiji_restoration_*` 按钮、`meiji_civil_war_effects`、`je_veiled_protectorate`；明治六个日志、`je_indian_removal` 另见下条。
- 游戏更新时，把这些条目逐条与新原版比对，合并原版改动。
- 仍是同名副本的：`common/ai_strategies/00_default_strategy.txt`（文件只有一个条目）；`common/strategic_regions`、`common/geographic_regions`（没有可依的实例，`strategic_regions` 的自有文件名还排在部分原版文件之前）；`common/journal_entries/00_meiji_restoration.txt`、`00_indian_removal.txt`（条目虽另有 `REPLACE:`，但原版条目的 `on_monthly_pulse`/`on_yearly_pulse` 的 `random_events` 指向 MOD 已删的事件，读入原版文件就报错，见 engine-facts「覆盖原版的加载实测」）。

## 事件：同名副本保留（1.15.3 实测，作者 2026-12-19）

规则见 references/script-safety.md §2。副本清单见下文「内容有改动」的 `events` 各行。
- 删掉的原版事件仍被原版 on_action 引用的，在副本里留永不触发的隐藏空壳：`events/meiji_restoration.txt` 的 `meiji.4/5/6`、`events/native_resettlement.txt` 的 `native_resettlement.1`。
- 游戏更新时，事件副本照常与新原版三方合并。

## 开局历史：只新增的写进自有 global（1.15.3，作者 2026-12-19）

规则见 references/script-safety.md §2。原版历史文件只被 MOD 新增语句（没删改原版语句）的，副本已删，新增语句写进 `common/history/global/` 的自有文件：
- 已有的全局文件（`GLOBAL` 块）：奥地利、克拉科夫、卡洛斯派西班牙的波兰问题标记（`c:XXX ?= { set_variable = … }`）。
- `nesnd_keju_voting.txt`：荷属东印度公司信仰利益集团的意识形态。
- 以后同类改动照此写；要删改原版历史语句，才整文件覆盖（见上「开局数据不跟原版」）。

## 名贵商品日志与公司的生产条件（1.15.3，作者 2026-12-25）

所有公司都要先完成本行业的名贵日志才能生产名贵商品，专属名贵也不例外。每种基础商品一本日志，共 51 本，由工作台 `reports/2026-12-25-prestige-journals/generate.py` 生成。

| 原版条目 | 写在哪个 MOD 文件 | 相对原版改了什么 |
| --- | --- | --- |
| `je_prestige_goods_<商品>` 16 本（`common/journal_entries/05_prestige_goods.txt`） | `common/journal_entries/nesnd_prestige_goods_vanilla_overrides.txt`，逐条 `REPLACE:` | 选公司的条件由「能产这一种通用名贵」改为「能产这一行业的任一种名贵」（`nesnd_prestige_company_of_<商品>`）；每月重选公司改用 `nesnd_rebind_prestige_good_company`；`immediate` 末尾加 `trigger_event = nesnd_prestige.1`。其余逐字照原版 |
| `company_east_india_company`、`company_nhm`、`company_fiskars`、`company_mitsui` | `common/company_types/nesnd_vanilla_companies_overrides.txt`，`REPLACE_OR_CREATE:` | 只加 `prestige_goods_trigger`，其余照原版 |

游戏更新时：对照原版 `05_prestige_goods.txt` 和 `00_scripted_effects.txt` 的 `rebind_prestige_good_company`、`re_add_prestige_good_je_if_lost` 有没有变，有变就改生成脚本的模板再重跑。原版新增名贵商品或通用名贵时，补进对应行业的 `nesnd_prestige_company_of_<商品>`。

## 内容有改动（176 个）

| 文件夹 | 文件名 |
| --- | --- |
| `common/ai_strategies` | `00_default_strategy.txt` |
| `common/customizable_localization` | `01_decisions.txt`、`99_ru_custom_loc_V3.txt` |
| `common/geographic_regions` | `01_geographic_regions_europe.txt`、`02_geographic_regions_america.txt`、`04_geographic_regions_asia.txt`、`05_geographic_regions_content.txt`、`05_geographic_regions_seismic.txt` |
| `common/geographic_regions` | `06_old_strategic_regions.txt` |
| `common/history/buildings` | `00_west_europe.txt`、`01_south_europe.txt`、`02_east_europe.txt`、`04_subsaharan_africa.txt`、`05_north_america.txt` |
| `common/history/buildings` | `06_central_america.txt`、`07_south_america.txt`、`08_middle_east.txt`、`09_central_asia.txt`、`10_india.txt` |
| `common/history/buildings` | `11_east_asia.txt`、`12_indonesia.txt`、`13_australasia.txt`、`14_siberia.txt`、`15_russia.txt` |
| `common/history/characters` | `dei - dutch east indies.txt`、`fra - france.txt`、`jap - japan.txt`、`mex - mexico.txt`、`mug - hindustan.txt` |
| `common/history/characters` | `per - persia.txt`、`phi - philippines.txt`、`rus - russia.txt` |
| `common/history/countries` | `bhu - bhutan.txt`、`ezo - ezochi.txt`、`fra - france.txt`、`frm - frankfurt am main.txt`、`gbr - great britain.txt` |
| `common/history/countries` | `jap - japan.txt`、`lkt - lakota.txt`、`mex - mexico.txt`、`mug - mughals.txt`、`net - netherlands.txt` |
| `common/history/countries` | `per - persia.txt`、`phi - philippines.txt`、`pru - prussia.txt`、`rus - russia.txt`、`spa - spain.txt` |
| `common/history/countries` | `swe - sweden.txt`、`tas - tasmania.txt`、`tex - texas.txt` |
| `common/history/diplomacy` | `00_relations.txt`、`00_rivalries.txt`、`00_subject_relationships.txt`、`00_truces.txt` |
| `common/history/diplomatic_plays` | `00_carlist_war.txt`、`00_texan_war_of_independence.txt` |
| `common/history/lobbies` | `00_lobbies.txt` |
| `common/history/military_deployments` | `00_military_deployments.txt` |
| `common/history/military_formations` | `00_military_formations_europe.txt`、`01_military_formations_north_america.txt`、`02_military_formations_south_america.txt`、`04_military_formations_middle_east.txt` |
| `common/history/pops` | `00_west_europe.txt`、`01_south_europe.txt`、`02_east_europe.txt`、`04_subsaharan_africa.txt`、`05_north_america.txt` |
| `common/history/pops` | `06_central_america.txt`、`07_south_america.txt`、`08_middle_east.txt`、`09_central_asia.txt`、`10_india.txt` |
| `common/history/pops` | `11_east_asia.txt`、`12_indonesia.txt`、`13_australasia.txt`、`14_siberia.txt`、`15_russia.txt` |
| `common/history/population` | `jap - japan.txt`、`phi - philippines.txt` |
| `common/history/power_blocs` | `00_power_blocs.txt` |
| `common/history/production_methods` | `00_urban_center.txt` |
| `common/history/states` | `00_states.txt` |
| `common/history/trade` | `00_historical_trade.txt` |
| `common/history/treaties` | `00_historical_treaties.txt` |
| `common/journal_entries` | `00_indian_removal.txt`、`00_meiji_restoration.txt` |
| `common/naval_battle_conditions` | `00_naval_battle_conditions.txt` |
| `common/strategic_regions` | `east_asia_strategic_regions.txt`、`europe_strategic_regions.txt`、`north_america_strategic_regions.txt`、`west_south_asia_strategic_regions.txt` |
| `common/travel_network` | `naval_network.txt` |
| `events` | `1848.txt`、`alaska_events.txt`、`character_events.txt`、`colonial_administration_events.txt`、`commander_events.txt` |
| `events` | `crime_events.txt`、`dei_breakup.txt`、`fascism_events.txt`、`ig_leaders.txt`、`ig_suppression_events.txt` |
| `events` | `italian_unification.txt`、`manifest_destiny_events.txt`、`meiji_restoration.txt`、`movement_events.txt`、`native_resettlement.txt` |
| `events` | `nihilism.txt`、`poland_events.txt`、`prostitution_events.txt`、`psychology_events.txt`、`resignation.txt` |
| `events` | `russo_chinese_events.txt`、`secession_situations.txt`、`veiled_protectorate_events.txt`、`warlord_china_events.txt`、`zanzibar_events.txt` |
| `events/agitators_events` | `agitator_law_events_2.txt`、`agitators_election_events.txt`、`agitators_law_events.txt`、`coup_events.txt`、`exiles_events.txt` |
| `events/agitators_events` | `exiles_events_02.txt`、`garibaldi_events.txt`、`revolution_events_01.txt`、`revolution_events_02.txt`、`yeet_agitator_events.txt` |
| `events/iberia_events` | `ip4_anarchism_events.txt` |
| `events/japan_events` | `ep2_meiji_restoration.txt` |
| `events/law_events` | `anarchy_law.txt`、`distribution_of_power_laws.txt`、`internal_security_events.txt`、`technocracy_law.txt` |
| `events/russia_events` | `ip5_communism_events.txt` |
| `events/soi_events` | `00_ep1_caucasus_events.txt`、`00_ep1_kazakh_events.txt`、`00_lobbies_events_03.txt`、`00_lobbies_events_04.txt` |
| `events/tech_events` | `war_crimes_events.txt` |
| `gfx/interface/icons/goods_icons/prestige_goods` | `baku_oil_prestige.dds`、`philips_chapel_radio_prestige.dds`、`sea_island_cotton_prestige.dds`、`sikorsky_aeroplanes.dds` |
| `gfx/map/map_object_data` | `fortification_locators.txt`、`generated_map_object_locators_city.txt`、`generated_map_object_locators_farm.txt`、`generated_map_object_locators_mine.txt`、`generated_map_object_locators_port.txt` |
| `gfx/map/map_object_data` | `generated_map_object_locators_wood.txt` |
| `gfx/map/spline_network` | `spline_network.splnet` |
| `gfx/map/spline_network/military_route_graphics` | `02_railroad_vehicles.txt` |
| `gui` | `culture_panel.gui`、`goods_texticons.gui` |
| `map_data` | `adjacencies.csv`、`default.map`、`heightmap.png`、`packed_heightmap.png`、`province_terrains.txt` |
| `map_data` | `provinces.png`、`rivers.png` |
| `map_data/state_regions` | `00_west_europe.txt`、`01_south_europe.txt`、`02_east_europe.txt`、`03_north_africa.txt`、`04_subsaharan_africa.txt` |
| `map_data/state_regions` | `05_north_america.txt`、`06_central_america.txt`、`07_south_america.txt`、`08_middle_east.txt`、`09_central_asia.txt` |
| `map_data/state_regions` | `10_india.txt`、`11_east_asia.txt`、`12_indonesia.txt`、`13_australasia.txt`、`14_siberia.txt` |
| `map_data/state_regions` | `15_russia.txt` |

## 仅编码标记或换行有差异（0 个）

| 文件夹 | 文件名 |
| --- | --- |

## 与原版逐字节相同的同路径副本（2 个）

| 文件夹 | 文件名 |
| --- | --- |
| `map_data` | `heightmap.heightmap`、`indirection_heightmap.png` |
