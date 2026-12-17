# 陆军与贸易修正速查〔原版 1.15.3 已核〕

> 何时读：给日志、事件、按钮、公司选军贸修正，核对数值、提示或叠加时。不必读：只查开战条件、条约语法或地图。

**读表**　“作者”是 NESND 单项奖励的设计起点。“例”是原版在特定条件下给的数值，不能一律当作常用值。正例用原版完整键。下列原版路径从 `game/common` 起算，`events/` 从 `game` 起算。升级后重查 `modifier_type_definitions/`、实际调用和本机 `docs/modifiers.log`。导出表的 Mask 表示作用对象，发给谁还要看调用位置。

**分期**　先读 [日志奖励按阶段定值](../references/numeric-scale-contract.md#日志奖励按阶段定值)。表中作者值是单项起点。各类效果分别估值，攻防、击杀率、贷款利率等强修正单独核算。

## 贸易

**关键词**　贸易容量、贸易优势、进口、出口、贸易量、每周贸易、商船、关税、补助金、贸易中心。

**贸易日志分档（作者）**　总体贸易优势、贸易容量以 +10% 起步，中期可取 +15%，只有后期高门槛日志才考虑 +20%～+25%。这里相对基准增加 10～15 个百分点。进口或出口单项先在 +5%～+10% 选基准，按实际覆盖面分期。已获得的同向加成一并核算。

|想奖励什么|完整键与作者常用值|作用与原版例|
|---|---|---|
|扩大贸易容量|`state_trade_capacity_mult = 0.10`（+10%）|提高州已有的容量。基础容量为零时只给乘数不会产生容量。例：圣保罗铁路有限公司，`company_types/00_companies_cots.txt:56`。|
|提高总体贸易优势|`state_trade_advantage_mult = 0.10`（+10%）|涵盖进口和出口，按商品及方向分别结算。影响贸易中心的进出口价格和成交量，不能承诺成交量、利润或国库收入增加 10%。原版 `company_types/00_companies_mp1.txt:136` 给 +10%，格思里公司 `00_companies_ep2.txt:346` 给 +5%。|
|保障进口|`state_import_advantage_mult = 0.05`（+5%～10%）|仅进口方向。例：饥荒救济 +10%，继续进口 +5% 并付权威，`static_modifiers/00_ip3_04_modifiers.txt:308,323`。|
|开拓外销|`state_export_advantage_mult = 0.10`（+5%～10%）|仅出口方向。奖励本州外销就给该州。该键覆盖各种出口商品，不限定某一种商品或某个伙伴。|

**先选作用范围**　`state_` 同时见于州效果和全国修正。原版 `events/iberia_events/carlist_war_events.txt:573–580` 只给选中州，贸易法律覆盖全国。要让指定伙伴受益，另查贸易特权条约。仅有进出口优势不会锁定交易对象。

**法律和特殊结局**　`laws/01_trade_policy.txt:17–22,63–67,135–138`。自由贸易给总体优势 +25%，重商主义给出口 +25% 同时进口 −25%。贸易保护的 +25% 是影响抗性，另设进出口关税及补助金上限。原版 `je_liberalism_2` 达成自由贸易和贸易额目标后，`events/liberalism.txt:212–224` 二选一给进口或出口 +25% 五年。这些原版特例不能用来提前发放后期档奖励。同一次结算先选总体或单向，若有意并给，先查同一方向会同时获得哪些修正。

|易混关键词|原版实际写法与单位|
|---|---|
|容量点数、每周笔数|`state_trade_capacity_add = 10` 是 10 点，`state_weekly_trades_add = 1` 是每周可进行的贸易数加 1。贸易中心按就业缩放，`production_methods/11_private_infrastructure.txt:359–362`。|
|每点容量的货量|`state_trade_quantity_mult` 改每点容量交易的商品量。同文件 394–452 行，高档生产方式 +50% 并增加商船投入。商品自身看 `goods/00_goods.txt` 的 `traded_quantity`。|
|由容量产生的优势|`state_trade_advantage_from_capacity_add` 调贡献，`state_max_trade_advantage_from_capacity_add` 调上限。银行业至国际汇率标准四项科技各加上限 0.05，未触顶时上限提升不保证立即受益。见 `technology/technologies/30_society.txt:210,637,1287,1535`。|
|关税、补助金|`state_tariff_import_add`、`state_subvention_export_add` 分别调进口关税上限、出口补助金上限。反向键见贸易法律。上限提高不代表已调税或已支付。|
|商船与吞吐量|`country_port_connection_cost_mult = -0.25` 减少维持港口连接所需商船。`building_port_throughput_add` 与 `building_trade_center_throughput_add` 各影响本建筑投入产出。三者都不能代替贸易容量。`state_market_access_price_impact`（MAPI）改变市场价对本地价的影响上限。|
|贸易中心等级上限|`state_trade_center_max_limit_add` 是 `script_only`，原版 `script_values/building_values.txt:42–50` 用于特定贸易制度的限制。不可当作普遍扩建或赠送等级。|
|集团、同教、特定商品|`power_bloc_trade_advantage_add = 100` 是集团内优势点数，`state_trade_advantage_same_religion_add = 50` 限相同国教，均非百分比。见 `power_bloc_principles/00_power_bloc_principles.txt:139,167,1327`。`goods_trade_advantage_coal_mult` 仅查到导出，未查到原版直接赋值，不凭它拼接“仅煤出口”键。|

## 陆军

**关键词**　军事、军队杀伤、击杀率、伤亡、攻防、兵种、地形、本土、补给消耗、军用商品花费、动员、士气。

|范围|完整键与幅度|怎么判断|
|---|---|---|
|全陆军|`unit_army_offense_mult`、`unit_army_defense_mult`。例：兵器集团各 +5%|跨兵种、地形和换装。作者提醒全军攻防 +5%～+10% 已很强，进攻与防御各算一项，后期也不照搬贸易档。`company_types/99_basic_companies.txt:1347–1348`。|
|单个兵种|作者单项 +10%。例：`unit_combat_unit_type_siege_artillery_offense_mult = 0.10`|仅攻城炮。莱茵金属另列榴弹炮，`company_types/00_companies_germany.txt:160–162`。切换型号后要重新核对。|
|单个地形|作者单项 +15%。例：`unit_offense_elevated_mult = 0.15`。森林防御键 `unit_defense_forested_mult`|看实际作战地块。高加索战争中的高地进攻 +15%，将领森林防御 +25% 限其指挥范围，见 `static_modifiers/106_modifiers.txt:21`、`character_traits/skill_traits.txt:95`。|
|本土攻防|`battle_offense_owned_province_mult`、`battle_defense_owned_province_mult`。例：将领各 +10%|本国拥有的领土，含境内反攻。不能按文化本土、已整合州或首都解释。`character_traits/skill_traits.txt:71–72`。|
|军队杀伤 · 击杀率|`unit_kill_rate_add = 0.05`，例：手动转柄机枪、突击队、火焰喷射器各 +5 个百分点|提高敌方伤亡中阵亡的比例，受对方 `unit_recovery_rate_add` 康复率抵消。`technology/technologies/20_military.txt:627,1092,1177`。克虏伯公司繁荣 +10 个百分点，见 `company_types/00_companies_germany.txt:54`。|
|伤亡和士气|`battle_casualties_mult` 改本方伤亡，`unit_morale_damage_mult` 改对敌士气打击|例：反冲锋给击杀率 +15 个百分点、士气打击 +15%，代价是己方伤亡 +20%。勿把己方正伤亡当杀敌加成。`commander_orders/00_defend.txt:112–114`。|
|补给与军费|`unit_supply_consumption_mult = -0.05` 减单位所需商品，`country_military_goods_cost_mult = -0.10` 减财政支出|例：化工集团、先进弹药集团，`company_types/99_basic_companies.txt:1132,1242`。后者不直接降低市场价格。`building_mobilization_cost_mult` 只影响动员额外商品需求，见 `static_modifiers/00_code_static_modifiers.txt:973–976`。|
|续战与机动|`unit_morale_loss_mult` 士气损失、`unit_morale_recovery_mult` 士气恢复、`military_formation_attrition_risk_mult` 战斗外损耗风险|例：额外补给 −5%、巧克力 +10%、气球侦察 −20%。铁路运输给 `military_formation_army_movement_speed_mult` +20%、`military_formation_mobilization_speed_mult` +30%。均为动员选项，见 `mobilization_options/00_mobilization_option.txt:71,187,544–545,816`。|

- **兵种键有限**。`modifier_type_definitions/00_modifier_types.txt:3625–3729` 仅列四种炮兵、四种骑兵及重型坦克的进攻乘数。堑壕步兵、步兵班步兵、机械化步兵用固定点数，如 `unit_combat_unit_type_trench_infantry_offense_add = 5`。未查到对应的兵种防御键。不要把 `offense` 改成 `defense` 猜键。
- **地形标签有交集**。查 `labels/00_terrain_labels.txt` 和 `terrain/01_terrain.txt`。山地属高地和危险，丛林属森林和危险，农田属平坦和开发，城市属森林和开发。`flat`、`developed`、`water` 在原版中文均显示“平坦”，用键核对。海上入侵的单位攻防另查 `unit_naval_invasion_efficiency_mult`。
- **按覆盖率估值**。玩家能调整编制，较难指定每场战斗的地形。单兵种、单地形可以高于全军。若主要战场恰好长期满足本土及多个地形条件，先查同场可能叠加的全部效果。不要把单项幅度逐一发给所有兵种或地形。
