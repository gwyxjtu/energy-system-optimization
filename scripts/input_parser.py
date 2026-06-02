"""
输入解析脚本

处理用户输入，支持结构化输入、纯文本输入和调研表解析
"""

import json
import re
from typing import Dict, List, Optional, Tuple


# ===== 设备名称映射 =====
DEVICE_NAME_MAPPING = {
    # 光伏相关
    "光伏": "光伏板",
    "PV": "光伏板",
    "太阳能光伏": "光伏板",
    "光伏电池": "光伏板",
    "太阳能板": "光伏板",
    
    # 热泵相关
    "热泵": "空气源热泵",
    "空气源热泵": "空气源热泵",
    "ASHP": "空气源热泵",
    "风冷热泵": "空气源热泵",
    "地源热泵": "地源热泵",
    "GSHP": "地源热泵",
    "地热泵": "地源热泵",
    "地埋管热泵": "地源热泵",
    
    # 储能相关
    "储氢": "储氢罐",
    "储氢罐": "储氢罐",
    "氢储罐": "储氢罐",
    "氢气储罐": "储氢罐",
    "蓄电池": "蓄电池",
    "电池": "蓄电池",
    "锂电池": "蓄电池",
    "储能电池": "蓄电池",
    
    # 锅炉相关
    "电锅炉": "电锅炉",
    "电加热锅炉": "电锅炉",
    "燃气锅炉": "燃气锅炉",
    "天然气锅炉": "燃气锅炉",
    "燃气热水炉": "燃气锅炉",
    
    # 制冷相关
    "冷水机": "冷水机组",
    "冷水机组": "冷水机组",
    "电制冷机": "冷水机组",
    "离心式冷水机": "冷水机组",
    "吸收式制冷": "吸收式制冷机",
    "吸收式制冷机": "吸收式制冷机",
    "溴化锂制冷": "吸收式制冷机",
    
    # 其他
    "集热器": "太阳能集热器",
    "太阳能集热器": "太阳能集热器",
    "太阳能热水器": "太阳能集热器",
    "燃料电池": "燃料电池",
    "氢能发电": "燃料电池",
    "电解槽": "电解槽",
    "电解水": "电解槽",
    "风电": "风电",
    "风力发电": "风电",
    "风机": "风电",
    "热水箱": "热水箱",
    "蓄热水箱": "热水箱",
    "水箱": "热水箱",
    "冷水箱": "冷水箱",
    "蓄冷水箱": "冷水箱"
}

# ===== 省份名称映射 =====
PROVINCE_MAPPING = {
    "陕西": "陕西省",
    "山西": "山西省",
    "内蒙": "内蒙古自治区",
    "内蒙古": "内蒙古自治区",
    "黑龙江": "黑龙江省",
    "新疆": "新疆维吾尔自治区",
    "西藏": "西藏自治区",
    "宁夏": "宁夏回族自治区",
    "广西": "广西壮族自治区",
    "香港": "香港特别行政区",
    "澳门": "澳门特别行政区"
}

# 31省份列表
PROVINCES = [
    "北京市", "天津市", "河北省", "山西省", "内蒙古自治区",
    "辽宁省", "吉林省", "黑龙江省",
    "上海市", "江苏省", "浙江省", "安徽省", "福建省", "江西省", "山东省",
    "河南省", "湖北省", "湖南省",
    "广东省", "广西壮族自治区", "海南省",
    "重庆市", "四川省", "贵州省", "云南省", "西藏自治区",
    "陕西省", "甘肃省", "青海省", "宁夏回族自治区", "新疆维吾尔自治区",
    "香港特别行政区", "澳门特别行政区"
]


def normalize_device_name(name: str) -> str:
    """
    标准化设备名称
    
    参数:
        name: 原始设备名称
    
    返回:
        str: 标准化后的设备名称
    """
    # 移除空格
    name = name.strip()
    
    # 直接映射
    if name in DEVICE_NAME_MAPPING:
        return DEVICE_NAME_MAPPING[name]
    
    # 模糊匹配
    for key, value in DEVICE_NAME_MAPPING.items():
        if key in name or name in key:
            return value
    
    return name


def normalize_province_name(name: str) -> str:
    """
    标准化省份名称
    
    参数:
        name: 原始省份名称
    
    返回:
        str: 标准化后的省份名称
    """
    # 移除空格
    name = name.strip()
    
    # 直接映射
    if name in PROVINCE_MAPPING:
        return PROVINCE_MAPPING[name]
    
    # 模糊匹配
    for key, value in PROVINCE_MAPPING.items():
        if key in name:
            return value
    
    # 检查是否已经是标准名称
    if name in PROVINCES:
        return name
    
    return name


def extract_number(text: str) -> Optional[float]:
    """
    从文本中提取数值
    
    示例:
    - "12000平方米" -> 12000
    - "4000kW" -> 4000
    - "约300" -> 300
    - "300.5" -> 300.5
    
    参数:
        text: 包含数值的文本
    
    返回:
        float: 提取的数值，无法提取返回None
    """
    if not text:
        return None
    
    # 转为字符串
    text = str(text).strip()
    
    # 如果已经是数字
    try:
        return float(text)
    except:
        pass
    
    # 移除空格
    text = text.replace(" ", "")
    
    # 匹配数值模式
    patterns = [
        r'(\d+\.?\d*)',  # 普通数值
        r'约(\d+\.?\d*)',  # "约xxx"
        r'(\d+\.?\d*)\s*(?:万|W|kW|MW|m²|kg|吨|元)',  # 带单位
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            try:
                return float(match.group(1))
            except:
                continue
    
    return None


def parse_structured_input(data: dict) -> dict:
    """
    解析结构化输入
    
    参数:
        data: 表单数据
    
    返回:
        dict: 标准化后的结构化数据
    """
    result = {}
    
    # 直接复制的字段
    direct_fields = [
        "地理位置", "建筑类型", "建筑面积",
        "电负荷峰值", "热负荷峰值", "冷负荷峰值",
        "可再生能源设备需求", "供热设备需求", "供冷设备需求", "储能设备需求",
        "允许买电", "允许卖电", "允许买氢", "允许卖氢",
        "text_description"
    ]
    
    for field in direct_fields:
        if field in data:
            result[field] = data[field]
    
    # 处理补充参数
    if "supplementary_params" in data:
        result["supplementary_params"] = data["supplementary_params"]
    
    # 处理价格参数
    price_fields = ["分时电价", "氢气购买价格", "氢气销售价格", "天然气价格"]
    for field in price_fields:
        if field in data:
            result[field] = data[field]
    
    return result


def parse_text_input(text: str) -> dict:
    """
    从自然语言文本中提取结构化信息
    
    这是一个简化的解析器，使用正则表达式提取关键信息。
    完整版本应该使用LLM进行解析。
    
    参数:
        text: 用户输入文本
    
    返回:
        dict: 提取的结构化信息
    """
    result = {
        "text_description": text,
        "地理位置": [],
        "建筑类型": [],
        "可再生能源设备需求": [],
        "供热设备需求": [],
        "供冷设备需求": [],
        "储能设备需求": []
    }
    
    # 提取省份
    for province in PROVINCES:
        if province in text:
            result["地理位置"].append(province)
    
    # 简称匹配
    for short, full in PROVINCE_MAPPING.items():
        if short in text and full not in result["地理位置"]:
            result["地理位置"].append(full)
    
    # 提取建筑类型
    building_types = ["公寓", "酒店", "宾馆", "餐厅", "饭店", "办公楼", "写字楼", "商场"]
    for btype in building_types:
        if btype in text:
            if btype in ["宾馆"]:
                btype = "酒店"
            if btype in ["饭店"]:
                btype = "餐厅"
            if btype in ["写字楼", "商场"]:
                btype = "办公楼"
            if btype not in result["建筑类型"]:
                result["建筑类型"].append(btype)
    
    # 提取数值
    # 建筑面积
    area_match = re.search(r'(?:建筑面积|面积)\s*(?:约|为|：|:)?\s*(\d+)\s*(?:平方米|m²|平米)', text)
    if area_match:
        result["建筑面积"] = float(area_match.group(1))
    
    # 电负荷
    elec_match = re.search(r'(?:电负荷|电力负荷|用电)\s*(?:峰值|最大|约|为|：|:)?\s*(\d+\.?\d*)\s*(?:kW|千瓦|KW)', text)
    if elec_match:
        result["电负荷峰值"] = float(elec_match.group(1))
    
    # 热负荷
    heat_match = re.search(r'(?:热负荷|供暖|供热)\s*(?:峰值|最大|约|为|：|:)?\s*(\d+\.?\d*)\s*(?:kW|千瓦|KW)', text)
    if heat_match:
        result["热负荷峰值"] = float(heat_match.group(1))
    
    # 冷负荷
    cool_match = re.search(r'(?:冷负荷|供冷|制冷)\s*(?:峰值|最大|约|为|：|:)?\s*(\d+\.?\d*)\s*(?:kW|千瓦|KW)', text)
    if cool_match:
        result["冷负荷峰值"] = float(cool_match.group(1))
    
    # 提取设备
    # 光伏
    if any(kw in text for kw in ["光伏", "PV", "太阳能发电", "太阳能板"]):
        result["可再生能源设备需求"].append("光伏板")
    
    # 风电
    if any(kw in text for kw in ["风电", "风机", "风力发电"]):
        result["可再生能源设备需求"].append("风电")
    
    # 燃料电池
    if any(kw in text for kw in ["燃料电池", "氢能发电"]):
        result["可再生能源设备需求"].append("燃料电池")
    
    # 电解槽
    if any(kw in text for kw in ["电解槽", "电解水", "制氢"]):
        result["可再生能源设备需求"].append("电解槽")
    
    # 热泵
    if "地源热泵" in text or "GSHP" in text:
        result["供热设备需求"].append("地源热泵")
        result["供冷设备需求"].append("地源热泵")
    elif any(kw in text for kw in ["热泵", "ASHP", "空气源热泵"]):
        result["供热设备需求"].append("空气源热泵")
        result["供冷设备需求"].append("空气源热泵")
    
    # 电锅炉
    if "电锅炉" in text:
        result["供热设备需求"].append("电锅炉")
    
    # 燃气锅炉
    if any(kw in text for kw in ["燃气锅炉", "天然气锅炉"]):
        result["供热设备需求"].append("燃气锅炉")
    
    # 集热器
    if any(kw in text for kw in ["集热器", "太阳能热水器"]):
        result["供热设备需求"].append("太阳能集热器")
    
    # 冷水机组
    if any(kw in text for kw in ["冷水机", "电制冷"]):
        result["供冷设备需求"].append("冷水机组")
    
    # 吸收式制冷
    if any(kw in text for kw in ["吸收式制冷", "溴化锂"]):
        result["供冷设备需求"].append("吸收式制冷机")
    
    # 储氢罐
    if any(kw in text for kw in ["储氢", "氢储罐"]):
        result["储能设备需求"].append("储氢罐")
    
    # 蓄电池
    if any(kw in text for kw in ["蓄电池", "电池储能", "锂电池"]):
        result["储能设备需求"].append("蓄电池")
    
    # 热水箱/冷水箱
    if any(kw in text for kw in ["热水箱", "蓄热水箱"]):
        result["储能设备需求"].append("热水箱")
    if any(kw in text for kw in ["冷水箱", "蓄冷水箱"]):
        result["储能设备需求"].append("冷水箱")
    
    # 去重
    for key in ["地理位置", "建筑类型", "可再生能源设备需求", "供热设备需求", "供冷设备需求", "储能设备需求"]:
        result[key] = list(set(result[key]))
    
    return result


def postprocess_input(data: dict) -> dict:
    """
    输入后处理
    
    参数:
        data: 原始输入数据
    
    返回:
        dict: 处理后的数据
    """
    # 1. 标准化设备名称
    device_fields = ["可再生能源设备需求", "供热设备需求", "供冷设备需求", "储能设备需求"]
    for field in device_fields:
        if field in data and isinstance(data[field], list):
            data[field] = [normalize_device_name(d) for d in data[field]]
            # 去重
            data[field] = list(set(data[field]))
    
    # 2. 标准化省份名称
    if "地理位置" in data:
        if isinstance(data["地理位置"], list):
            data["地理位置"] = [normalize_province_name(p) for p in data["地理位置"]]
            data["地理位置"] = list(set(data["地理位置"]))
        elif isinstance(data["地理位置"], str):
            data["地理位置"] = [normalize_province_name(data["地理位置"])]
    
    # 3. 确保数值字段为数字
    numeric_fields = ["建筑面积", "电负荷峰值", "热负荷峰值", "冷负荷峰值"]
    for field in numeric_fields:
        if field in data:
            if isinstance(data[field], str):
                num = extract_number(data[field])
                if num is not None:
                    data[field] = num
    
    # 4. 确保列表字段存在
    for field in device_fields:
        if field not in data:
            data[field] = []
    
    return data


def validate_input(data: dict) -> Tuple[bool, List[str]]:
    """
    验证输入数据
    
    参数:
        data: 输入数据
    
    返回:
        (is_valid, errors): 是否有效，错误列表
    """
    errors = []
    
    # 必填字段检查
    required_fields = ["地理位置", "建筑类型", "建筑面积", "电负荷峰值", "热负荷峰值", "冷负荷峰值"]
    for field in required_fields:
        if not data.get(field):
            errors.append(f"缺少必填字段: {field}")
    
    # 数值范围检查
    if data.get("建筑面积") and isinstance(data["建筑面积"], (int, float)):
        if data["建筑面积"] < 100:
            errors.append("建筑面积不能小于100m²")
        if data["建筑面积"] > 1000000:
            errors.append("建筑面积不能大于100万m²")
    
    for field in ["电负荷峰值", "热负荷峰值", "冷负荷峰值"]:
        if data.get(field) and isinstance(data[field], (int, float)):
            if data[field] < 0:
                errors.append(f"{field}不能为负数")
            if data[field] > 1000000:
                errors.append(f"{field}不能大于100万kW")
    
    # 设备组合检查
    devices = (
        data.get("可再生能源设备需求", []) +
        data.get("供热设备需求", []) +
        data.get("供冷设备需求", [])
    )
    if not devices:
        errors.append("请至少选择一种设备")
    
    # 省份检查
    locations = data.get("地理位置", [])
    if locations:
        for loc in locations:
            if loc not in PROVINCES:
                errors.append(f"不支持的省份: {loc}")
    
    return len(errors) == 0, errors


def parse_user_input(user_input, input_mode: str = "auto") -> dict:
    """
    用户输入解析主函数
    
    参数:
        user_input: 用户输入（表单数据或文本）
        input_mode: 输入模式 ("structured", "text", "auto")
    
    返回:
        dict: 结构化需求描述
    """
    # 自动检测输入模式
    if input_mode == "auto":
        if isinstance(user_input, dict):
            input_mode = "structured"
        elif isinstance(user_input, str):
            input_mode = "text"
        else:
            raise ValueError(f"不支持的输入类型: {type(user_input)}")
    
    # 根据模式解析
    if input_mode == "structured":
        result = parse_structured_input(user_input)
    elif input_mode == "text":
        result = parse_text_input(user_input)
    else:
        raise ValueError(f"不支持的输入模式: {input_mode}")
    
    # 后处理
    result = postprocess_input(result)
    
    return result


# ===== 使用示例 =====

if __name__ == "__main__":
    # 示例1: 结构化输入
    print("=" * 50)
    print("示例1: 结构化输入")
    print("=" * 50)
    
    form_data = {
        "地理位置": ["陕西"],
        "建筑类型": ["酒店"],
        "建筑面积": "12000平方米",
        "电负荷峰值": "300kW",
        "热负荷峰值": "4000kW",
        "冷负荷峰值": "2000kW",
        "可再生能源设备需求": ["光伏", "储氢"],
        "供热设备需求": ["地源热泵"],
        "供冷设备需求": ["地源热泵"]
    }
    
    result = parse_user_input(form_data, input_mode="structured")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    
    # 示例2: 纯文本输入
    print("\n" + "=" * 50)
    print("示例2: 纯文本输入")
    print("=" * 50)
    
    text_input = """
    陕西某酒店，建筑面积12000平方米，需要光伏+地源热泵+储氢罐系统。
    热负荷峰值4000kW，冷负荷峰值2000kW，电负荷峰值300kW。
    """
    
    result = parse_user_input(text_input, input_mode="text")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    
    # 示例3: 验证
    print("\n" + "=" * 50)
    print("示例3: 输入验证")
    print("=" * 50)
    
    is_valid, errors = validate_input(result)
    print(f"验证结果: {'有效' if is_valid else '无效'}")
    if errors:
        print("错误:")
        for error in errors:
            print(f"  - {error}")
