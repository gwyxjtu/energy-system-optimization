"""
设备约束代码片段

本文件提供各设备的约束代码片段，可根据需要组合使用
"""

# ===== 光伏板约束 =====
def add_pv_constraints(model, period, pv_inst, p_pv, pv_max, k_pv, r_solar):
    """
    添加光伏板约束
    
    参数:
        model: Gurobi模型
        period: 调度周期
        pv_inst: 光伏板装机容量变量
        p_pv: 光伏板产电量变量列表
        pv_max: 最大装机容量
        k_pv: 转换效率
        r_solar: 太阳辐射强度列表
    """
    model.addConstr(pv_inst <= pv_max)
    for t in range(period):
        model.addConstr(p_pv[t] <= k_pv * pv_inst * r_solar[t])


# ===== 太阳能集热器约束 =====
def add_sc_constraints(model, period, sc_inst, g_sc, sc_max, k_sc, r_solar):
    """
    添加太阳能集热器约束
    """
    model.addConstr(sc_inst <= sc_max)
    for t in range(period):
        model.addConstr(g_sc[t] <= k_sc * sc_inst * r_solar[t])


# ===== 燃料电池约束 =====
def add_fc_constraints(model, period, fc_inst, p_fc, g_fc, h_fc, fc_max, k_fc_p, k_fc_g, eta_ex):
    """
    添加燃料电池约束
    """
    model.addConstr(fc_inst <= fc_max)
    for t in range(period):
        model.addConstr(p_fc[t] == k_fc_p * h_fc[t])           # 产电 = 电效率 × 耗氢
        model.addConstr(g_fc[t] <= eta_ex * k_fc_g * h_fc[t])   # 产热 ≤ 热交换效率 × 热效率 × 耗氢
        model.addConstr(p_fc[t] <= fc_inst)                      # 产电 ≤ 装机容量


# ===== 电解槽约束 =====
def add_el_constraints(model, period, el_inst, h_el, p_el, el_max, k_el):
    """
    添加电解槽约束
    """
    model.addConstr(el_inst <= el_max)
    for t in range(period):
        model.addConstr(h_el[t] <= k_el * p_el[t])   # 产氢 ≤ 效率 × 耗电
        model.addConstr(p_el[t] <= el_inst)            # 耗电 ≤ 装机容量


# ===== 电锅炉约束 =====
def add_eb_constraints(model, period, eb_inst, g_eb, p_eb, eb_max, k_eb):
    """
    添加电锅炉约束
    """
    model.addConstr(eb_inst <= eb_max)
    for t in range(period):
        model.addConstr(g_eb[t] == k_eb * p_eb[t])   # 产热 = 效率 × 耗电
        model.addConstr(p_eb[t] <= eb_inst)            # 耗电 ≤ 装机容量


# ===== 空气源热泵约束 =====
def add_hp_constraints(model, period, hp_inst, g_hp, q_hp, p_hp, p_hp_g, p_hp_q, 
                       hp_max, k_hp_g, k_hp_q):
    """
    添加空气源热泵约束
    """
    model.addConstr(hp_inst <= hp_max)
    for t in range(period):
        model.addConstr(g_hp[t] <= k_hp_g * p_hp_g[t])   # 产热 ≤ 热效率 × 制热耗电
        model.addConstr(q_hp[t] <= k_hp_q * p_hp_q[t])   # 产冷 ≤ 冷效率 × 制冷耗电
        model.addConstr(p_hp[t] == p_hp_g[t] + p_hp_q[t]) # 总耗电 = 制热耗电 + 制冷耗电
        model.addConstr(p_hp[t] <= hp_inst)                # 总耗电 ≤ 装机容量


# ===== 地源热泵约束 =====
def add_ghp_constraints(model, period, ghp_inst, g_ghp, q_ghp, p_ghp, p_ghp_g, p_ghp_q,
                        ghp_max, k_ghp_g, k_ghp_q):
    """
    添加地源热泵约束
    """
    model.addConstr(ghp_inst <= ghp_max)
    for t in range(period):
        model.addConstr(g_ghp[t] <= k_ghp_g * p_ghp_g[t])     # 产热 ≤ 热效率 × 制热耗电
        model.addConstr(q_ghp[t] <= k_ghp_q * p_ghp_q[t])     # 产冷 ≤ 冷效率 × 制冷耗电
        model.addConstr(p_ghp[t] == p_ghp_g[t] + p_ghp_q[t])  # 总耗电 = 制热耗电 + 制冷耗电
        model.addConstr(p_ghp[t] <= ghp_inst)                  # 总耗电 ≤ 装机容量


# ===== 燃气锅炉约束 =====
def add_gb_constraints(model, period, gb_inst, g_gb, f_gb, gb_max, k_gb, LHV_ng):
    """
    添加燃气锅炉约束
    """
    model.addConstr(gb_inst <= gb_max)
    for t in range(period):
        model.addConstr(g_gb[t] == k_gb * f_gb[t] * LHV_ng)   # 产热 = 效率 × 耗气 × 热值
        model.addConstr(g_gb[t] <= gb_inst)                      # 产热 ≤ 装机容量


# ===== 冷水机组约束 =====
def add_ch_constraints(model, period, ch_inst, q_ch, p_ch, ch_max, cop_ch):
    """
    添加冷水机组约束
    """
    model.addConstr(ch_inst <= ch_max)
    for t in range(period):
        model.addConstr(q_ch[t] == cop_ch * p_ch[t])   # 制冷 = COP × 耗电
        model.addConstr(p_ch[t] <= ch_inst)              # 耗电 ≤ 装机容量


# ===== 吸收式制冷机约束 =====
def add_abc_constraints(model, period, abc_inst, g_abc, q_abc, abc_max, k_abc):
    """
    添加吸收式制冷机约束
    """
    model.addConstr(abc_inst <= abc_max)
    for t in range(period):
        model.addConstr(q_abc[t] == k_abc * g_abc[t])   # 制冷 = 效率 × 用热
        model.addConstr(g_abc[t] <= abc_inst)              # 用热 ≤ 装机容量


# ===== 储氢罐约束 =====
def add_hst_constraints(model, period, hst_inst, h_hst, delta_h_hst, hst_max, M=1e7):
    """
    添加储氢罐约束
    """
    model.addConstr(hst_inst <= hst_max)
    
    # 储氢量约束
    for t in range(period):
        model.addConstr(h_hst[t] <= hst_inst)
    
    # 储氢变化量约束
    for t in range(period - 1):
        model.addConstr(delta_h_hst[t] == h_hst[t + 1] - h_hst[t])
    
    # 周期性约束
    model.addConstr(delta_h_hst[-1] == h_hst[0] - h_hst[-1])


# ===== 蓄水箱约束（热水箱+冷水箱） =====
def add_tank_constraints(model, period, tank_inst, 
                          t_ht, g_ht, delta_g_ht, g_ht_loss,
                          t_ct, q_ct, delta_q_ct,
                          tank_max, mu_tank_loss, 
                          t_ht_min, t_ht_max, t_ct_min, t_ct_max,
                          c_water=4.2/3600):
    """
    添加蓄水箱约束（热水箱+冷水箱）
    """
    model.addConstr(tank_inst <= tank_max)
    
    # 热水箱约束
    for t in range(period):
        model.addConstr(g_ht[t] == -delta_g_ht[t] - g_ht_loss[t])
        model.addConstr(g_ht_loss[t] == mu_tank_loss * c_water * tank_inst * (t_ht[t] - t_ht_min))
    
    # 冷水箱约束
    for t in range(period):
        model.addConstr(q_ct[t] == -delta_q_ct[t])
    
    # 储能变化量约束
    for t in range(period - 1):
        model.addConstr(delta_g_ht[t] == c_water * tank_inst * (t_ht[t + 1] - t_ht[t]))
        model.addConstr(delta_q_ct[t] == -c_water * tank_inst * (t_ct[t + 1] - t_ct[t]))
    
    # 周期性约束
    model.addConstr(delta_g_ht[-1] == c_water * tank_inst * (t_ht[0] - t_ht[-1]))
    model.addConstr(delta_q_ct[-1] == -c_water * tank_inst * (t_ct[0] - t_ct[-1]))


# ===== 蓄电池约束 =====
def add_bs_constraints(model, period, bs_inst, e_bs, p_bs_ch, p_bs_dis, 
                       bs_max, eta_ch, eta_dis):
    """
    添加蓄电池约束
    """
    model.addConstr(bs_inst <= bs_max)
    
    for t in range(period):
        model.addConstr(e_bs[t] <= bs_inst)
        model.addConstr(p_bs_ch[t] <= bs_inst)
        model.addConstr(p_bs_dis[t] <= bs_inst)
    
    # 储电量变化
    for t in range(period - 1):
        model.addConstr(e_bs[t + 1] == e_bs[t] + eta_ch * p_bs_ch[t] - p_bs_dis[t] / eta_dis)
    
    # 周期性约束
    model.addConstr(e_bs[0] == e_bs[-1] + eta_ch * p_bs_ch[-1] - p_bs_dis[-1] / eta_dis)


# ===== 风电约束 =====
def add_wt_constraints(model, period, wt_inst, p_wt, wt_max, k_wt, r_wind):
    """
    添加风电约束
    
    参数:
        wt_inst: 风电装机容量变量
        p_wt: 风电产电量变量列表
        wt_max: 最大装机容量
        k_wt: 转换效率
        r_wind: 风速列表
    """
    model.addConstr(wt_inst <= wt_max)
    for t in range(period):
        model.addConstr(p_wt[t] <= k_wt * wt_inst * r_wind[t])
