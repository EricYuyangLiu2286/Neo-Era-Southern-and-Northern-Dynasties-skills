# 军贸修正按槽位对照〔原版 1.15.3 与源目录 2026-12-30 已核〕

> 何时读：给日志结局、事件选项、按钮、惩罚或进行中修正定军事与贸易类数值时。不必读：查键的作用对象与单位（读 `modifier-values.md`）。

**作者规矩（2026-12-30）**　数值按日志定位分槽位核：路线终局、中间节点、开启时、小事件选项、按钮花费与奖励、各类惩罚、进行中修正，七个槽位各自成档，只与同槽位、同键的原版 DLC 国家专线实例或作者已测线（远南、吕宋、东洲、中华帝国、印度、美洲）实例比，不统计频次，不拿通用日志（如《议会中的国王》）当参照，不用波兰、奥斯曼和未测内容。量级写档位不写均值。每个数来源须是仍在被调用的定义，写 文件:行号。

全表（七槽位 279 条、每条定义处与施加处）在工作台 `reports/2026-12-29-greece-journal-plan/修正量级-分层记录.md`。下面只摘常用键。`G/` = `game/`，`S/` = 源目录。期限常量：`short` 913 天、`normal` 1825、`long` 3650、`very_long` 7300（`G/common/script_values/event_values.txt:39-46`）。

## 1　路线终局奖励

|键|实例|
|---|---|
|`building_training_rate_mult`|+0.25 long 递减：民族觉醒（巴尔干 ip3）`G/common/static_modifiers/00_ip3_04_modifiers.txt:170`←`G/events/balkans_events/national_awakening.txt:110`；+0.25 very_long 递减：俄罗斯内战 `00_ip5_07_modifiers.txt:65`←`G/events/russia_events/russian_civil_war_events.txt:275`；+0.5 very_long：法兰西外籍军团 `agitators_3_modifiers.txt:55`←`G/events/agitators_events/algeria_events.txt:1301`（挂州）；+0.25 无期限：远南军商救国会 `S/common/static_modifiers/nesnd_yuannan.txt:740`←`S/common/journal_entries/nesnd_yuannan.txt:2294`|
|`unit_army_offense_mult` / `_defense_mult`|各 +0.2 very_long 递减：巴尔干的普鲁士（保加利亚 ip3）`bulgarian_modifiers.txt:28-29`←`G/common/journal_entries/05_bulgaria_je.txt:84`；各 +0.10 无期限：远南军商救国会 `nesnd_yuannan.txt:738-739`|
|`unit_army_offense_add` / `_defense_add`|各 +10 very_long 递减：转变策略（黑山 ip3）`montenegrin_modifiers.txt:137-138`←`G/events/balkans_events/montenegro_events.txt:717`|
|`state_trade_capacity_mult`|+0.1 long：征服突厥斯坦（俄国 EP1）`106_modifiers.txt:300`←`G/events/soi_events/00_ep1_kazakh_events.txt:1461`|
|`country_ship_construction_efficiency_add`|+0.10 years=20 递减：东洲水师的使命 `S/common/static_modifiers/nesnd_americas.txt:138`←`S/common/journal_entries/nesnd_hus_development.txt:521`|
|`interest_group_approval_add`（军队）|+2 very_long：企业集团（日本 EP2）`00_ep2_04_modifiers.txt:304`←`G/events/japan_events/ep2_zaibatsu_events.txt:90`；+2 very_long：法兰西外籍军团 `agitators_3_modifiers.txt:50`|

## 2　中间节点奖励（子日志、完成后还接下一本）

|键|实例|
|---|---|
|`building_shipyard_throughput_add`|+0.25 years=20 递减：波涛与蒸汽（东洲）`nesnd_americas.txt:131`←`nesnd_hus_development.txt:454`|
|`country_ship_construction_efficiency_add`|+0.10 years=20 递减：波涛与蒸汽 `nesnd_americas.txt:132`|
|`building_arms_industry_throughput_add`|+0.1 years=20 递减：军械自给（印加）`nesnd_americas.txt:672`←`S/common/journal_entries/nesnd_inca_economy.txt:265`；+0.075 months=360 递减：印度重工业 `S/common/static_modifiers/nesnd_india.txt:22,52`|
|`building_training_rate_mult`|+0.25 years=20 递减（挂州）：南方门户（印加）`nesnd_americas.txt:774`←`S/common/journal_entries/nesnd_inca_unification.txt:504`|
|`unit_army_defense_mult`|+0.05 months=360：王公会议（印度）`nesnd_india.txt:238`←`S/events/nesnd_india_empire.txt:487`；+0.1 按胜数计月：自立自守远南人 `nesnd_yuannan.txt:138`←`nesnd_yuannan.txt:889`|
|`state_trade_capacity_mult`|+0.15 按胜数计月：自立自守远南人海军结局 `nesnd_yuannan.txt:154`←`nesnd_yuannan.txt:948`|

原版 DLC 专线在这一槽位没有查到军贸类实例（原版中间节点多给合法性、激进、认可）。

## 3　开启时效果

原版专线开启时给军贸修正的只有起义建国的初始修正，量级特殊，不作常规参照：平定草原哈萨克方训练率 +1000 点、+200% 六个月（`content_4_modifiers.txt:433-434`←`00_ep1_kazakh_events.txt:333`）；卡洛斯派贸易容量 +20 点 normal（`00_ip4_04_modifiers.txt:457`←`G/common/history/global/00_global.txt:257`）。本 MOD 起义方同类：草原万户、旧党起事、议会斗争起义方（`nesnd_americas.txt:358`、`nesnd_cne.txt:180,568`）。常规日志开启时的军贸修正：无原版实例。

## 4　小事件选项（脉冲事件）

|键|实例|
|---|---|
|`interest_group_approval_add`（军队）|±3 normal：巴西海军力量 `brazil_1_modifiers.txt:64,69`←`G/events/brazil/brazil_navy.txt:232,313`；+3 normal：平定草原 `106_modifiers.txt:242`；−2 long／+1 normal：维新废除武士 `105_modifiers.txt:610,598`；−2 short：高加索战争 `106_modifiers.txt:130`|
|`building_training_rate_mult`|+0.25 short（高加索一方）`106_modifiers.txt:110`←`00_ep1_caucasus_events.txt:649`；−0.25 normal：卡洛斯战争 `00_ip4_04_modifiers.txt:411`←`G/events/iberia_events/carlist_war_events.txt:671`|
|`unit_army_offense_mult`|+0.1 short（高加索一方）`106_modifiers.txt:162`←`00_ep1_caucasus_events.txt:1054`|
|`state_trade_capacity_mult`|−0.5 normal（惩罚性选项）：平定草原 `106_modifiers.txt:260`←`00_ep1_kazakh_events.txt:802`|

## 5　按钮花费与奖励

|键|实例|
|---|---|
|`building_training_rate_mult`|+0.35／+0.75 1825 天：巴尔干同盟 `content_4_modifiers.txt:688,695`←`G/events/balkans_events/balkan_wars_events.txt:388,396`；+0.50 normal：古巴独立 `cuban_modifiers.txt:119`←`G/common/scripted_buttons/00_cuba_scripted_buttons.txt:272`；+0.10 永久：远南地方经济重心 `nesnd_yuannan.txt:44`←`S/events/nesnd_yuannan.txt:76`|
|`unit_army_offense_mult` / `_defense_mult`|各 +0.10 years=3：东洲援墨西哥君主派 `nesnd_americas.txt:341-342`←`S/common/scripted_effects/nesnd_americas.txt:909`|

## 6　惩罚（失败、超时、撤回）

原版专线的军贸类惩罚多是士气与占领：平定草原失败 `unit_morale_loss_mult` +0.25 long 递减（`106_modifiers.txt:44`←`00_ep1_kazakh_events.txt:327`）；多米尼加失败 +0.2 short（`00_ip4_02_modifiers.txt:308`）。黑山《从叛军到国家》失败路仍给训练率 +0.5 very_long（`montenegrin_modifiers.txt:395`←`montenegro_events.txt:2100`），属失败结局里的正值。

## 7　进行中修正（modifiers_while_active）

卡洛斯战争 `battle_total_combat_width_mult` −0.5（`00_ip4_04_modifiers.txt:348`←`G/common/journal_entries/06_the_carlist_wars.txt:18`）；巴尔干的普鲁士 `country_military_goods_cost_mult` −0.25、`country_military_wages_mult` −0.30（`bulgarian_modifiers.txt:5-6`←`05_bulgaria_je.txt:60`）。训练率、贸易容量、吞吐量类在这一槽位无原版实例。
