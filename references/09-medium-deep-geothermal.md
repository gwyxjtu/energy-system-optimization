# 中深层地源热泵设备定义

中深层地源热泵是一种特殊类型的地源热泵，**只能供热，不能供冷**。

## 设备特性

| 参数 | 值 | 说明 |
|------|-----|------|
| 代码前缀 | ghp_d | 区别于普通地源热泵(ghp) |
| 供热COP | 5-8 | 典型值6 |
| 供冷COP | 0 | 不能供冷 |
| 装机单价 | 3,000-4,000 元/kW | 典型值3,750元/kW |
| 使用寿命 | 20 年 | |
| 最大装机容量 | 项目相关 | 需根据地热资源确定 |

## 与普通地源热泵的区别

| 特性 | 普通地源热泵(GHP) | 中深层地源热泵(GHP_D) |
|------|-------------------|----------------------|
| 供热 | ✅ | ✅ |
| 供冷 | ✅ | ❌ |
| COP | 3.5-4.5 (热) / 4-5 (冷) | 5-8 (热) |
| 井深 | 浅层 (<200m) | 中深层 (200-3000m) |
| 初投资 | 较低 | 较高 |
| 占地面积 | 较大 | 较小 |

## 变量定义

```python
# 中深层地源热泵变量
ghp_d_inst = model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=ghp_d_max, name="ghp_d_inst")
p_ghp_d = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_ghp_d[{t}]") for t in range(period)]
g_ghp_d = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"g_ghp_d[{t}]") for t in range(period)]
```

## 约束代码

```python
# 中深层地源热泵约束（只能供热）
model.addConstr(ghp_d_inst <= ghp_d_max)
for t in range(period):
    model.addConstr(g_ghp_d[t] <= k_ghp_d_g * p_ghp_d[t])  # 产热 = COP × 耗电
    model.addConstr(p_ghp_d[t] <= ghp_d_inst)  # 耗电 ≤ 装机容量
    # 注意：没有供冷约束
```

## 能量平衡位置

- **热平衡左侧**（产热）：+g_ghp_d[t]
- **电平衡右侧**（耗电）：-p_ghp_d[t]
- **冷平衡**：不参与

## 使用场景

- 矿区供热
- 工业园区供热
- 北方地区集中供热
- 替代燃煤锅炉

## 注意事项

1. **不能供冷**：如果项目需要供冷，必须额外配置冷水机组或其他制冷设备
2. **地热资源评估**：中深层地热井需要进行地热资源评估，确定可开采量
3. **井间距**：中深层地热井间距较大，需要足够的场地
4. **回灌要求**：需要满足回灌要求，保护地下水资源
