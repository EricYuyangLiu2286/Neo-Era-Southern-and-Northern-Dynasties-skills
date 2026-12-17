# 数值量级与已核实例

> 何时读：给关系、影响力、修正、军需、script_value 上下限定数字前，查它属于哪一层、量级多大。不必读：方法与回路检查（读 references/numeric-scale-contract.md）。

## 人口与教育修正〔1.15.3 已核〕

**关键词**　出生率、死亡率、人口自然增长、识字率、受教育机会、资质、转职。作者要求慎用这四类人口和教育收益。下列是原版实例，供核对数量级，不是默认发放值。路径从 `game/common` 起算。

|要改变什么|修正与例值|核对重点|
|---|---|---|
|出生率| `state_birth_rate_mult = 0.025` |相对增加 2.5%。若基础出生率为 4%，只计此项则为 4.1%，增加 0.1 个百分点。见 `interest_group_traits/00_devout_traits.txt:6`。|
|死亡率| `state_mortality_mult = -0.025` |相对降低 2.5%，见同文件第 78 行。分别按受益人群的出生和死亡基数算增减，再比较自然增长。提高出生率与降低死亡率会同时扩大人口差距。|
|受教育机会| `state_education_access_add = 0.05` |机会加 5 个百分点，见 `static_modifiers/00_ip3_02_modifiers.txt:382`。识字率随代际变化逐步趋近受教育机会。另有 `state_education_access_wealth_add` 按财富等级计算。|
|识字率增长| `state_literacy_growth_add` |原版基础值 0.002。第三至第五时代的哲学实用主义、中央计划、分析哲学分别加 0.0001、0.0002、0.0002。误填 0.01 是这些科技增量的 50～100 倍。见 `static_modifiers/00_code_static_modifiers.txt:45`、`technology/technologies/30_society.txt:1350,1472,1769`。|
|资质| `state_pop_qualifications_mult = 0.05` |影响人群取得职业资质，不能保证就业或立即增加 5% 工程师。见 `interest_group_traits/00_industrialists_traits.txt:99`。原版工程师资质正增长分支要求识字率超过 20% 等，见 `pop_types/engineers.txt:52–70`。|

**先看受益范围和长期影响**　分别核对一州或全国、特定人群或全体、持续期、已有学校和医疗制度、公司与其他奖励。修正到期后，过去积累的人口和教育差异仍可能保留。识字率还关联职业资质，原版 `literacy_penalty` 按识字率缩放出生率惩罚（`00_code_static_modifiers.txt:160–163`）。不要把教育机会、识字率增长、资质当作三份互不相关的奖励。`set_pop_literacy` 直接设定人群识字率，原版见 `scripted_effects/00_starting_pop_literacy.txt:9`，不能当作增量。

## 军事与贸易修正〔1.15.3 已核〕

查 [陆军](modifier-values.md#陆军)（攻防、杀伤、后勤）和 [贸易](modifier-values.md#贸易)（容量、总体及单向优势、易混键）。

## 本机1.13.11已核实例〔1.15.0 未复核〕

- 关系范围是−100至+100；总跨度200不等于上限200。change_relations 的 value=10 是直接10点；不要与关系进度转换混用。
- 效果里增减外交关系（`change_relations`）只用三档：100、50、30（正负同理），不写低于 30 的数（太小没有意义）。30 是最低档，只给影响较小、可以重复取得的效果；一次性的大事用 50 或 100。（作者 2026-12-09）
- 国家影响力容量没有统一1000上限；国家等级基础约600–1100，另受制度、集团与修正影响。外交 leverage 的1000上限不是 influence 上限。
- country_influence_add 是生成侧加值，可受生成倍率影响；不能承诺它与直接增加usage完全等价。百分比修正、固定容量与货币库存分别处理。
- 本轮商使费用由−15改−100持续6个月、首次通商直接关系+25、完成奖励由+25改+100持续24个月。这是本项目平衡选择，不是原版接口强制值；首联与完成标记防止循环刷奖励。

具体源码、行号和期限追踪见 WORK/reports/ui-trade-feedback-20261102/research.md；未来版本先查原文件，不把这些实例当永恒常量。

## 本机陆军军需数量与舰船维持〔1.13.11；1.15.0 已核编制仍用 `ship_type:`，其余未复核〕

1.13.11 的有效 `combat_unit_types` 是19种战斗营，含陆战队；舰队使用独立 `ship_types`、ship-mask修正与 `SHIP_UPKEEP_*` 定义。实际原版 `events/brazil/paraguay.txt` 的 `paraguay.6` 在国家作用域施加 `unit_supply_consumption_mult`，改变战斗营维持所需商品数量；货币费用减免是另一种效果。不能把旧版本“unit也含舰船”的记忆搬到本版。

同一原版按钮里的军营片段只是tooltip预览，不证明building上的unit修正会传给军队。本轮Tiger指出此传递不成立，改用原版真实国家效果。每次迁移重查有效单位/舰船数据库和修正传递，来源见 WORK/reports/canon-route-execution-20261104/batch-b-repair-plan.md 及对应source-hashes；该证据不等于新候选已实机验收。

## 有界算术与单向生活变化（1.13.11，西秦实证）

script_value 的 `min` 是下限、`max` 是上限；以当前原版实例核验，再执行真实AST的边界算术，不凭自然语言误读。两者颠倒会把人口比例、力量和收益推到极端。
SoL带来的“额外15%效忠”是对对应新增量乘0.15，不是每月把全国15%人口变成效忠派。当前原生仅有双向合并修正；需要单向时先记录近似边界，再按原版define的基础量、农民折减及高SoL折减采样。月度净变化无法还原月内所有涨跌。来源及720样本见 WORK/reports/qin-persia-20261102/native-political-contracts.md、sol-approximation.json、arithmetic-cases.json。
