"""
模型验证脚本

验证能源系统优化模型的完整性和正确性
"""

def validate_energy_model(code_str):
    """
    验证能源系统优化模型的完整性
    
    参数:
        code_str: str, Gurobi代码字符串
    
    返回:
        is_valid: bool, 是否有效
        errors: list, 错误列表
        warnings: list, 警告列表
    """
    errors = []
    warnings = []
    
    # ===== 检查1：设备约束完整性 =====
    # 能量平衡中出现的设备必须有对应约束
    energy_balance_devices = {
        "电平衡": ["p_pur", "p_pv", "p_fc", "p_sell", "p_el", "p_eb", "p_hp", "p_ghp", "p_ch", "p_bs_ch", "p_bs_dis"],
        "热平衡": ["g_sc", "g_fc", "g_eb", "g_hp", "g_ghp", "g_ht", "g_abc"],
        "冷平衡": ["q_hp", "q_ghp", "q_ch", "q_abc", "q_ct"],
        "氢平衡": ["h_pur", "h_el", "h_fc", "h_sell", "delta_h_hst"]
    }
    
    # 检查每个设备是否有容量约束
    device_prefixes = ["pv", "sc", "fc", "el", "eb", "hp", "ghp", "gb", "ch", "abc", "hst", "tank", "bs", "wt"]
    for prefix in device_prefixes:
        inst_var = f"{prefix}_inst"
        max_param = f"{prefix}_max"
        if inst_var in code_str and max_param not in code_str:
            warnings.append(f"设备 {prefix} 有装机容量变量但可能缺少容量上限约束")
    
    # ===== 检查2：能量平衡完整性 =====
    has_power_balance = "== p_load" in code_str or "p_load[t]" in code_str
    has_heat_balance = "== g_load" in code_str or "g_load[t]" in code_str
    has_cool_balance = "== q_load" in code_str or "q_load[t]" in code_str
    
    if not has_power_balance:
        errors.append("缺少电平衡约束")
    if not has_heat_balance:
        errors.append("缺少热平衡约束")
    if not has_cool_balance:
        errors.append("缺少冷平衡约束")
    
    # 检查氢能设备是否需要氢平衡
    has_hydrogen_equipment = any(x in code_str for x in ["h_fc", "h_el", "fc_inst", "el_inst"])
    has_hydrogen_balance = "== delta_h_hst" in code_str or "delta_h_hst[t]" in code_str
    
    if has_hydrogen_equipment and not has_hydrogen_balance:
        errors.append("有氢能设备（燃料电池或电解槽）但缺少氢平衡约束")
    
    # ===== 检查3：负荷方向 =====
    # g_load、p_load、q_load应该在等式右侧
    if "p_load[t]" in code_str:
        # 检查是否在等式右侧（简单检查）
        lines = code_str.split("\n")
        for line in lines:
            if "p_load[t]" in line and "==" in line:
                # 检查p_load是否在==右侧
                parts = line.split("==")
                if len(parts) == 2 and "p_load[t]" in parts[0]:
                    warnings.append("电负荷 p_load 可能在等式左侧，建议放在右侧")
    
    # ===== 检查4：储能周期性约束 =====
    has_storage = any(x in code_str for x in ["hst_inst", "tank_inst", "bs_inst"])
    has_periodicity = any(x in code_str for x in ["delta_h_hst[-1]", "delta_g_ht[-1]", "delta_q_ct[-1]", "e_bs[0] == e_bs[-1]"])
    
    if has_storage and not has_periodicity:
        warnings.append("有储能设备但可能缺少周期性约束（调度周期结束时与初始状态一致）")
    
    # ===== 检查5：目标函数 =====
    has_objective = "setObjective" in code_str
    has_capex = "capex" in code_str.lower() or "life_" in code_str
    has_opex = "opex" in code_str.lower() or "p_pur" in code_str
    
    if not has_objective:
        errors.append("缺少目标函数（setObjective）")
    if not has_capex:
        warnings.append("目标函数可能缺少年化投资成本（CAPEX）")
    if not has_opex:
        warnings.append("目标函数可能缺少运行成本（OPEX）")
    
    # ===== 检查6：变量定义 =====
    required_vars = ["p_pur", "p_load", "g_load", "q_load"]
    for var in required_vars:
        if var not in code_str:
            warnings.append(f"可能缺少必要变量: {var}")
    
    is_valid = len(errors) == 0
    
    return is_valid, errors, warnings


def check_energy_balance_consistency(devices_in_balance, devices_with_constraints):
    """
    检查能量平衡与设备约束的一致性
    
    参数:
        devices_in_balance: set, 能量平衡中出现的设备变量
        devices_with_constraints: set, 有约束的设备变量
    
    返回:
        missing_constraints: list, 在能量平衡中出现但没有约束的设备
        unused_devices: list, 有约束但不在能量平衡中的设备
    """
    missing_constraints = list(devices_in_balance - devices_with_constraints)
    unused_devices = list(devices_with_constraints - devices_in_balance)
    
    return missing_constraints, unused_devices


def generate_validation_report(code_str):
    """
    生成模型验证报告
    
    参数:
        code_str: str, Gurobi代码字符串
    
    返回:
        report: str, 验证报告
    """
    is_valid, errors, warnings = validate_energy_model(code_str)
    
    report = []
    report.append("=" * 60)
    report.append("能源系统优化模型验证报告")
    report.append("=" * 60)
    
    # 总体状态
    if is_valid:
        report.append("\n✅ 模型验证通过")
    else:
        report.append("\n❌ 模型验证失败")
    
    # 错误
    if errors:
        report.append(f"\n🚨 错误 ({len(errors)}):")
        for i, error in enumerate(errors, 1):
            report.append(f"  {i}. {error}")
    
    # 警告
    if warnings:
        report.append(f"\n⚠️ 警告 ({len(warnings)}):")
        for i, warning in enumerate(warnings, 1):
            report.append(f"  {i}. {warning}")
    
    # 建议
    report.append("\n📋 建议:")
    report.append("  1. 确保所有能量平衡中的设备都有对应的设备约束")
    report.append("  2. 确保负荷（p_load, g_load, q_load）在等式右侧")
    report.append("  3. 确保储能设备有周期性约束")
    report.append("  4. 确保目标函数包含所有设备的年化投资成本")
    
    report.append("\n" + "=" * 60)
    
    return "\n".join(report)


# ===== 使用示例 =====
if __name__ == "__main__":
    # 示例代码
    sample_code = """
import gurobipy as gp
from gurobipy import GRB

model = gp.Model("test")

# 变量定义
p_pur = [model.addVar(name=f"p_pur[{t}]") for t in range(24)]
p_pv = [model.addVar(name=f"p_pv[{t}]") for t in range(24)]
p_fc = [model.addVar(name=f"p_fc[{t}]") for t in range(24)]
p_load = [100] * 24
g_load = [200] * 24
q_load = [150] * 24

# 设备约束
pv_inst = model.addVar(name="pv_inst")
pv_max = 10000
model.addConstr(pv_inst <= pv_max)

# 能量平衡
for t in range(24):
    model.addConstr(p_pur[t] + p_pv[t] + p_fc[t] == p_load[t])

# 目标函数
model.setObjective(gp.quicksum(p_pur), GRB.MINIMIZE)
"""
    
    report = generate_validation_report(sample_code)
    print(report)
