# 地图数据、编码与编辑器操作

> 何时读：动地图前查文件入口、hub/locator/harbor 的编号规则、历史归属块的形状。不必读：拆州与经济的判断方法（读 references/map-economy-design.md）。

## 图像与数据入口

- `GAME/map_data/provinces.png`：8192×3616，每个 RGB 对应 province。不改变像素、地形和河流，仅重分组时仍需确认省份连续。
- `heightmap.png`：16384×7232，使用同范围的 2 倍坐标裁切；`rivers.png` 同 province 图尺寸。高度只供判断地形，不把游戏投影像素当平方公里。
- `map_data/state_regions/*.txt`：ID、provinces、city/farm/mine/wood/port、资源、耕地、traits、impassable、prime_land、naval_exit_id。
- `gfx/map/map_object_data/generated_map_object_locators_{city,farm,mine,wood,port}.txt`：instance.id 对应地区数字 ID。本机已用 12 个川陕旧枢纽核对：图像 x≈position.x，图像 y≈3615−position.z。新地区必须有对应 locator；移走原枢纽时也要重定位原地区。不要把字典序首个地块当合格城市。
- `localization/simp_chinese/hub_names_l_simp_chinese.yml` 与 MOD replace：真实枢纽地名。新地名须有地理或设定依据。城市、矿、林、农四个枢纽都需对应地块，不把全部挤到同一点。
- `tools/map_design_audit.py` 生成当前州人口、产业、资源、真实像素面积、province 邻接和 locator 像素归属证据；`map_design_options.py` 生成地理提案图。它们只写 WORK，图像是分析结果，不是引擎验证。

## 历史归属、人口、建筑的形状

```text
STATES = {
    s:STATE_GUANGDONG = {
        create_state = { country = c:USM owned_provinces = { xRRGGBB } }
        add_homeland = cu:han
    }
}
POPS = {
    s:STATE_GUANGDONG = {
        region_state:USM = {
            create_pop = { culture = han religion = confucian size = 10000 }
        }
    }
}
BUILDINGS = {
    s:STATE_GUANGDONG = {
        region_state:USM = {
            create_building = {
                building = "building_government_administration"
                add_ownership = { country = { country = "c:USM" levels = 1 } }
                reserves = 1
                activate_production_methods = { "pm_professional_bureaucrats" "pm_religious_bureaucrats" "pm_horizontal_drawer_cabinets" }
            }
        }
    }
}
```

以上演示当前形状，`xRRGGBB` 是必须换成真实 province 的占位符，不得直接输出。依据 GAME `history/buildings/11_east_asia.txt`，建筑 levels 常在 `add_ownership` 的 owner 内，不能只查 `create_building.level`。金融区/庄园 owner 可能在另一 state，要保留外国投资和跨地区引用的语义。

## 交通网与港口的编号〔1.15.3 原版路网文件，2026-12-23 核对：port 与 harbor 编号全部符合〕

`gfx/map/spline_network/spline_network.splnet` 另存交通 anchors/strips；本机文件是二进制，不能当 PDX 文本解析或随意字节替换。土地 hub ID 为 state ID×100 + 类型（city00/farm01/mine02/port03/wood04）；与视觉 locator 的 ID 不是同一编码。新州需要四类交通 anchors、州内连通和可通行相邻州连接；移走旧 hub 的位置后还要处理旧连接。来源为地图作者本人的 [实作指南](https://steamcommunity.com/sharedfiles/filedetails/?id=3165669021)；指南版本较旧，操作以本机编辑器为准。

节点约定：陆地port锚点`state_id*100+3`；独立harbor锚点`(1<<23)+state_id*100`；海域锚点同为`(1<<23)+sea_region_id*100`。节点编码来自当前原生文件实证，换版本须重新核对，不把经验公式当永久API。海面connection键与端点/条带类型保持原生同形；港口陆地→harbor连接由引擎按对应ID识别，不能用陆地铁路替代。

条带方向〔1.15.3 原版实文件与 error.log 实证〕：原版 hub—hub、harbor/海区—harbor/海区条带全部从编号小的锚点走到编号大的锚点。锚点改号或新建条带后，首端编号大于末端的，要把锚点序列倒过来；否则游戏按小→大找条带找不到，error.log 刷 `Spline strip from hub anchor A ... to hub anchor B ... was not found`。改完逐条核对这一点，preflight 不查方向。

跨州连线只连相邻两州〔1.15.3 原版实文件与 error.log 实证〕：原版没有一条 hub—hub 连线连着 provinces.png 上不相邻的两州。拆州后，旧连线可能跨过新州连着已不相邻的两端，游戏刷 `Upper Spline strip from hub anchor A ... to B ... was not found`。这类连线要删掉，并确认途经的中间州与两端各有直连。

陆路经过就是经过（作者 2026-12-05：游戏按道路计算部队通行）：MOD 新建、重建或因改州界而改变归属的陆路，每个点都要落在两端州（州内道路则本州）的可通行省内。拆州后旧路中段划进了别的州：两端州内走得通的，在两端州内重走；走不通的（真正要经过第三州），删去直连，改由两端各与中间州相连。原版本身有 116 条陆路的采样点擦过第三州或不可通行省（其中 66 条只有一个点），是原版几何，不算 MOD 问题；route_audit 只报 MOD 新增的。
