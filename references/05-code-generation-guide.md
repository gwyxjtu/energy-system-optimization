# 代码生成指南

本文档定义了使用Gurobi进行能源系统优化建模的代码规范和最佳实践。

## 一、代码结构规范

### 1.1 标准代码框架

```python
import gurobipy as gp
from gurobipy import GRB
import numpy as np

def planning_problem(period_data, input_param):
    """
    能源系统容量规划优化问题
    
    参数:
        period_data: dict, 时序数据
            - p_load: 电负荷 (list/array)
            - g_load: 热负荷 (list/array)
            - q_load: 冷负荷 (list/array)
            - r_solar: 太阳辐射强度 (list/array)
        input_param: dict, 优化参数
            - load: 负荷信息
            - price: 价格信息
            - device: 设备参数
            - carbon: 碳排放因子
    
    返回:
        model: Gurobi模型对象
    """
    # 常数
    c_water = 4.2 / 3600  # 水的比热容 kWh/(kg·°C)
    M = 1e7  # 大M常数
    
    # ------ Create model ------
    model = gp.Model("EnergySystemPlanning")
    
    # ------ Parameters input ------
    # 时序数据
    period = len(period_data["p_load"])
    p_load = np.array(period_data["p_load"])
    g_load = np.array(period_data["g_load"])
    q_load = np.array(period_data["q_load"])
    r_solar = np.array(period_data["r_solar"])
    
    # 参数提取
    # ... (详见参数提取部分)
    
    # ------ Variables ------
    # ... (详见变量定义部分)
    
    # ------ Update model ------
    model.update()
    
    # ------ Constraints ------
    # 设备约束
    # ... (详见设备约束部分)
    
    # 能量平衡约束
    # ... (详见能量平衡部分)
    
    # ------ Objective ------
    # ... (详见目标函数部分)
    
    return model
```

### 1.2 命名规范

| 类型 | 命名规则 | 示例 |
|------|----------|------|
| 装机容量（规划变量） | `{prefix}_inst` | pv_inst, hp_inst, tank_inst |
| 逐时运行变量 | `{prefix}_{name}[t]` | p_pv[t], g_hp[t], q_ch[t] |
| 参数 | `{prefix}_{param_name}` | k_pv, cost_hp, life_ghp |
| 负荷 | `{type}_load[t]` | p_load[t], g_load[t], q_load[t] |

### 1.3 变量类型选择

| 变量类型 | 使用场景 | Gurobi类型 |
|----------|----------|-----------|
| 装机容量 | 连续变量（可选整数） | GRB.CONTINUOUS |
| 运行功率 | 连续变量 | GRB.CONTINUOUS |
| 开关机状态 | 二进制变量 | GRB.BINARY |
| 设备台数 | 整数变量 | GRB.INTEGER |

---

## 二、参数提取规范

### 2.1 标准参数提取代码

```python
# ===== 时序数据 =====
period = len(period_data["p_load"])
p_load = np.array(period_data["p_load"])
g_load = np.array(period_data["g_load"])
q_load = np.array(period_data["q_load"])
r_solar = np.array(period_data["r_solar"])

# ===== 碳排放因子 =====
alpha_e = input_param["carbon"]["alpha_e"]  # 电网排放因子 kg/kWh

# ===== 能源价格 =====
p_price = input_param["price"]["TOU_power"]  # 分时电价 (24小时)
p_sell_price = input_param["price"]["p_sell_price"]  # 卖电价格
h_price = input_param["price"]["h_price"]  # 买氢价格
h_sell_price = input_param["price"]["h_sell_price"]  # 卖氢价格

# ===== 设备价格 =====
cost_pv = input_param["device"]["pv"]["cost_pv"]  # 光伏单价 (元/m²)
cost_sc = input_param["device"]["sc"]["cost_sc"]  # 集热器单价 (元/m²)
cost_fc = input_param["device"]["fc"]["cost_fc"]  # 燃料电池单价 (元/kW)
cost_el = input_param["device"]["el"]["cost_el"]  # 电解槽单价 (元/kW)
cost_eb = input_param["device"]["eb"]["cost_eb"]  # 电锅炉单价 (元/kW)
cost_hp = input_param["device"]["hp"]["cost_hp"]  # 热泵单价 (元/kW)
cost_ghp = input_param["device"]["ghp"]["cost_ghp"]  # 地源热泵单价 (元/kW)
cost_hst = input_param["device"]["hst"]["cost_hst"]  # 储氢罐单价 (元/kg)
cost_tank = input_param["device"]["tank"]["cost_tank"]  # 蓄水箱单价 (元/kg)

# ===== 设备效率 =====
k_pv = input_param["device"]["pv"]["k_pv"]  # 光伏产电效率
k_sc = input_param["device"]["sc"]["k_sc"]  # 集热器产热效率
k_fc_p = input_param["device"]["fc"]["k_fc_p"]  # 燃料电池电效率
k_fc_g = input_param["device"]["fc"]["k_fc_g"]  # 燃料电池热效率
eta_ex = input_param["device"]["fc"]["eta_ex"]  # 热交换效率
k_el = input_param["device"]["el"]["k_el"]  # 电解槽产氢效率
k_eb = input_param["device"]["eb"]["k_eb"]  # 电锅炉产热效率
k_hp_g = input_param["device"]["hp"]["k_hp_g"]  # 热泵热效率
k_hp_q = input_param["device"]["hp"]["k_hp_q"]  # 热泵冷效率
k_ghp_g = input_param["device"]["ghp"]["k_ghp_g"]  # 地源热泵热效率
k_ghp_q = input_param["device"]["ghp"]["k_ghp_q"]  # 地源热泵冷效率
mu_tank_loss = input_param["device"]["tank"]["mu_tank_loss"]  # 蓄水箱损失系数

# ===== 设备容量上限 =====
pv_max = input_param["device"]["pv"]["pv_max"]
fc_max = input_param["device"]["fc"]["fc_max"]
el_max = input_param["device"]["el"]["el_max"]
eb_max = input_param["device"]["eb"]["eb_max"]
hp_max = input_param["device"]["hp"]["hp_max"]
ghp_max = input_param["device"]["ghp"]["ghp_max"]
hst_max = input_param["device"]["hst"]["hst_max"]
tank_max = input_param["device"]["tank"]["tank_max"]

# ===== 设备寿命 =====
life_pv = input_param["device"]["pv"]["life_pv"]
life_fc = input_param["device"]["fc"]["life_fc"]
life_el = input_param["device"]["el"]["life_el"]
life_eb = input_param["device"]["eb"]["life_eb"]
life_hp = input_param["device"]["hp"]["life_hp"]
life_ghp = input_param["device"]["ghp"]["life_ghp"]
life_hst = input_param["device"]["hst"]["life_hst"]
life_tank = input_param["device"]["tank"]["life_tank"]

# ===== 蓄水箱温度参数 =====
t_ht_min = input_param["device"]["tank"]["t_ht_min"]
t_ht_max = input_param["device"]["tank"]["t_ht_max"]
t_ct_min = input_param["device"]["tank"]["t_ct_min"]
t_ct_max = input_param["device"]["tank"]["t_ct_max"]
```

---

## 三、变量定义规范

### 3.1 标准变量定义代码

```python
# ===== 市场交易变量 =====
p_pur = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_pur[{t}]") for t in range(period)]  # 购电
p_sell = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_sell[{t}]") for t in range(period)]  # 卖电
h_pur = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"h_pur[{t}]") for t in range(period)]  # 购氢
h_sell = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"h_sell[{t}]") for t in range(period)]  # 卖氢

# ===== 光伏板 =====
pv_inst = model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=pv_max, name="pv_inst")
p_pv = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_pv[{t}]") for t in range(period)]

# ===== 太阳能集热器 =====
sc_inst = model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=sc_max, name="sc_inst")
g_sc = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"g_sc[{t}]") for t in range(period)]

# ===== 燃料电池 =====
fc_inst = model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=fc_max, name="fc_inst")
h_fc = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"h_fc[{t}]") for t in range(period)]
p_fc = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_fc[{t}]") for t in range(period)]
g_fc = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"g_fc[{t}]") for t in range(period)]

# ===== 电解槽 =====
el_inst = model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=el_max, name="el_inst")
h_el = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"h_el[{t}]") for t in range(period)]
p_el = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_el[{t}]") for t in range(period)]

# ===== 电锅炉 =====
eb_inst = model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=eb_max, name="eb_inst")
g_eb = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"g_eb[{t}]") for t in range(period)]
p_eb = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_eb[{t}]") for t in range(period)]

# ===== 空气源热泵 =====
hp_inst = model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=hp_max, name="hp_inst")
g_hp = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"g_hp[{t}]") for t in range(period)]
q_hp = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"q_hp[{t}]") for t in range(period)]
p_hp = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_hp[{t}]") for t in range(period)]
p_hp_g = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_hp_g[{t}]") for t in range(period)]
p_hp_q = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_hp_q[{t}]") for t in range(period)]

# ===== 地源热泵 =====
ghp_inst = model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=ghp_max, name="ghp_inst")
g_ghp = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"g_ghp[{t}]") for t in range(period)]
q_ghp = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"q_ghp[{t}]") for t in range(period)]
p_ghp = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_ghp[{t}]") for t in range(period)]
p_ghp_g = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_ghp_g[{t}]") for t in range(period)]
p_ghp_q = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_ghp_q[{t}]") for t in range(period)]

# ===== 储氢罐 =====
hst_inst = model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=hst_max, name="hst_inst")
h_hst = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"h_hst[{t}]") for t in range(period)]
delta_h_hst = [model.addVar(vtype=GRB.CONTINUOUS, lb=-M, name=f"delta_h_hst[{t}]") for t in range(period)]

# ===== 蓄水箱（热水箱/冷水箱共用） =====
tank_inst = model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=tank_max, name="tank_inst")

# 热水箱变量
t_ht = [model.addVar(vtype=GRB.CONTINUOUS, lb=t_ht_min, ub=t_ht_max, name=f"t_ht[{t}]") for t in range(period)]
g_ht = [model.addVar(vtype=GRB.CONTINUOUS, lb=-M, name=f"g_ht[{t}]") for t in range(period)]
delta_g_ht = [model.addVar(vtype=GRB.CONTINUOUS, lb=-M, name=f"delta_g_ht[{t}]") for t in range(period)]
g_ht_loss = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"g_ht_loss[{t}]") for t in range(period)]

# 冷水箱变量
t_ct = [model.addVar(vtype=GRB.CONTINUOUS, lb=t_ct_min, ub=t_ct_max, name=f"t_ct[{t}]") for t in range(period)]
q_ct = [model.addVar(vtype=GRB.CONTINUOUS, lb=-M, name=f"q_ct[{t}]") for t in range(period)]
delta_q_ct = [model.addVar(vtype=GRB.CONTINUOUS, lb=-M, name=f"delta_q_ct[{t}]") for t in range(period)]
```

---

## 四、约束添加规范

### 4.1 设备约束代码

```python
# ===== 光伏板约束 =====
model.addConstr(pv_inst <= pv_max)
for t in range(period):
    model.addConstr(p_pv[t] <= k_pv * pv_inst * r_solar[t])

# ===== 燃料电池约束 =====
model.addConstr(fc_inst <= fc_max)
for t in range(period):
    model.addConstr(p_fc[t] == k_fc_p * h_fc[t])
    model.addConstr(g_fc[t] <= eta_ex * k_fc_g * h_fc[t])
    model.addConstr(p_fc[t] <= fc_inst)

# ===== 电解槽约束 =====
model.addConstr(el_inst <= el_max)
for t in range(period):
    model.addConstr(h_el[t] <= k_el * p_el[t])
    model.addConstr(p_el[t] <= el_inst)

# ===== 电锅炉约束 =====
model.addConstr(eb_inst <= eb_max)
for t in range(period):
    model.addConstr(g_eb[t] == k_eb * p_eb[t])
    model.addConstr(p_eb[t] <= eb_inst)

# ===== 空气源热泵约束 =====
model.addConstr(hp_inst <= hp_max)
for t in range(period):
    model.addConstr(g_hp[t] <= k_hp_g * p_hp_g[t])
    model.addConstr(q_hp[t] <= k_hp_q * p_hp_q[t])
    model.addConstr(p_hp[t] == p_hp_g[t] + p_hp_q[t])
    model.addConstr(p_hp[t] <= hp_inst)

# ===== 地源热泵约束 =====
model.addConstr(ghp_inst <= ghp_max)
for t in range(period):
    model.addConstr(g_ghp[t] <= k_ghp_g * p_ghp_g[t])
    model.addConstr(q_ghp[t] <= k_ghp_q * p_ghp_q[t])
    model.addConstr(p_ghp[t] == p_ghp_g[t] + p_ghp_q[t])
    model.addConstr(p_ghp[t] <= ghp_inst)

# ===== 储氢罐约束 =====
model.addConstr(hst_inst <= hst_max)
for t in range(period):
    model.addConstr(h_hst[t] <= hst_inst)
for t in range(period - 1):
    model.addConstr(delta_h_hst[t] == h_hst[t + 1] - h_hst[t])
model.addConstr(delta_h_hst[-1] == h_hst[0] - h_hst[-1])

# ===== 蓄水箱约束 =====
model.addConstr(tank_inst <= tank_max)
for t in range(period):
    model.addConstr(g_ht[t] == -delta_g_ht[t] - g_ht_loss[t])
    model.addConstr(g_ht_loss[t] == mu_tank_loss * c_water * tank_inst * (t_ht[t] - t_ht_min))
    model.addConstr(q_ct[t] == -delta_q_ct[t])
for t in range(period - 1):
    model.addConstr(delta_g_ht[t] == c_water * tank_inst * (t_ht[t + 1] - t_ht[t]))
    model.addConstr(delta_q_ct[t] == -c_water * tank_inst * (t_ct[t + 1] - t_ct[t]))
model.addConstr(delta_g_ht[-1] == c_water * tank_inst * (t_ht[0] - t_ht[-1]))
model.addConstr(delta_q_ct[-1] == -c_water * tank_inst * (t_ct[0] - t_ct[-1]))
```

### 4.2 能量平衡约束代码

```python
for t in range(period):
    # 电平衡
    model.addConstr(
        p_pur[t] + p_pv[t] + p_fc[t] - p_sell[t] 
        == p_load[t] + p_el[t] + p_eb[t] + p_hp[t] + p_ghp[t]
    )
    
    # 热平衡
    model.addConstr(
        g_sc[t] + g_fc[t] + g_eb[t] + g_hp[t] + g_ht[t] + g_ghp[t] 
        == g_load[t]
    )
    
    # 冷平衡
    model.addConstr(
        q_hp[t] + q_ghp[t] + q_ct[t] 
        == q_load[t]
    )
    
    # 氢平衡（如果有氢能设备）
    model.addConstr(
        h_pur[t] + h_el[t] - h_fc[t] - h_sell[t] 
        == delta_h_hst[t]
    )
```

---

## 五、目标函数规范

### 5.1 标准目标函数代码

```python
# ===== 年化投资成本（CAPEX） =====
capex = (
    cost_pv * pv_inst / life_pv
    + cost_sc * sc_inst / life_sc
    + cost_fc * fc_inst / life_fc
    + cost_el * el_inst / life_el
    + cost_eb * eb_inst / life_eb
    + cost_hp * hp_inst / life_hp
    + cost_ghp * ghp_inst / life_ghp
    + cost_hst * hst_inst / life_hst
    + cost_tank * tank_inst / life_tank
)

# ===== 运行成本（OPEX） =====
opex = (
    gp.quicksum([p_pur[t] * p_price[t % 24] for t in range(period)])  # 购电成本
    - gp.quicksum([p_sell[t] for t in range(period)]) * p_sell_price   # 卖电收入
    + gp.quicksum([h_pur[t] for t in range(period)]) * h_price         # 购氢成本
    - gp.quicksum([h_sell[t] for t in range(period)]) * h_sell_price   # 卖氢收入
)

# ===== 设置目标函数 =====
model.setObjective(capex + opex, GRB.MINIMIZE)
```

### 5.2 目标函数变体

**包含碳排放成本**：
```python
carbon_cost = (
    gp.quicksum([p_pur[t] for t in range(period)]) * alpha_e * carbon_price
)
model.setObjective(capex + opex + carbon_cost, GRB.MINIMIZE)
```

**包含天然气成本**：
```python
gas_cost = (
    gp.quicksum([f_gb[t] for t in range(period)]) * gas_price
)
model.setObjective(capex + opex + gas_cost, GRB.MINIMIZE)
```

---

## 六、求解与结果提取

### 6.1 求解代码

```python
# 求解参数设置
model.params.NonConvex = 2
model.Params.LogFile = "mip.log"
model.params.MIPGap = 0.01

# 求解
try:
    model.optimize()
except gp.GurobiError:
    print("Optimize failed due to non-convexity")

# 检查求解状态
if model.status == GRB.INFEASIBLE or model.status == 4:
    print("Model is infeasible")
    model.computeIIS()
    model.write("model.ilp")
```

### 6.2 结果提取代码

```python
# 提取规划结果（装机容量）
planning_result = {
    "pv_inst": pv_inst.X,
    "fc_inst": fc_inst.X,
    "el_inst": el_inst.X,
    "eb_inst": eb_inst.X,
    "hp_inst": hp_inst.X,
    "ghp_inst": ghp_inst.X,
    "hst_inst": hst_inst.X,
    "tank_inst": tank_inst.X,
    "obj": model.ObjVal
}

# 提取运行数据
operation_value = {
    "p_pv": [p_pv[t].X for t in range(period)],
    "p_fc": [p_fc[t].X for t in range(period)],
    "g_hp": [g_hp[t].X for t in range(period)],
    # ... 其他运行变量
}

# 打印结果
print("=" * 50)
print("优化结果")
print("=" * 50)
print(f"光伏装机容量: {planning_result['pv_inst']:.2f} kW")
print(f"燃料电池装机容量: {planning_result['fc_inst']:.2f} kW")
print(f"电解槽装机容量: {planning_result['el_inst']:.2f} kW")
print(f"热泵装机容量: {planning_result['hp_inst']:.2f} kW")
print(f"地源热泵装机容量: {planning_result['ghp_inst']:.2f} kW")
print(f"储氢罐装机容量: {planning_result['hst_inst']:.2f} kg")
print(f"蓄水箱装机容量: {planning_result['tank_inst']:.2f} kg")
print(f"年化总成本: {planning_result['obj']:.2f} 元")
print("=" * 50)
```

---

## 七、常见错误与解决方案

### 7.1 模型不可行（Infeasible）

**原因**：约束条件冲突

**解决方案**：
1. 检查能量平衡是否正确
2. 检查设备容量上限是否过小
3. 使用IIS（Irreducible Inconsistent Subsystem）定位冲突约束

```python
if model.status == GRB.INFEASIBLE:
    model.computeIIS()
    model.write("model.ilp")
    # 查看model.ilp文件找出冲突约束
```

### 7.2 目标函数无界（Unbounded）

**原因**：缺少必要的约束

**解决方案**：
1. 确保所有变量有上界
2. 检查是否有变量可以无限增大而不违反约束

### 7.3 求解时间过长

**解决方案**：
1. 设置MIPGap容忍度：`model.params.MIPGap = 0.05`
2. 设置时间限制：`model.params.TimeLimit = 300`
3. 使用启发式：`model.params.Heuristics = 0.5`

---

## 八、代码检查清单

生成代码后，务必检查：

- [ ] 所有设备都有容量约束（`{prefix}_inst <= {prefix}_max`）
- [ ] 所有时序变量都有运行约束
- [ ] 能量平衡完整（电/热/冷/氢）
- [ ] 能量平衡中的设备都有对应约束
- [ ] 储能设备有周期性约束
- [ ] 目标函数包含所有设备的年化投资
- [ ] 负荷在能量平衡等式右侧
- [ ] 变量命名符合规范
