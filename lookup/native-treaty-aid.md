# 原生条约、供给和援助

> 何时读：做外交援助、供货、资金转移、共同市场相关的按钮或事件。不必读：不涉及条约的内容。〔商品字段 `good` / `goods` 已在 1.15.0 的 triggers.log、effects.log 复核〕

新事件使用**语义一致、各自遵循接口语法的can_create_treaty**检查。请求先保存真实发起国/对象、期限及宗属身份；接收国可接受/拒绝，接受前再查国家存在、当前关系、战争、宗属、资格及供给。求援的发起国并不一定是付款方：MUG向FRA求援的source是FRA、target是MUG。

财政评估同时看`net_fixed_income`、`net_total_income`、储备及实际UI的建设和军费。候选门槛（如每周500）只服务一项自愿承诺，不能变成所有国家开局健康标准。自给农不是失业；短缺、贫困或转产阵痛不自动是BUG。保留留共同市场、渐进转产、节流、外交补给、退出后重组等可行路线。

实际测试至少包括：双方预算/市场订单、条约source/target/quantity、接受与拒绝、缺科技/被限制的junior、运力/出口不足冻结、失约/战争/灭亡/宗属变化、提前撤回的责任、约束期结束但尚未撤回、保存重载。

## 预检和创建的商品字段不同

`can_create_treaty.inputs` 使用单数 `good = g:small_arms`（本机triggers.log:8955、8977）；`create_treaty.inputs` 使用复数 `goods = g:small_arms`（effects.log:1056、1078，当前原版history/treaties/00_historical_treaties.txt:258—264）。article名仍是 `goods_transfer`。triggers.log示例旧称resource_transfer不能照抄；当前article定义明确是goods_transfer。

校验应保证语义（付款/出货方、收款/收货方、商品、数量、期限）一致，同时分别检查good/goods语法；不能机械全文替换，更不能移除can_create绕过原生资格。
