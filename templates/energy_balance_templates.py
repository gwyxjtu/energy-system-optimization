"""
能量平衡约束代码模板

本文件提供能量平衡约束的代码模板
"""

import gurobipy as gp
from gurobipy import GRB


def add_energy_balance_constraints(model, period, 
                                    # 电平衡变量
                                    p_pur, p_pv, p_fc, p_sell, p_el, p_eb, p_hp, p_ghp, p_ch, p_bs_ch, p_bs_dis,
                                    p_load,
                                    # 热平衡变量
                                    g_sc, g_fc, g_eb, g_hp, g_ghp, g_ht, g_abc,
                                    g_load,
                                    # 冷平衡变量
                                    q_hp, q_ghp, q_ch, q_abc, q_ct,
                                    q_load,
                                    # 氢平衡变量（可选）
                                    h_pur=None, h_el=None, h_fc=None, h_sell=None, delta_h_hst=None,
                                    # 天然气平衡变量（可选）
                                    f_pur=None, f_gb=None):
    """
    添加能量平衡约束
    
    参数:
        model: Gurobi模型
        period: 调度周期
        各设备变量列表（根据实际使用的设备传入）
        各负荷列表
    """
    
    for t in range(period):
        # ===== 电平衡 =====
        power_supply = (
            (p_pur[t] if p_pur else 0)          # 购电
            + (p_pv[t] if p_pv else 0)         # 光伏
            + (p_fc[t] if p_fc else 0)         # 燃料电池
            + (p_bs_dis[t] if p_bs_dis else 0) # 蓄电池放电
        )
        power_demand = (
            p_load[t]                            # 电负荷
            + (p_el[t] if p_el else 0)         # 电解槽
            + (p_eb[t] if p_eb else 0)         # 电锅炉
            + (p_hp[t] if p_hp else 0)         # 热泵
            + (p_ghp[t] if p_ghp else 0)       # 地源热泵
            + (p_ch[t] if p_ch else 0)         # 冷水机组
            + (p_bs_ch[t] if p_bs_ch else 0)   # 蓄电池充电
        )
        model.addConstr(
            power_supply - (p_sell[t] if p_sell else 0) == power_demand
        )
        
        # ===== 热平衡 =====
        heat_supply = (
            (g_sc[t] if g_sc else 0)           # 集热器
            + (g_fc[t] if g_fc else 0)         # 燃料电池
            + (g_eb[t] if g_eb else 0)         # 电锅炉
            + (g_hp[t] if g_hp else 0)         # 热泵
            + (g_ghp[t] if g_ghp else 0)       # 地源热泵
            + (g_ht[t] if g_ht else 0)         # 热水箱
        )
        heat_demand = (
            g_load[t]                            # 热负荷
            + (g_abc[t] if g_abc else 0)       # 吸收式制冷机
        )
        model.addConstr(heat_supply == heat_demand)
        
        # ===== 冷平衡 =====
        cool_supply = (
            (q_hp[t] if q_hp else 0)           # 热泵
            + (q_ghp[t] if q_ghp else 0)       # 地源热泵
            + (q_ch[t] if q_ch else 0)         # 冷水机组
            + (q_abc[t] if q_abc else 0)       # 吸收式制冷机
            + (q_ct[t] if q_ct else 0)         # 冷水箱
        )
        cool_demand = q_load[t]                  # 冷负荷
        model.addConstr(cool_supply == cool_demand)
        
        # ===== 氢平衡（如果有氢能设备） =====
        if h_el is not None or h_fc is not None:
            h2_supply = (
                (h_pur[t] if h_pur else 0)     # 购氢
                + (h_el[t] if h_el else 0)     # 电解槽
            )
            h2_demand = (
                (h_fc[t] if h_fc else 0)       # 燃料电池
                + (h_sell[t] if h_sell else 0) # 卖氢
                + (delta_h_hst[t] if delta_h_hst else 0)  # 储氢变化
            )
            model.addConstr(h2_supply == h2_demand)


def add_simple_energy_balance(model, period, devices, loads):
    """
    简化版能量平衡约束（使用字典传参）
    
    参数:
        model: Gurobi模型
        period: 调度周期
        devices: dict, 设备变量字典
        loads: dict, 负荷数据字典
    """
    # 提取负荷
    p_load = loads['p_load']
    g_load = loads['g_load']
    q_load = loads['q_load']
    
    for t in range(period):
        # ===== 电平衡 =====
        power_supply = (
            devices.get('p_pur', [0]*period)[t]
            + devices.get('p_pv', [0]*period)[t]
            + devices.get('p_fc', [0]*period)[t]
            + devices.get('p_bs_dis', [0]*period)[t]
        )
        power_demand = (
            p_load[t]
            + devices.get('p_el', [0]*period)[t]
            + devices.get('p_eb', [0]*period)[t]
            + devices.get('p_hp', [0]*period)[t]
            + devices.get('p_ghp', [0]*period)[t]
            + devices.get('p_ch', [0]*period)[t]
            + devices.get('p_bs_ch', [0]*period)[t]
        )
        model.addConstr(
            power_supply - devices.get('p_sell', [0]*period)[t] == power_demand
        )
        
        # ===== 热平衡 =====
        heat_supply = (
            devices.get('g_sc', [0]*period)[t]
            + devices.get('g_fc', [0]*period)[t]
            + devices.get('g_eb', [0]*period)[t]
            + devices.get('g_hp', [0]*period)[t]
            + devices.get('g_ghp', [0]*period)[t]
            + devices.get('g_ht', [0]*period)[t]
        )
        heat_demand = (
            g_load[t]
            + devices.get('g_abc', [0]*period)[t]
        )
        model.addConstr(heat_supply == heat_demand)
        
        # ===== 冷平衡 =====
        cool_supply = (
            devices.get('q_hp', [0]*period)[t]
            + devices.get('q_ghp', [0]*period)[t]
            + devices.get('q_ch', [0]*period)[t]
            + devices.get('q_abc', [0]*period)[t]
            + devices.get('q_ct', [0]*period)[t]
        )
        cool_demand = q_load[t]
        model.addConstr(cool_supply == cool_demand)
        
        # ===== 氢平衡 =====
        if 'h_el' in devices or 'h_fc' in devices:
            h2_supply = (
                devices.get('h_pur', [0]*period)[t]
                + devices.get('h_el', [0]*period)[t]
            )
            h2_demand = (
                devices.get('h_fc', [0]*period)[t]
                + devices.get('h_sell', [0]*period)[t]
                + devices.get('delta_h_hst', [0]*period)[t]
            )
            model.addConstr(h2_supply == h2_demand)


# ===== 电平衡模板 =====
def power_balance_template():
    """
    电平衡约束模板
    """
    return """
# 电平衡约束
for t in range(period):
    model.addConstr(
        p_pur[t] + p_pv[t] + p_fc[t] + p_bs_dis[t] - p_sell[t] 
        == p_load[t] + p_el[t] + p_eb[t] + p_hp[t] + p_ghp[t] + p_ch[t] + p_bs_ch[t]
    )
"""


# ===== 热平衡模板 =====
def heat_balance_template():
    """
    热平衡约束模板
    """
    return """
# 热平衡约束
for t in range(period):
    model.addConstr(
        g_sc[t] + g_fc[t] + g_eb[t] + g_hp[t] + g_ghp[t] + g_ht[t] 
        == g_load[t] + g_abc[t]
    )
"""


# ===== 冷平衡模板 =====
def cool_balance_template():
    """
    冷平衡约束模板
    """
    return """
# 冷平衡约束
for t in range(period):
    model.addConstr(
        q_hp[t] + q_ghp[t] + q_ch[t] + q_abc[t] + q_ct[t] 
        == q_load[t]
    )
"""


# ===== 氢平衡模板 =====
def hydrogen_balance_template():
    """
    氢平衡约束模板
    """
    return """
# 氢平衡约束
for t in range(period):
    model.addConstr(
        h_pur[t] + h_el[t] - h_fc[t] - h_sell[t] 
        == delta_h_hst[t]
    )
"""
