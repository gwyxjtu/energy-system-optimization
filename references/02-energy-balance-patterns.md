# 能量平衡模式

本文档定义了能源系统中的能量平衡约束模板，包括电平衡、热平衡、冷平衡、氢平衡和天然气平衡。

## 核心原则

1. **守恒原则**：每个时刻，能量供给 = 能量需求
2. **负荷方向**：g_load、p_load、q_load 必须在等式**右侧**
3. **设备完整性**：能量平衡中出现的每个设备都必须有对应的设备约束

---

## 1. 电平衡 (Power Balance)

### 通用公式

```
购电 + 光伏产电 + 燃料电池产电 + 蓄电池放电 - 卖电 - 蓄电池充电
= 电负荷 + 电解槽耗电 + 电锅炉耗电 + 热泵耗电 + 地源热泵耗电 + 冷水机组耗电
```

### 代码模板

```python
for t in range(period):
    # 左侧（供给侧）
    supply = (p_pur[t]          # 购电
              + p_pv[t]         # 光伏产电
              + p_fc[t]         # 燃料电池产电
              + p_bs_dis[t])    # 蓄电池放电
    
    # 右侧（需求侧）
    demand = (p_load[t]         # 电负荷
              + p_el[t]         # 电解槽耗电
              + p_eb[t]         # 电锅炉耗电
              + p_hp[t]         # 空气源热泵耗电
              + p_ghp[t]        # 地源热泵耗电
              + p_ch[t]         # 冷水机组耗电
              + p_bs_ch[t])     # 蓄电池充电
    
    # 卖电（从供给侧扣除）
    sell = p_sell[t]            # 向电网卖电
    
    # 平衡约束
    model.addConstr(supply - sell == demand)
```

### 设备参与表

| 设备 | 变量 | 方向 | 说明 |
|------|------|------|------|
| 电网购电 | p_pur[t] | 左侧(+) | 从电网购入 |
| 光伏板 | p_pv[t] | 左侧(+) | 自发自用 |
| 燃料电池 | p_fc[t] | 左侧(+) | 氢能发电 |
| 蓄电池 | p_bs_dis[t] | 左侧(+) | 放电 |
| 电网卖电 | p_sell[t] | 左侧(-) | 余电上网 |
| 电负荷 | p_load[t] | 右侧(+) | 终端用电 |
| 电解槽 | p_el[t] | 右侧(+) | 制氢耗电 |
| 电锅炉 | p_eb[t] | 右侧(+) | 制热耗电 |
| 空气源热泵 | p_hp[t] | 右侧(+) | 制热/冷耗电 |
| 地源热泵 | p_ghp[t] | 右侧(+) | 制热/冷耗电 |
| 冷水机组 | p_ch[t] | 右侧(+) | 制冷耗电 |
| 蓄电池 | p_bs_ch[t] | 右侧(+) | 充电 |

---

## 2. 热平衡 (Heating Balance)

### 通用公式

```
太阳能集热器 + 燃料电池产热 + 电锅炉产热 + 空气源热泵产热 + 地源热泵产热 + 热水箱放热
= 热负荷 + 吸收式制冷机用热 + 热水箱储热
```

### 代码模板

```python
for t in range(period):
    # 左侧（供热侧）
    supply = (g_sc[t]           # 太阳能集热器
              + g_fc[t]         # 燃料电池产热
              + g_eb[t]         # 电锅炉产热
              + g_hp[t]         # 空气源热泵产热
              + g_ghp[t]        # 地源热泵产热
              + g_ht[t])        # 热水箱放热（正值时）
    
    # 右侧（用热侧）
    demand = (g_load[t]         # 热负荷
              + g_abc[t])       # 吸收式制冷机用热
    
    # 平衡约束
    model.addConstr(supply == demand)
```

### 设备参与表

| 设备 | 变量 | 方向 | 说明 |
|------|------|------|------|
| 太阳能集热器 | g_sc[t] | 左侧(+) | 太阳能制热 |
| 燃料电池 | g_fc[t] | 左侧(+) | 余热回收 |
| 电锅炉 | g_eb[t] | 左侧(+) | 电制热 |
| 空气源热泵 | g_hp[t] | 左侧(+) | 热泵制热 |
| 地源热泵 | g_ghp[t] | 左侧(+) | 地热制热 |
| 热水箱 | g_ht[t] | 左侧(+)/右侧(-) | 放热(+)/储热(-) |
| 热负荷 | g_load[t] | 右侧(+) | 终端用热 |
| 吸收式制冷机 | g_abc[t] | 右侧(+) | 热驱动制冷 |

---

## 3. 冷平衡 (Cooling Balance)

### 通用公式

```
空气源热泵产冷 + 地源热泵产冷 + 冷水机组制冷 + 冷水箱放冷
= 冷负荷 + 冷水箱储冷
```

### 代码模板

```python
for t in range(period):
    # 左侧（供冷侧）
    supply = (q_hp[t]           # 空气源热泵产冷
              + q_ghp[t]        # 地源热泵产冷
              + q_ch[t]         # 冷水机组制冷
              + q_abc[t]        # 吸收式制冷机制冷
              + q_ct[t])        # 冷水箱放冷（正值时）
    
    # 右侧（用冷侧）
    demand = q_load[t]          # 冷负荷
    
    # 平衡约束
    model.addConstr(supply == demand)
```

### 设备参与表

| 设备 | 变量 | 方向 | 说明 |
|------|------|------|------|
| 空气源热泵 | q_hp[t] | 左侧(+) | 热泵制冷 |
| 地源热泵 | q_ghp[t] | 左侧(+) | 地热制冷 |
| 冷水机组 | q_ch[t] | 左侧(+) | 电制冷 |
| 吸收式制冷机 | q_abc[t] | 左侧(+) | 热驱动制冷 |
| 冷水箱 | q_ct[t] | 左侧(+)/右侧(-) | 放冷(+)/储冷(-) |
| 冷负荷 | q_load[t] | 右侧(+) | 终端用冷 |

---

## 4. 氢平衡 (Hydrogen Balance)

### 通用公式

```
购氢 + 电解槽产氢
= 燃料电池耗氢 + 卖氢 + 储氢罐储氢变化量
```

### 代码模板

```python
for t in range(period):
    # 左侧（供氢侧）
    supply = (h_pur[t]          # 购氢
              + h_el[t])        # 电解槽产氢
    
    # 右侧（用氢侧）
    demand = (h_fc[t]           # 燃料电池耗氢
              + h_sell[t]       # 卖氢
              + delta_h_hst[t]) # 储氢罐变化量（正值表示储氢）
    
    # 平衡约束
    model.addConstr(supply == demand)
```

### 设备参与表

| 设备 | 变量 | 方向 | 说明 |
|------|------|------|------|
| 购氢 | h_pur[t] | 左侧(+) | 从市场购入 |
| 电解槽 | h_el[t] | 左侧(+) | 电解水制氢 |
| 燃料电池 | h_fc[t] | 右侧(+) | 氢能发电 |
| 卖氢 | h_sell[t] | 右侧(+) | 向市场售出 |
| 储氢罐 | delta_h_hst[t] | 右侧(+/-) | 储氢(+)/放氢(-) |

---

## 5. 天然气平衡 (Natural Gas Balance)

### 通用公式

```
购气 = 燃气锅炉耗气
```

### 代码模板

```python
for t in range(period):
    # 如果需要追踪天然气消耗
    model.addConstr(f_pur[t] == f_gb[t])   # 购气 = 燃气锅炉耗气
```

### 说明

天然气平衡通常不需要单独约束，因为：
- 燃气锅炉的耗气量已经通过设备约束定义
- 天然气成本直接计入目标函数

---

## 完整能量平衡代码模板

```python
def add_energy_balance_constraints(model, period, devices, loads):
    """
    添加能量平衡约束
    
    参数:
        model: Gurobi模型
        period: 调度周期长度
        devices: 设备变量字典
        loads: 负荷数据字典
    """
    # 提取负荷
    p_load = loads['p_load']  # 电负荷
    g_load = loads['g_load']  # 热负荷
    q_load = loads['q_load']  # 冷负荷
    
    for t in range(period):
        # ===== 电平衡 =====
        power_supply = (
            devices.get('p_pur', [0]*period)[t]      # 购电
            + devices.get('p_pv', [0]*period)[t]     # 光伏
            + devices.get('p_fc', [0]*period)[t]     # 燃料电池
            + devices.get('p_bs_dis', [0]*period)[t] # 蓄电池放电
        )
        power_demand = (
            p_load[t]                                  # 电负荷
            + devices.get('p_el', [0]*period)[t]     # 电解槽
            + devices.get('p_eb', [0]*period)[t]     # 电锅炉
            + devices.get('p_hp', [0]*period)[t]     # 热泵
            + devices.get('p_ghp', [0]*period)[t]    # 地源热泵
            + devices.get('p_ch', [0]*period)[t]     # 冷水机组
            + devices.get('p_bs_ch', [0]*period)[t]  # 蓄电池充电
        )
        model.addConstr(
            power_supply - devices.get('p_sell', [0]*period)[t] == power_demand
        )
        
        # ===== 热平衡 =====
        heat_supply = (
            devices.get('g_sc', [0]*period)[t]       # 集热器
            + devices.get('g_fc', [0]*period)[t]     # 燃料电池
            + devices.get('g_eb', [0]*period)[t]     # 电锅炉
            + devices.get('g_hp', [0]*period)[t]     # 热泵
            + devices.get('g_ghp', [0]*period)[t]    # 地源热泵
            + devices.get('g_ht', [0]*period)[t]     # 热水箱
        )
        heat_demand = (
            g_load[t]                                  # 热负荷
            + devices.get('g_abc', [0]*period)[t]    # 吸收式制冷机
        )
        model.addConstr(heat_supply == heat_demand)
        
        # ===== 冷平衡 =====
        cool_supply = (
            devices.get('q_hp', [0]*period)[t]       # 热泵
            + devices.get('q_ghp', [0]*period)[t]    # 地源热泵
            + devices.get('q_ch', [0]*period)[t]     # 冷水机组
            + devices.get('q_abc', [0]*period)[t]    # 吸收式制冷机
            + devices.get('q_ct', [0]*period)[t]     # 冷水箱
        )
        cool_demand = q_load[t]                        # 冷负荷
        model.addConstr(cool_supply == cool_demand)
        
        # ===== 氢平衡（如果有氢能设备） =====
        if 'h_el' in devices or 'h_fc' in devices:
            h2_supply = (
                devices.get('h_pur', [0]*period)[t]  # 购氢
                + devices.get('h_el', [0]*period)[t] # 电解槽
            )
            h2_demand = (
                devices.get('h_fc', [0]*period)[t]   # 燃料电池
                + devices.get('h_sell', [0]*period)[t] # 卖氢
                + devices.get('delta_h_hst', [0]*period)[t] # 储氢变化
            )
            model.addConstr(h2_supply == h2_demand)
```

---

## 能量平衡完整性检查

在生成代码后，务必检查：

1. **电平衡**：
   - [ ] 左侧：所有发电设备（光伏、燃料电池、蓄电池放电）
   - [ ] 右侧：电负荷 + 所有耗电设备（电解槽、电锅炉、热泵、地源热泵、冷水机组、蓄电池充电）
   - [ ] 卖电从左侧扣除

2. **热平衡**：
   - [ ] 左侧：所有产热设备（集热器、燃料电池、电锅炉、热泵、地源热泵、热水箱放热）
   - [ ] 右侧：热负荷 + 吸收式制冷机用热

3. **冷平衡**：
   - [ ] 左侧：所有制冷设备（热泵、地源热泵、冷水机组、吸收式制冷机、冷水箱放冷）
   - [ ] 右侧：冷负荷

4. **氢平衡**（如有氢能设备）：
   - [ ] 左侧：购氢 + 电解槽产氢
   - [ ] 右侧：燃料电池耗氢 + 卖氢 + 储氢罐变化量

5. **设备一致性**：
   - [ ] 能量平衡中出现的每个设备变量都有对应的设备约束
   - [ ] 设备约束中定义的变量都在能量平衡中使用
