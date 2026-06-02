# 案例：肃北矿区项目

## 项目背景

甘肃省酒泉市肃北蒙古族自治县矿区项目，目标是建立分布式智慧能源中心，实现节能降费。

## 输入数据

| 参数 | 值 | 来源 |
|------|-----|------|
| 地理位置 | 甘肃省 | 调研表 |
| 建筑类型 | 矿区园区（办公楼/厂房） | 调研表 |
| 建筑面积 | 14,480 m² | 调研表 |
| 年用电量 | 59,626,300 kWh | 调研表 |
| 电负荷峰值 | 9,661 kW | 调研表 |
| 热负荷峰值 | 3,379 kW | 调研表 |
| 冷负荷峰值 | 1,000 kW | 调研表 |
| 光伏可装机面积 | 18,100 m² | 调研表 |
| 平均综合电价 | 0.4626 元/kWh | 调研表 |
| 采暖时间 | 10月1日~次年4月中旬 | 调研表 |

## 设备选择

| 设备 | 装机容量 | 说明 |
|------|---------|------|
| 光伏板 | 345.38 kW | 受限于经济性 |
| 中深层地源热泵 | 563.17 kW | 替代燃煤锅炉，COP=6 |
| 冷水机组 | 222.22 kW | 供冷，COP=4.5 |

## 约束条件

- ✅ 允许从电网购电
- ❌ 不允许向电网售电
- ❌ 不使用氢能设备
- ❌ 不允许买卖氢气

## 优化结果

| 指标 | 值 |
|------|-----|
| 设备总投资 | 302.04 万元 |
| 年化总成本 | 996.89 万元 |
| 年购电成本 | 978.45 万元 |
| 静态投资回收期 | 约3.3年 |
| 年碳排放量 | 约2,738 吨CO₂ |
| 年减排量 | 约1,369 吨CO₂ |
| 减排比例 | 33.3% |

## 关键发现

1. **地源热泵是主要投资**: 占总投资的69.9%
2. **购电成本是主要运行成本**: 占年化总成本的98.1%
3. **光伏装机较小**: 受限于经济性，仅装机345kW（可用面积可支持更大装机）
4. **碳减排效果明显**: 替代燃煤锅炉后，年减排33.3%

## 数据处理问题

### 问题：负荷数据生成方式

原始代码使用数学公式生成负荷数据：
```python
def generate_load_data(p_max, g_max, q_max, period=8760):
    daily_pattern = 0.8 + 0.2 * np.sin(2 * np.pi * (t % 24 - 6) / 24)
    # ...
```

**问题**：
1. 数据不准确：是简化的数学模型，不是真实仿真数据
2. 没有地区差异：没有考虑甘肃省的实际气候和负荷特征
3. 没有建筑类型差异：矿区和酒店的负荷曲线应该不同

**解决方案**：必须使用EnergyPlus仿真数据，从`data/load/`目录加载。

### 正确的数据加载方法

```python
# 从load_knowledge_set.json获取文件路径
# 甘肃省办公楼: ./data/load/Office_Gansu_Tianshui_load.csv

load = pd.read_csv("./data/load/Office_Gansu_Tianshui_load.csv")
p_load = load['Electricity Load [kwh]'] / max(load['Electricity Load [kwh]']) * 9661
g_load = load['Heating Load [kwh]'] / max(load['Heating Load [kwh]']) * 3379
q_load = load['Cooling Load [kwh]'] / max(load['Cooling Load [kwh]']) * 1000
r_solar = load['Environment:Site Direct Solar Radiation Rate per Area [W/m2](Hourly)']
```

## 项目文件结构

```
/Users/guoguoguo/hermes/2026-06-01_2053/肃北矿区项目/
├── meta.json              # 项目元信息
├── description.json       # 需求描述
├── parameters.json        # 优化参数
├── code.py                # Gurobi优化代码
├── opt_res/
│   ├── planning_result.json   # 优化结果
│   ├── operation_value.xlsx   # 逐时运行数据
│   ├── period_data.json       # 负荷数据摘要
│   └── mip.log                # 求解器日志
└── report/
    └── report.md              # 规划报告
```

## 优化建议

1. **考虑分时电价**: 如有峰谷电价政策，可进一步优化
2. **增加储能**: 蓄电池可提高光伏自用比例
3. **余电上网**: 如政策允许，可申请余电上网
4. **分期实施**: 可先建设地源热泵和冷水机组，后期根据需求增加光伏容量
