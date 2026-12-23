# 数值量级与已核实例

> 何时读：给关系、修正定数字前，查它属于哪一层、量级多大。不必读：方法与回路检查（读 references/numeric-scale-contract.md）。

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

## 外交关系增减

- 效果里增减外交关系（`change_relations`）只用三档：100、50、30（正负同理），不写低于 30 的数（太小没有意义）。30 是最低档，只给影响较小、可以重复取得的效果；一次性的大事用 50 或 100。（作者 2026-12-09）
