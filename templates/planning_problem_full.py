"""
能源系统容量规划优化问题 - 完整代码模板

本模板基于ChickenPlan4LLM项目的example4prompts.py提取
适用于：零碳园区、数据中心、综合能源系统的容量规划
"""

import gurobipy as gp
from gurobipy import GRB
import numpy as np


def planning_problem(period_data, input_param):
    """
    能源系统容量规划优化问题
    
    参数:
        period_data: dict, 时序数据
            - p_load: 电负荷 (list/array, kWh)
            - g_load: 热负荷 (list/array, kWh)
            - q_load: 冷负荷 (list/array, kWh)
            - r_solar: 太阳辐射强度 (list/array, W/m²)
        input_param: dict, 优化参数
            - load: 负荷信息 (province, building_type, p_max, g_max, q_max)
            - price: 价格信息 (TOU_power, p_sell_price, g_price, q_price, h_price, h_sell_price)
            - device: 设备参数 (各设备的效率、价格、容量上限等)
            - carbon: 碳排放因子 (alpha_e)
    
    返回:
        model: Gurobi模型对象
        planning_result: dict, 规划结果（装机容量）
        operation_value: dict, 运行数据（逐时运行曲线）
    """
    # ===== 常数 =====
    c_water = 4.2 / 3600  # 水的比热容 kWh/(kg·°C)
    M = 1e7  # 大M常数

    # ===== 创建模型 =====
    model = gp.Model("EnergySystemPlanning")

    # ===== 参数提取 =====
    # --- 时序数据 ---
    period = len(period_data["p_load"])
    p_load = np.array(period_data["p_load"])
    g_load = np.array(period_data["g_load"])
    q_load = np.array(period_data["q_load"])
    r_solar = np.array(period_data["r_solar"])

    # 展示负荷信息
    print("-" * 10 + " g, q, e_load " + "-" * 10)
    print("热负荷总量：{}，冷负荷总量：{}，电负荷总量：{}".format(sum(g_load), sum(q_load), sum(p_load)))
    print("热负荷峰值：{}，冷负荷峰值：{}，电负荷峰值：{}".format(max(g_load), max(q_load), max(p_load)))
    print("-" * 50)

    # --- 碳排放因子 ---
    alpha_e = input_param["carbon"]["alpha_e"]  # 电网排放因子 kg/kWh

    # --- 能源价格 ---
    p_price = input_param["price"]["TOU_power"]  # 分时电价（24小时）
    p_sell_price = input_param["price"]["p_sell_price"]  # 卖电价格
    h_price = input_param["price"]["h_price"]  # 买氢价格
    h_sell_price = input_param["price"]["h_sell_price"]  # 卖氢价格

    # --- 设备价格 ---
    cost_pv = input_param["device"]["pv"]["cost_pv"]  # 光伏单价 (元/m²)
    cost_sc = input_param["device"]["sc"]["cost_sc"]  # 集热器单价 (元/m²)
    cost_fc = input_param["device"]["fc"]["cost_fc"]  # 燃料电池单价 (元/kW)
    cost_el = input_param["device"]["el"]["cost_el"]  # 电解槽单价 (元/kW)
    cost_eb = input_param["device"]["eb"]["cost_eb"]  # 电锅炉单价 (元/kW)
    cost_hp = input_param["device"]["hp"]["cost_hp"]  # 热泵单价 (元/kW)
    cost_ghp = input_param["device"]["ghp"]["cost_ghp"]  # 地源热泵单价 (元/kW)
    cost_hst = input_param["device"]["hst"]["cost_hst"]  # 储氢罐单价 (元/kg)
    cost_tank = input_param["device"]["tank"]["cost_tank"]  # 蓄水箱单价 (元/kg)

    # --- 设备效率 ---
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

    # --- 设备容量上限 ---
    pv_max = input_param["device"]["pv"]["pv_max"]
    fc_max = input_param["device"]["fc"]["fc_max"]
    el_max = input_param["device"]["el"]["el_max"]
    eb_max = input_param["device"]["eb"]["eb_max"]
    hp_max = input_param["device"]["hp"]["hp_max"]
    ghp_max = input_param["device"]["ghp"]["ghp_max"]
    hst_max = input_param["device"]["hst"]["hst_max"]
    tank_max = input_param["device"]["tank"]["tank_max"]

    # --- 设备寿命 ---
    life_pv = input_param["device"]["pv"]["life_pv"]
    life_sc = input_param["device"]["sc"]["life_sc"]
    life_fc = input_param["device"]["fc"]["life_fc"]
    life_el = input_param["device"]["el"]["life_el"]
    life_eb = input_param["device"]["eb"]["life_eb"]
    life_hp = input_param["device"]["hp"]["life_hp"]
    life_ghp = input_param["device"]["ghp"]["life_ghp"]
    life_hst = input_param["device"]["hst"]["life_hst"]
    life_tank = input_param["device"]["tank"]["life_tank"]

    # --- 蓄水箱温度参数 ---
    t_ht_min = input_param["device"]["tank"]["t_ht_min"]
    t_ht_max = input_param["device"]["tank"]["t_ht_max"]
    t_ct_min = input_param["device"]["tank"]["t_ct_min"]
    t_ct_max = input_param["device"]["tank"]["t_ct_max"]

    # ===== 变量定义 =====
    # --- 市场交易变量 ---
    p_pur = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_pur[{t}]") for t in range(period)]
    p_sell = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_sell[{t}]") for t in range(period)]
    h_pur = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"h_pur[{t}]") for t in range(period)]
    h_sell = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"h_sell[{t}]") for t in range(period)]

    # --- 光伏板 ---
    pv_inst = model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=pv_max, name="pv_inst")
    p_pv = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_pv[{t}]") for t in range(period)]

    # --- 太阳能集热器 ---
    sc_inst = model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=sc_max if 'sc_max' in dir() else 10000, name="sc_inst")
    g_sc = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"g_sc[{t}]") for t in range(period)]

    # --- 燃料电池 ---
    fc_inst = model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=fc_max, name="fc_inst")
    h_fc = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"h_fc[{t}]") for t in range(period)]
    p_fc = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_fc[{t}]") for t in range(period)]
    g_fc = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"g_fc[{t}]") for t in range(period)]

    # --- 电解槽 ---
    el_inst = model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=el_max, name="el_inst")
    h_el = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"h_el[{t}]") for t in range(period)]
    p_el = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_el[{t}]") for t in range(period)]

    # --- 电锅炉 ---
    eb_inst = model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=eb_max, name="eb_inst")
    g_eb = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"g_eb[{t}]") for t in range(period)]
    p_eb = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_eb[{t}]") for t in range(period)]

    # --- 空气源热泵 ---
    hp_inst = model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=hp_max, name="hp_inst")
    g_hp = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"g_hp[{t}]") for t in range(period)]
    q_hp = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"q_hp[{t}]") for t in range(period)]
    p_hp = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_hp[{t}]") for t in range(period)]
    p_hp_g = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_hp_g[{t}]") for t in range(period)]
    p_hp_q = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_hp_q[{t}]") for t in range(period)]

    # --- 地源热泵 ---
    ghp_inst = model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=ghp_max, name="ghp_inst")
    g_ghp = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"g_ghp[{t}]") for t in range(period)]
    q_ghp = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"q_ghp[{t}]") for t in range(period)]
    p_ghp = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_ghp[{t}]") for t in range(period)]
    p_ghp_g = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_ghp_g[{t}]") for t in range(period)]
    p_ghp_q = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"p_ghp_q[{t}]") for t in range(period)]

    # --- 储氢罐 ---
    hst_inst = model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=hst_max, name="hst_inst")
    h_hst = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, name=f"h_hst[{t}]") for t in range(period)]
    delta_h_hst = [model.addVar(vtype=GRB.CONTINUOUS, lb=-M, name=f"delta_h_hst[{t}]") for t in range(period)]

    # --- 蓄水箱（热水箱/冷水箱共用） ---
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

    # ===== 更新模型 =====
    model.update()

    # ===== 约束条件 =====
    # --- 设备约束 ---
    # 光伏板
    model.addConstr(pv_inst <= pv_max)
    for t in range(period):
        model.addConstr(p_pv[t] <= k_pv * pv_inst * r_solar[t])

    # 太阳能集热器
    model.addConstr(sc_inst <= sc_max if 'sc_max' in dir() else 10000)
    for t in range(period):
        model.addConstr(g_sc[t] <= k_sc * sc_inst * r_solar[t])

    # 燃料电池
    model.addConstr(fc_inst <= fc_max)
    for t in range(period):
        model.addConstr(p_fc[t] == k_fc_p * h_fc[t])
        model.addConstr(g_fc[t] <= eta_ex * k_fc_g * h_fc[t])
        model.addConstr(p_fc[t] <= fc_inst)

    # 电解槽
    model.addConstr(el_inst <= el_max)
    for t in range(period):
        model.addConstr(h_el[t] <= k_el * p_el[t])
        model.addConstr(p_el[t] <= el_inst)

    # 电锅炉
    model.addConstr(eb_inst <= eb_max)
    for t in range(period):
        model.addConstr(g_eb[t] == k_eb * p_eb[t])
        model.addConstr(p_eb[t] <= eb_inst)

    # 空气源热泵
    model.addConstr(hp_inst <= hp_max)
    for t in range(period):
        model.addConstr(g_hp[t] <= k_hp_g * p_hp_g[t])
        model.addConstr(q_hp[t] <= k_hp_q * p_hp_q[t])
        model.addConstr(p_hp[t] == p_hp_g[t] + p_hp_q[t])
        model.addConstr(p_hp[t] <= hp_inst)

    # 地源热泵
    model.addConstr(ghp_inst <= ghp_max)
    for t in range(period):
        model.addConstr(g_ghp[t] <= k_ghp_g * p_ghp_g[t])
        model.addConstr(q_ghp[t] <= k_ghp_q * p_ghp_q[t])
        model.addConstr(p_ghp[t] == p_ghp_g[t] + p_ghp_q[t])
        model.addConstr(p_ghp[t] <= ghp_inst)

    # 储氢罐
    model.addConstr(hst_inst <= hst_max)
    for t in range(period):
        model.addConstr(h_hst[t] <= hst_inst)

    # 蓄水箱
    model.addConstr(tank_inst <= tank_max)

    # 热水箱约束
    for t in range(period):
        model.addConstr(g_ht[t] == -delta_g_ht[t] - g_ht_loss[t])
        model.addConstr(g_ht_loss[t] == mu_tank_loss * c_water * tank_inst * (t_ht[t] - t_ht_min))

    # 冷水箱约束
    for t in range(period):
        model.addConstr(q_ct[t] == -delta_q_ct[t])

    # 储能设备周期性约束
    for t in range(period - 1):
        model.addConstr(delta_h_hst[t] == h_hst[t + 1] - h_hst[t])
        model.addConstr(delta_g_ht[t] == c_water * tank_inst * (t_ht[t + 1] - t_ht[t]))
        model.addConstr(delta_q_ct[t] == -c_water * tank_inst * (t_ct[t + 1] - t_ct[t]))

    # 周期结束约束
    model.addConstr(delta_h_hst[-1] == h_hst[0] - h_hst[-1])
    model.addConstr(delta_g_ht[-1] == c_water * tank_inst * (t_ht[0] - t_ht[-1]))
    model.addConstr(delta_q_ct[-1] == -c_water * tank_inst * (t_ct[0] - t_ct[-1]))

    # --- 能量平衡约束 ---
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
        
        # 氢平衡
        model.addConstr(
            h_pur[t] + h_el[t] - h_fc[t] - h_sell[t] 
            == delta_h_hst[t]
        )

    # ===== 目标函数 =====
    # 年化投资成本（CAPEX）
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

    # 运行成本（OPEX）
    opex = (
        gp.quicksum([p_pur[t] * p_price[t % 24] for t in range(period)])
        - gp.quicksum([p_sell[t] for t in range(period)]) * p_sell_price
        + gp.quicksum([h_pur[t] for t in range(period)]) * h_price
        - gp.quicksum([h_sell[t] for t in range(period)]) * h_sell_price
    )

    # 设置目标函数
    model.setObjective(capex + opex, GRB.MINIMIZE)

    return model


def run_model(model):
    """
    运行优化模型并提取结果
    
    参数:
        model: Gurobi模型对象
    
    返回:
        planning_result: dict, 规划结果
        operation_value: dict, 运行数据
    """
    # 求解参数
    model.params.NonConvex = 2
    model.params.MIPGap = 0.01

    # 求解
    try:
        model.optimize()
    except gp.GurobiError:
        print("Optimize failed due to non-convexity")
        return None, None

    # 检查状态
    if model.status == GRB.INFEASIBLE or model.status == 4:
        print("Model is infeasible")
        model.computeIIS()
        model.write("model.ilp")
        return None, None

    # 提取变量
    var_dict = {}
    model.update()
    for var in model.getVars():
        import re
        match = re.match(r"(.+?)[_\(\[](\d+)[\]\)]?$", var.varName)
        if match:
            var_name = match.group(1)
            var_i = int(match.group(2))
            if var_name in var_dict:
                var_dict[var_name][var_i] = var
            else:
                var_dict[var_name] = {var_i: var}
        else:
            var_name = var.varName
            var_dict[var_name] = var

    # 提取结果
    planning_result = {}
    operation_value = {}
    for var_name, var in var_dict.items():
        if not isinstance(var, dict):
            planning_result[var_name] = var.X
        else:
            if all(isinstance(i, int) for i in var.keys()):
                operation_value[var_name] = [var[i].X for i in range(len(var))]
    
    planning_result["obj"] = model.ObjVal

    return planning_result, operation_value


# ===== 使用示例 =====
if __name__ == "__main__":
    # 示例参数
    period = 24  # 调度周期（24小时）
    
    # 时序数据（示例）
    period_data = {
        "p_load": [100 + 50 * np.sin(2 * np.pi * t / 24) for t in range(period)],
        "g_load": [200 + 100 * np.sin(2 * np.pi * t / 24 - np.pi/4) for t in range(period)],
        "q_load": [150 + 80 * np.sin(2 * np.pi * t / 24 + np.pi/4) for t in range(period)],
        "r_solar": [max(0, 500 * np.sin(np.pi * (t - 6) / 12)) if 6 <= t <= 18 else 0 for t in range(period)]
    }
    
    # 优化参数（示例）
    input_param = {
        "load": {
            "province": "Shaanxi",
            "building_type": "Hotel",
            "p_max": 300,
            "g_max": 4000,
            "q_max": 2000
        },
        "price": {
            "TOU_power": [0.5] * 24,
            "p_sell_price": 0,
            "g_price": 5.4,
            "q_price": 9.5,
            "h_price": 20,
            "h_sell_price": 15
        },
        "device": {
            "pv": {"pv_max": 10000, "pv_min": 0, "cost_pv": 700, "life_pv": 20, "k_pv": 0.21},
            "sc": {"sc_max": 10000, "sc_min": 0, "cost_sc": 800, "life_sc": 20, "k_sc": 0.72},
            "fc": {"fc_max": 10000, "fc_min": 0, "cost_fc": 8000, "life_fc": 10, "k_fc_p": 15, "k_fc_g": 22, "eta_ex": 0.95},
            "el": {"el_max": 10000, "el_min": 0, "cost_el": 2240, "life_el": 7, "k_el": 0.0182},
            "eb": {"eb_max": 10000, "eb_min": 0, "cost_eb": 500, "life_eb": 10, "k_eb": 0.9},
            "hp": {"hp_max": 10000, "hp_min": 0, "cost_hp": 3000, "life_hp": 15, "k_hp_g": 2, "k_hp_q": 3},
            "ghp": {"ghp_max": 10000, "ghp_min": 0, "cost_ghp": 6000, "life_ghp": 15, "k_ghp_g": 3.54, "k_ghp_q": 4.5},
            "hst": {"hst_max": 10000, "hst_min": 0, "cost_hst": 3000, "life_hst": 15},
            "tank": {
                "tank_max": 10000, "tank_min": 0, "cost_tank": 5, "life_tank": 20,
                "t_ht_max": 80, "t_ht_min": 20, "t_ct_max": 13, "t_ct_min": 4, "mu_tank_loss": 0.1
            }
        },
        "carbon": {"alpha_e": 0.5839}
    }
    
    # 运行优化
    model = planning_problem(period_data, input_param)
    planning_result, operation_value = run_model(model)
    
    if planning_result:
        print("\n" + "=" * 50)
        print("优化结果")
        print("=" * 50)
        for key, value in planning_result.items():
            if key != "obj":
                print(f"{key}: {value:.2f}")
        print(f"\n年化总成本: {planning_result['obj']:.2f} 元")
        print("=" * 50)
