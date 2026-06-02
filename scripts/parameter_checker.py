"""
参数完备性检查脚本

检查能源系统优化问题的参数是否完整
"""

def check_parameter_completeness(user_input, device_knowledge):
    """
    检查用户输入的参数是否完整
    
    参数:
        user_input: dict, 用户输入
        device_knowledge: dict, 设备知识库
    
    返回:
        status: "OK" 或 "CLARIFY"
        missing_params: list, 缺失参数列表
        message: str, 提示信息
    """
    missing_params = []
    
    # 获取设备需求
    renewable_devices = user_input.get("可再生能源设备需求", [])
    heating_devices = user_input.get("供热设备需求", [])
    cooling_devices = user_input.get("供冷设备需求", [])
    all_devices = renewable_devices + heating_devices + cooling_devices
    
    # 设备名称到知识库key的映射
    device_mapping = {
        "光伏板": "pv",
        "燃料电池": "fc",
        "太阳能集热器": "sc",
        "电解槽": "el",
        "电锅炉": "eb",
        "空气源热泵": "hp",
        "热泵": "hp",
        "地源热泵": "ghp",
        "燃气锅炉": "gb",
        "冷水机组": "ch",
        "吸收式制冷机": "abc",
        "储氢罐": "hst",
        "热水箱": "tank",
        "冷水箱": "tank",
        "蓄电池": "bs",
        "风电": "wt"
    }
    
    # 检查每个设备的必要参数
    required_params = {
        "pv": ["pv_max", "cost_pv", "life_pv", "k_pv"],
        "fc": ["fc_max", "cost_fc", "life_fc", "k_fc_p", "k_fc_g", "eta_ex"],
        "sc": ["sc_max", "cost_sc", "life_sc", "k_sc"],
        "el": ["el_max", "cost_el", "life_el", "k_el"],
        "eb": ["eb_max", "cost_eb", "life_eb", "k_eb"],
        "hp": ["hp_max", "cost_hp", "life_hp", "k_hp_g", "k_hp_q"],
        "ghp": ["ghp_max", "cost_ghp", "life_ghp", "k_ghp_g", "k_ghp_q"],
        "gb": ["gb_max", "cost_gb", "life_gb", "k_gb"],
        "ch": ["ch_max", "cost_ch", "life_ch", "cop_ch"],
        "abc": ["abc_max", "cost_abc", "life_abc", "k_abc"],
        "hst": ["hst_max", "cost_hst", "life_hst"],
        "tank": ["tank_max", "cost_tank", "life_tank", "mu_tank_loss"],
        "bs": ["bs_max", "cost_bs", "life_bs", "eta_ch", "eta_dis"],
        "wt": ["wt_max", "cost_wt", "life_wt", "k_wt"]
    }
    
    # 参数标签映射
    param_labels = {
        "pv_max": "最大装机容量",
        "cost_pv": "装机价格",
        "life_pv": "使用寿命",
        "k_pv": "转换效率",
        "fc_max": "最大装机容量",
        "cost_fc": "装机价格",
        "life_fc": "使用寿命",
        "k_fc_p": "电转换效率",
        "k_fc_g": "热转换效率",
        "eta_ex": "热交换效率",
        "sc_max": "最大装机容量",
        "cost_sc": "装机价格",
        "life_sc": "使用寿命",
        "k_sc": "转换效率",
        "el_max": "最大装机容量",
        "cost_el": "装机价格",
        "life_el": "使用寿命",
        "k_el": "转换效率",
        "eb_max": "最大装机容量",
        "cost_eb": "装机价格",
        "life_eb": "使用寿命",
        "k_eb": "转换效率",
        "hp_max": "最大装机容量",
        "cost_hp": "装机价格",
        "life_hp": "使用寿命",
        "k_hp_g": "热转换效率",
        "k_hp_q": "冷转换效率",
        "ghp_max": "最大装机容量",
        "cost_ghp": "装机价格",
        "life_ghp": "使用寿命",
        "k_ghp_g": "热转换效率",
        "k_ghp_q": "冷转换效率",
        "gb_max": "最大装机容量",
        "cost_gb": "装机价格",
        "life_gb": "使用寿命",
        "k_gb": "转换效率",
        "ch_max": "最大装机容量",
        "cost_ch": "装机价格",
        "life_ch": "使用寿命",
        "cop_ch": "能效比",
        "abc_max": "最大装机容量",
        "cost_abc": "装机价格",
        "life_abc": "使用寿命",
        "k_abc": "制冷效率",
        "hst_max": "最大装机容量",
        "cost_hst": "装机价格",
        "life_hst": "使用寿命",
        "tank_max": "最大装机容量",
        "cost_tank": "装机价格",
        "life_tank": "使用寿命",
        "mu_tank_loss": "热损失系数",
        "bs_max": "最大装机容量",
        "cost_bs": "装机价格",
        "life_bs": "使用寿命",
        "eta_ch": "充电效率",
        "eta_dis": "放电效率",
        "wt_max": "最大装机容量",
        "cost_wt": "装机价格",
        "life_wt": "使用寿命",
        "k_wt": "转换效率"
    }
    
    # 检查每个设备
    for device_name in all_devices:
        device_key = device_mapping.get(device_name)
        if not device_key:
            continue
        
        # 获取用户提供的参数
        user_text = user_input.get("text_description", "")
        
        # 检查必要参数
        for param in required_params.get(device_key, []):
            # 检查是否在用户输入中提及
            param_label = param_labels.get(param, param)
            if param not in str(user_input) and param_label not in user_text:
                # 检查知识库是否有默认值
                if device_key in device_knowledge:
                    # 知识库有默认值，不需要追问
                    pass
                else:
                    missing_params.append({
                        "device": device_name,
                        "key": param,
                        "label": param_label,
                        "description": f"需要确定{device_name}的{param_label}"
                    })
    
    # 返回结果
    if missing_params:
        return "CLARIFY", missing_params, "检测到缺少一些关键参数，请补充以下信息。"
    else:
        return "OK", [], "信息完备，可以开始建模。"


def get_device_default_params(device_key):
    """
    获取设备默认参数
    
    参数:
        device_key: str, 设备key
    
    返回:
        dict, 默认参数
    """
    defaults = {
        "pv": {
            "pv_max": 10000,
            "pv_min": 0,
            "cost_pv": 700,
            "life_pv": 20,
            "k_pv": 0.21
        },
        "fc": {
            "fc_max": 10000,
            "fc_min": 0,
            "cost_fc": 8000,
            "life_fc": 10,
            "k_fc_p": 15,
            "k_fc_g": 22,
            "eta_ex": 0.95
        },
        "sc": {
            "sc_max": 10000,
            "sc_min": 0,
            "cost_sc": 800,
            "life_sc": 20,
            "k_sc": 0.72
        },
        "el": {
            "el_max": 10000,
            "el_min": 0,
            "cost_el": 2240,
            "life_el": 7,
            "k_el": 0.0182
        },
        "eb": {
            "eb_max": 10000,
            "eb_min": 0,
            "cost_eb": 500,
            "life_eb": 10,
            "k_eb": 0.9
        },
        "hp": {
            "hp_max": 10000,
            "hp_min": 0,
            "cost_hp": 3000,
            "life_hp": 15,
            "k_hp_g": 2.0,
            "k_hp_q": 3.0
        },
        "ghp": {
            "ghp_max": 10000,
            "ghp_min": 0,
            "cost_ghp": 6000,
            "life_ghp": 15,
            "k_ghp_g": 3.54,
            "k_ghp_q": 4.5
        },
        "gb": {
            "gb_max": 10000,
            "gb_min": 0,
            "cost_gb": 500,
            "life_gb": 10,
            "k_gb": 0.9,
            "LHV_ng": 10
        },
        "ch": {
            "ch_max": 10000,
            "ch_min": 0,
            "cost_ch": 3000,
            "life_ch": 10,
            "cop_ch": 4.5
        },
        "abc": {
            "abc_max": 10000,
            "abc_min": 0,
            "cost_abc": 3000,
            "life_abc": 10,
            "k_abc": 1.0
        },
        "hst": {
            "hst_max": 10000,
            "hst_min": 0,
            "cost_hst": 3000,
            "life_hst": 15
        },
        "tank": {
            "tank_max": 10000,
            "tank_min": 0,
            "cost_tank": 5,
            "life_tank": 20,
            "t_ht_max": 80,
            "t_ht_min": 20,
            "t_ct_max": 13,
            "t_ct_min": 4,
            "mu_tank_loss": 0.1
        },
        "bs": {
            "bs_max": 10000,
            "bs_min": 0,
            "cost_bs": 1500,
            "life_bs": 10,
            "eta_ch": 0.95,
            "eta_dis": 0.95
        },
        "wt": {
            "wt_max": 10000,
            "wt_min": 0,
            "cost_wt": 5000,
            "life_wt": 20,
            "k_wt": 0.3
        }
    }
    return defaults.get(device_key, {})


# ===== 使用示例 =====
if __name__ == "__main__":
    # 示例用户输入
    user_input = {
        "地理位置": "陕西省",
        "建筑类型": "酒店",
        "可再生能源设备需求": ["光伏板", "储氢罐"],
        "供热设备需求": ["地源热泵", "热水箱"],
        "供冷设备需求": ["地源热泵", "冷水箱"],
        "冷负荷峰值": 2000,
        "热负荷峰值": 4000,
        "电负荷峰值": 300,
        "建筑面积": 12000,
        "text_description": "新增燃气锅炉（热效率0.92，最小装机500kW）"
    }
    
    # 设备知识库（简化版）
    device_knowledge = {
        "pv": {"pv_max": 10000, "cost_pv": 700, "life_pv": 20, "k_pv": 0.21},
        "ghp": {"ghp_max": 10000, "cost_ghp": 6000, "life_ghp": 15, "k_ghp_g": 3.54, "k_ghp_q": 4.5},
        "hst": {"hst_max": 10000, "cost_hst": 3000, "life_hst": 15},
        "tank": {"tank_max": 10000, "cost_tank": 5, "life_tank": 20}
    }
    
    # 检查参数完备性
    status, missing, message = check_parameter_completeness(user_input, device_knowledge)
    
    print(f"状态: {status}")
    print(f"消息: {message}")
    if missing:
        print("\n缺失参数:")
        for p in missing:
            print(f"  - {p['device']}: {p['label']} ({p['key']})")
