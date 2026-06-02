# 设备知识库

本文档定义了能源系统中14类设备的变量、参数、约束和能量平衡关系。

## 目录

- [1. 光伏板 (PV)](#1-光伏板-pv)
- [2. 燃料电池 (FC)](#2-燃料电池-fc)
- [3. 太阳能集热器 (SC)](#3-太阳能集热器-sc)
- [4. 电解槽 (EL)](#4-电解槽-el)
- [5. 电锅炉 (EB)](#5-电锅炉-eb)
- [6. 空气源热泵 (HP)](#6-空气源热泵-hp)
- [7. 地源热泵 (GHP)](#7-地源热泵-ghp)
- [8. 燃气锅炉 (GB)](#8-燃气锅炉-gb)
- [9. 冷水机组 (CH)](#9-冷水机组-ch)
- [10. 吸收式制冷机 (ABC)](#10-吸收式制冷机-abc)
- [11. 储氢罐 (HST)](#11-储氢罐-hst)
- [12. 热水箱 (HT)](#12-热水箱-ht)
- [13. 冷水箱 (CT)](#13-冷水箱-ct)
- [14. 蓄电池 (BS)](#14-蓄电池-bs)

---

## 1. 光伏板 (PV)

### 变量定义

| 名称 | 数学符号 | 代码变量 | 类型 |
|------|----------|----------|------|
| 光伏板装机容量 | p_{inst}^{pv} | pv_inst | 规划变量(标量) |
| 光伏板产电量 | p_{t}^{pv} | p_pv[t] | 运行变量(时序) |

### 参数定义

| 名称 | 数学符号 | 代码变量 | 默认值 | 单位 |
|------|----------|----------|--------|------|
| 最大装机容量 | p_{max}^{pv} | pv_max | 10000 | kW |
| 最小装机容量 | p_{min}^{pv} | pv_min | 0 | kW |
| 转换效率 | k^{pv} | k_pv | 0.21 | - |
| 装机价格 | cost^{pv} | cost_pv | 700 | 元/m² |
| 使用寿命 | life^{pv} | life_pv | 20 | 年 |
| 太阳辐射强度 | r_{t}^{solar} | r_solar[t] | - | W/m² |

### 约束条件

```python
# 容量约束
model.addConstr(pv_inst <= pv_max)  # 装机容量≤最大容量

# 运行约束
for t in range(period):
    model.addConstr(p_pv[t] <= k_pv * pv_inst * r_solar[t])  # 产电量≤效率×容量×辐射
```

### 能量平衡位置

- **电平衡左侧**（产电）：+p_pv[t]

---

## 2. 燃料电池 (FC)

### 变量定义

| 名称 | 数学符号 | 代码变量 | 类型 |
|------|----------|----------|------|
| 燃料电池装机容量 | p_{inst}^{fc} | fc_inst | 规划变量(标量) |
| 燃料电池产电量 | p_{t}^{fc} | p_fc[t] | 运行变量(时序) |
| 燃料电池产热量 | g_{t}^{fc} | g_fc[t] | 运行变量(时序) |
| 燃料电池耗氢量 | h_{t}^{fc} | h_fc[t] | 运行变量(时序) |

### 参数定义

| 名称 | 数学符号 | 代码变量 | 默认值 | 单位 |
|------|----------|----------|--------|------|
| 最大装机容量 | p_{max}^{fc} | fc_max | 10000 | kW |
| 电转换效率 | k_{p}^{fc} | k_fc_p | 15 | kWh/kg |
| 热转换效率 | k_{g}^{fc} | k_fc_g | 22 | kWh/kg |
| 热交换效率 | η^{ex} | eta_ex | 0.95 | - |
| 装机价格 | cost^{fc} | cost_fc | 8000 | 元/kW |
| 使用寿命 | life^{fc} | life_fc | 10 | 年 |

### 约束条件

```python
# 容量约束
model.addConstr(fc_inst <= fc_max)

# 运行约束
for t in range(period):
    model.addConstr(p_fc[t] == k_fc_p * h_fc[t])           # 产电 = 电效率 × 耗氢
    model.addConstr(g_fc[t] <= eta_ex * k_fc_g * h_fc[t])   # 产热 ≤ 热交换效率 × 热效率 × 耗氢
    model.addConstr(p_fc[t] <= fc_inst)                      # 产电 ≤ 装机容量
```

### 能量平衡位置

- **电平衡左侧**（产电）：+p_fc[t]
- **热平衡左侧**（产热）：+g_fc[t]
- **氢平衡右侧**（耗氢）：-h_fc[t]

---

## 3. 太阳能集热器 (SC)

### 变量定义

| 名称 | 数学符号 | 代码变量 | 类型 |
|------|----------|----------|------|
| 集热器装机容量 | s_{inst}^{sc} | sc_inst | 规划变量(标量) |
| 集热器产热量 | g_{t}^{sc} | g_sc[t] | 运行变量(时序) |

### 参数定义

| 名称 | 数学符号 | 代码变量 | 默认值 | 单位 |
|------|----------|----------|--------|------|
| 最大装机容量 | s_{max}^{sc} | sc_max | 10000 | m² |
| 转换效率 | k^{sc} | k_sc | 0.72 | - |
| 装机价格 | cost^{sc} | cost_sc | 800 | 元/m² |
| 使用寿命 | life^{sc} | life_sc | 20 | 年 |

### 约束条件

```python
model.addConstr(sc_inst <= sc_max)

for t in range(period):
    model.addConstr(g_sc[t] <= k_sc * sc_inst * r_solar[t])  # 产热 ≤ 效率 × 容量 × 辐射
```

### 能量平衡位置

- **热平衡左侧**（产热）：+g_sc[t]

---

## 4. 电解槽 (EL)

### 变量定义

| 名称 | 数学符号 | 代码变量 | 类型 |
|------|----------|----------|------|
| 电解槽装机容量 | p_{inst}^{el} | el_inst | 规划变量(标量) |
| 电解槽产氢量 | h_{t}^{el} | h_el[t] | 运行变量(时序) |
| 电解槽耗电量 | p_{t}^{el} | p_el[t] | 运行变量(时序) |

### 参数定义

| 名称 | 数学符号 | 代码变量 | 默认值 | 单位 |
|------|----------|----------|--------|------|
| 最大装机容量 | p_{max}^{el} | el_max | 10000 | kW |
| 转换效率 | k^{el} | k_el | 0.0182 | kg/kWh |
| 装机价格 | cost^{el} | cost_el | 2240 | 元/kW |
| 使用寿命 | life^{el} | life_el | 7 | 年 |

### 约束条件

```python
model.addConstr(el_inst <= el_max)

for t in range(period):
    model.addConstr(h_el[t] <= k_el * p_el[t])   # 产氢 ≤ 效率 × 耗电
    model.addConstr(p_el[t] <= el_inst)            # 耗电 ≤ 装机容量
```

### 能量平衡位置

- **氢平衡左侧**（产氢）：+h_el[t]
- **电平衡右侧**（耗电）：-p_el[t]

---

## 5. 电锅炉 (EB)

### 变量定义

| 名称 | 数学符号 | 代码变量 | 类型 |
|------|----------|----------|------|
| 电锅炉装机容量 | p_{inst}^{eb} | eb_inst | 规划变量(标量) |
| 电锅炉产热量 | g_{t}^{eb} | g_eb[t] | 运行变量(时序) |
| 电锅炉耗电量 | p_{t}^{eb} | p_eb[t] | 运行变量(时序) |

### 参数定义

| 名称 | 数学符号 | 代码变量 | 默认值 | 单位 |
|------|----------|----------|--------|------|
| 最大装机容量 | p_{max}^{eb} | eb_max | 10000 | kW |
| 转换效率 | k^{eb} | k_eb | 0.9 | - |
| 装机价格 | cost^{eb} | cost_eb | 500 | 元/kW |
| 使用寿命 | life^{eb} | life_eb | 10 | 年 |

### 约束条件

```python
model.addConstr(eb_inst <= eb_max)

for t in range(period):
    model.addConstr(g_eb[t] == k_eb * p_eb[t])   # 产热 = 效率 × 耗电
    model.addConstr(p_eb[t] <= eb_inst)            # 耗电 ≤ 装机容量
```

### 能量平衡位置

- **热平衡左侧**（产热）：+g_eb[t]
- **电平衡右侧**（耗电）：-p_eb[t]

---

## 6. 空气源热泵 (HP)

### 变量定义

| 名称 | 数学符号 | 代码变量 | 类型 |
|------|----------|----------|------|
| 热泵装机容量 | p_{inst}^{hp} | hp_inst | 规划变量(标量) |
| 热泵产热量 | g_{t}^{hp} | g_hp[t] | 运行变量(时序) |
| 热泵产冷量 | q_{t}^{hp} | q_hp[t] | 运行变量(时序) |
| 热泵总耗电量 | p_{t}^{hp} | p_hp[t] | 运行变量(时序) |
| 热泵制热耗电量 | p_{t}^{hp,g} | p_hp_g[t] | 运行变量(时序) |
| 热泵制冷耗电量 | p_{t}^{hp,q} | p_hp_q[t] | 运行变量(时序) |

### 参数定义

| 名称 | 数学符号 | 代码变量 | 默认值 | 单位 |
|------|----------|----------|--------|------|
| 最大装机容量 | p_{max}^{hp} | hp_max | 10000 | kW |
| 热转换效率 | k_{g}^{hp} | k_hp_g | 2.0 | - |
| 冷转换效率 | k_{q}^{hp} | k_hp_q | 3.0 | - |
| 装机价格 | cost^{hp} | cost_hp | 3000 | 元/kW |
| 使用寿命 | life^{hp} | life_hp | 15 | 年 |

### 约束条件

```python
model.addConstr(hp_inst <= hp_max)

for t in range(period):
    model.addConstr(g_hp[t] <= k_hp_g * p_hp_g[t])   # 产热 ≤ 热效率 × 制热耗电
    model.addConstr(q_hp[t] <= k_hp_q * p_hp_q[t])   # 产冷 ≤ 冷效率 × 制冷耗电
    model.addConstr(p_hp[t] == p_hp_g[t] + p_hp_q[t]) # 总耗电 = 制热耗电 + 制冷耗电
    model.addConstr(p_hp[t] <= hp_inst)                # 总耗电 ≤ 装机容量
```

### 能量平衡位置

- **热平衡左侧**（产热）：+g_hp[t]
- **冷平衡左侧**（产冷）：+q_hp[t]
- **电平衡右侧**（耗电）：-p_hp[t]

---

## 7. 地源热泵 (GHP)

### 变量定义

| 名称 | 数学符号 | 代码变量 | 类型 |
|------|----------|----------|------|
| 地源热泵装机容量 | p_{inst}^{ghp} | ghp_inst | 规划变量(标量) |
| 地源热泵产热量 | g_{t}^{ghp} | g_ghp[t] | 运行变量(时序) |
| 地源热泵产冷量 | q_{t}^{ghp} | q_ghp[t] | 运行变量(时序) |
| 地源热泵总耗电量 | p_{t}^{ghp} | p_ghp[t] | 运行变量(时序) |
| 地源热泵制热耗电量 | p_{t}^{ghp,g} | p_ghp_g[t] | 运行变量(时序) |
| 地源热泵制冷耗电量 | p_{t}^{ghp,q} | p_ghp_q[t] | 运行变量(时序) |

### 参数定义

| 名称 | 数学符号 | 代码变量 | 默认值 | 单位 |
|------|----------|----------|--------|------|
| 最大装机容量 | p_{max}^{ghp} | ghp_max | 10000 | kW |
| 热转换效率 | k_{g}^{ghp} | k_ghp_g | 3.54 | - |
| 冷转换效率 | k_{q}^{ghp} | k_ghp_q | 4.5 | - |
| 装机价格 | cost^{ghp} | cost_ghp | 6000 | 元/kW |
| 使用寿命 | life^{ghp} | life_ghp | 15 | 年 |

### 约束条件

```python
model.addConstr(ghp_inst <= ghp_max)

for t in range(period):
    model.addConstr(g_ghp[t] <= k_ghp_g * p_ghp_g[t])     # 产热 ≤ 热效率 × 制热耗电
    model.addConstr(q_ghp[t] <= k_ghp_q * p_ghp_q[t])     # 产冷 ≤ 冷效率 × 制冷耗电
    model.addConstr(p_ghp[t] == p_ghp_g[t] + p_ghp_q[t])  # 总耗电 = 制热耗电 + 制冷耗电
    model.addConstr(p_ghp[t] <= ghp_inst)                  # 总耗电 ≤ 装机容量
```

### 能量平衡位置

- **热平衡左侧**（产热）：+g_ghp[t]
- **冷平衡左侧**（产冷）：+q_ghp[t]
- **电平衡右侧**（耗电）：-p_ghp[t]

---

## 8. 燃气锅炉 (GB)

### 变量定义

| 名称 | 数学符号 | 代码变量 | 类型 |
|------|----------|----------|------|
| 燃气锅炉装机容量 | p_{inst}^{gb} | gb_inst | 规划变量(标量) |
| 燃气锅炉产热量 | g_{t}^{gb} | g_gb[t] | 运行变量(时序) |
| 燃气锅炉耗气量 | f_{t}^{gb} | f_gb[t] | 运行变量(时序) |

### 参数定义

| 名称 | 数学符号 | 代码变量 | 默认值 | 单位 |
|------|----------|----------|--------|------|
| 最大装机容量 | p_{max}^{gb} | gb_max | 10000 | kW |
| 转换效率 | k^{gb} | k_gb | 0.9 | - |
| 天然气热值 | LHV^{ng} | LHV_ng | 10 | kWh/kg |
| 装机价格 | cost^{gb} | cost_gb | 500 | 元/kW |
| 使用寿命 | life^{gb} | life_gb | 10 | 年 |

### 约束条件

```python
model.addConstr(gb_inst <= gb_max)

for t in range(period):
    model.addConstr(g_gb[t] == k_gb * f_gb[t] * LHV_ng)   # 产热 = 效率 × 耗气 × 热值
    model.addConstr(g_gb[t] <= gb_inst)                      # 产热 ≤ 装机容量
```

### 能量平衡位置

- **热平衡左侧**（产热）：+g_gb[t]
- **天然气平衡右侧**（耗气）：-f_gb[t]

---

## 9. 冷水机组 (CH)

### 变量定义

| 名称 | 数学符号 | 代码变量 | 类型 |
|------|----------|----------|------|
| 冷水机组装机容量 | p_{inst}^{ch} | ch_inst | 规划变量(标量) |
| 冷水机组制冷量 | q_{t}^{ch} | q_ch[t] | 运行变量(时序) |
| 冷水机组耗电量 | p_{t}^{ch} | p_ch[t] | 运行变量(时序) |

### 参数定义

| 名称 | 数学符号 | 代码变量 | 默认值 | 单位 |
|------|----------|----------|--------|------|
| 最大装机容量 | p_{max}^{ch} | ch_max | 10000 | kW |
| 能效比 | cop^{ch} | cop_ch | 4.5 | - |
| 装机价格 | cost^{ch} | cost_ch | 3000 | 元/kW |
| 使用寿命 | life^{ch} | life_ch | 10 | 年 |

### 约束条件

```python
model.addConstr(ch_inst <= ch_max)

for t in range(period):
    model.addConstr(q_ch[t] == cop_ch * p_ch[t])   # 制冷 = COP × 耗电
    model.addConstr(p_ch[t] <= ch_inst)              # 耗电 ≤ 装机容量
```

### 能量平衡位置

- **冷平衡左侧**（产冷）：+q_ch[t]
- **电平衡右侧**（耗电）：-p_ch[t]

---

## 10. 吸收式制冷机 (ABC)

### 变量定义

| 名称 | 数学符号 | 代码变量 | 类型 |
|------|----------|----------|------|
| 吸收式制冷机装机容量 | g_{inst}^{abc} | abc_inst | 规划变量(标量) |
| 吸收式制冷机用热量 | g_{t}^{abc} | g_abc[t] | 运行变量(时序) |
| 吸收式制冷机制冷量 | q_{t}^{abc} | q_abc[t] | 运行变量(时序) |

### 参数定义

| 名称 | 数学符号 | 代码变量 | 默认值 | 单位 |
|------|----------|----------|--------|------|
| 最大装机容量 | g_{max}^{abc} | abc_max | 10000 | kW |
| 制冷效率 | k^{abc} | k_abc | 1.0 | - |
| 装机价格 | cost^{abc} | cost_abc | 3000 | 元/kW |
| 使用寿命 | life^{abc} | life_abc | 10 | 年 |

### 约束条件

```python
model.addConstr(abc_inst <= abc_max)

for t in range(period):
    model.addConstr(q_abc[t] == k_abc * g_abc[t])   # 制冷 = 效率 × 用热
    model.addConstr(g_abc[t] <= abc_inst)              # 用热 ≤ 装机容量
```

### 能量平衡位置

- **热平衡右侧**（耗热）：-g_abc[t]
- **冷平衡左侧**（产冷）：+q_abc[t]

---

## 11. 储氢罐 (HST)

### 变量定义

| 名称 | 数学符号 | 代码变量 | 类型 |
|------|----------|----------|------|
| 储氢罐装机容量 | h_{inst}^{hst} | hst_inst | 规划变量(标量) |
| 储氢罐储氢量 | h_{t}^{hst} | h_hst[t] | 运行变量(时序) |
| 储氢罐储氢变化量 | Δh_{t}^{hst} | delta_h_hst[t] | 运行变量(时序) |

### 参数定义

| 名称 | 数学符号 | 代码变量 | 默认值 | 单位 |
|------|----------|----------|--------|------|
| 最大装机容量 | h_{max}^{hst} | hst_max | 10000 | kg |
| 装机价格 | cost^{hst} | cost_hst | 3000 | 元/kg |
| 使用寿命 | life^{hst} | life_hst | 15 | 年 |

### 约束条件

```python
M = 1e7  # 大M

model.addConstr(hst_inst <= hst_max)

# 储氢量约束
for t in range(period):
    model.addConstr(h_hst[t] <= hst_inst)   # 储氢量 ≤ 装机容量

# 储氢变化量约束
for t in range(period - 1):
    model.addConstr(delta_h_hst[t] == h_hst[t + 1] - h_hst[t])   # 变化量 = 下一时刻 - 当前时刻

# 周期性约束（调度周期结束时与初始状态一致）
model.addConstr(delta_h_hst[-1] == h_hst[0] - h_hst[-1])
```

### 能量平衡位置

- **氢平衡右侧**（储氢时）：-delta_h_hst[t]（当delta > 0）
- **氢平衡左侧**（放氢时）：+delta_h_hst[t]（当delta < 0）

---

## 12. 热水箱 (HT)

### 变量定义

| 名称 | 数学符号 | 代码变量 | 类型 |
|------|----------|----------|------|
| 蓄水箱装机容量 | m_{inst}^{tank} | tank_inst | 规划变量(标量) |
| 热水箱水温 | t_{t}^{ht} | t_ht[t] | 运行变量(时序) |
| 热水箱供热量 | g_{t}^{ht} | g_ht[t] | 运行变量(时序) |
| 热水箱储热变化量 | Δg_{t}^{ht} | delta_g_ht[t] | 运行变量(时序) |
| 热水箱热损失量 | g_{t}^{ht,loss} | g_ht_loss[t] | 运行变量(时序) |

### 参数定义

| 名称 | 数学符号 | 代码变量 | 默认值 | 单位 |
|------|----------|----------|--------|------|
| 最大装机容量 | m_{max}^{tank} | tank_max | 10000 | kg |
| 热损失系数 | μ_{loss}^{tank} | mu_tank_loss | 0.1 | - |
| 温度上限 | t_{max}^{ht} | t_ht_max | 80 | °C |
| 温度下限 | t_{min}^{ht} | t_ht_min | 20 | °C |
| 装机价格 | cost^{tank} | cost_tank | 5 | 元/kg |
| 使用寿命 | life^{tank} | life_tank | 20 | 年 |

### 常数

```python
c_water = 4.2 / 3600  # 水的比热容 kWh/(kg·°C)
```

### 约束条件

```python
model.addConstr(tank_inst <= tank_max)

for t in range(period):
    # 供热量 = -储热变化量 - 热损失
    model.addConstr(g_ht[t] == -delta_g_ht[t] - g_ht_loss[t])
    # 热损失 = 损失系数 × 比热 × 水量 × (当前温度 - 环境温度)
    model.addConstr(g_ht_loss[t] == mu_tank_loss * c_water * tank_inst * (t_ht[t] - t_ht_min))

# 储热变化量
for t in range(period - 1):
    model.addConstr(delta_g_ht[t] == c_water * tank_inst * (t_ht[t + 1] - t_ht[t]))

# 周期性约束
model.addConstr(delta_g_ht[-1] == c_water * tank_inst * (t_ht[0] - t_ht[-1]))
```

### 能量平衡位置

- **热平衡左侧**（放热）：+g_ht[t]（当g_ht > 0）
- **热平衡右侧**（储热）：-g_ht[t]（当g_ht < 0）

---

## 13. 冷水箱 (CT)

### 变量定义

| 名称 | 数学符号 | 代码变量 | 类型 |
|------|----------|----------|------|
| 蓄水箱装机容量 | m_{inst}^{tank} | tank_inst | 规划变量(标量) |
| 冷水箱水温 | t_{t}^{ct} | t_ct[t] | 运行变量(时序) |
| 冷水箱供冷量 | q_{t}^{ct} | q_ct[t] | 运行变量(时序) |
| 冷水箱储冷变化量 | Δq_{t}^{ct} | delta_q_ct[t] | 运行变量(时序) |

### 参数定义

| 名称 | 数学符号 | 代码变量 | 默认值 | 单位 |
|------|----------|----------|--------|------|
| 温度上限 | t_{max}^{ct} | t_ct_max | 13 | °C |
| 温度下限 | t_{min}^{ct} | t_ct_min | 4 | °C |

### 约束条件

```python
for t in range(period):
    # 供冷量 = -储冷变化量（冷损失忽略不计）
    model.addConstr(q_ct[t] == -delta_q_ct[t])

# 储冷变化量
for t in range(period - 1):
    model.addConstr(delta_q_ct[t] == -c_water * tank_inst * (t_ct[t + 1] - t_ct[t]))

# 周期性约束
model.addConstr(delta_q_ct[-1] == -c_water * tank_inst * (t_ct[0] - t_ct[-1]))
```

### 能量平衡位置

- **冷平衡左侧**（放冷）：+q_ct[t]（当q_ct > 0）
- **冷平衡右侧**（储冷）：-q_ct[t]（当q_ct < 0）

---

## 14. 蓄电池 (BS)

### 变量定义

| 名称 | 数学符号 | 代码变量 | 类型 |
|------|----------|----------|------|
| 蓄电池装机容量 | e_{inst}^{bs} | bs_inst | 规划变量(标量) |
| 蓄电池储电量 | e_{t}^{bs} | e_bs[t] | 运行变量(时序) |
| 蓄电池充电功率 | p_{t}^{bs,ch} | p_bs_ch[t] | 运行变量(时序) |
| 蓄电池放电功率 | p_{t}^{bs,dis} | p_bs_dis[t] | 运行变量(时序) |

### 参数定义

| 名称 | 数学符号 | 代码变量 | 默认值 | 单位 |
|------|----------|----------|--------|------|
| 最大装机容量 | e_{max}^{bs} | bs_max | 10000 | kWh |
| 充电效率 | η^{ch} | eta_ch | 0.95 | - |
| 放电效率 | η^{dis} | eta_dis | 0.95 | - |
| 装机价格 | cost^{bs} | cost_bs | 1500 | 元/kWh |
| 使用寿命 | life^{bs} | life_bs | 10 | 年 |

### 约束条件

```python
model.addConstr(bs_inst <= bs_max)

for t in range(period):
    model.addConstr(e_bs[t] <= bs_inst)                    # 储电量 ≤ 装机容量
    model.addConstr(p_bs_ch[t] <= bs_inst)                  # 充电功率 ≤ 装机容量
    model.addConstr(p_bs_dis[t] <= bs_inst)                 # 放电功率 ≤ 装机容量

# 储电量变化
for t in range(period - 1):
    model.addConstr(e_bs[t + 1] == e_bs[t] + eta_ch * p_bs_ch[t] - p_bs_dis[t] / eta_dis)

# 周期性约束
model.addConstr(e_bs[0] == e_bs[-1] + eta_ch * p_bs_ch[-1] - p_bs_dis[-1] / eta_dis)
```

### 能量平衡位置

- **电平衡左侧**（放电）：+p_bs_dis[t]
- **电平衡右侧**（充电）：-p_bs_ch[t]

---

## 设备约束检查清单

在生成代码时，确保：

1. **每个设备都有容量约束**：`{prefix}_inst <= {prefix}_max`
2. **每个时序变量都有运行约束**：效率、功率等限制
3. **能量平衡中的每个设备都有对应的约束**
4. **储能设备有周期性约束**：调度周期结束时与初始状态一致
5. **目标函数包含所有设备的年化投资成本**
