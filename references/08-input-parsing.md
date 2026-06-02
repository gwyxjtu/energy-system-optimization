# 输入解析规范

本文档定义了能源系统优化项目的输入解析规范，包括结构化输入、纯文本输入和调研表处理。

## 一、输入模式

### 1.1 结构化模式

通过表单选择/输入，适合参数明确的标准化需求。

**输入字段**：

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| 地理位置 | select | ✅ | 31省份选择 |
| 建筑类型 | select | ✅ | 公寓/酒店/餐厅/办公楼 |
| 建筑面积 | number | ✅ | 单位：m² |
| 电负荷峰值 | number | ✅ | 单位：kW |
| 热负荷峰值 | number | ✅ | 单位：kW |
| 冷负荷峰值 | number | ✅ | 单位：kW |
| 可再生能源设备 | multiselect | ⬜ | 光伏板/风电/燃料电池/电解槽 |
| 供热设备 | multiselect | ⬜ | 集热器/电锅炉/热泵/地源热泵/燃气锅炉 |
| 供冷设备 | multiselect | ⬜ | 热泵/地源热泵/冷水机组/吸收式制冷机 |
| 储能设备 | multiselect | ⬜ | 储氢罐/蓄水箱/蓄电池 |
| 允许买电 | checkbox | ⬜ | 默认：是 |
| 允许卖电 | checkbox | ⬜ | 默认：是 |
| 允许买氢 | checkbox | ⬜ | 默认：是 |
| 允许卖氢 | checkbox | ⬜ | 默认：是 |
| 分时电价 | array | ⬜ | 24小时电价，可选 |
| 氢气价格 | number | ⬜ | 单位：元/kg |
| 天然气价格 | number | ⬜ | 单位：元/kg |
| 补充说明 | textarea | ⬜ | 特殊需求描述 |

### 1.2 纯文本模式

自然语言描述，适合灵活需求或调研表解析。

**输入示例**：

```
陕西某酒店，建筑面积12000平方米，需要光伏+地源热泵+储氢罐系统。
热负荷峰值4000kW，冷负荷峰值2000kW，电负荷峰值300kW。
光伏板转换效率0.21，装机价格700元/m²。
地源热泵热COP调整为3.8。
允许买卖电和氢气。
```

**支持的输入格式**：
- 自由文本描述
- 调研表格式（表格、列表）
- 混合格式

## 二、结构化输入解析

### 2.1 表单数据结构

```python
STRUCTURED_INPUT_SCHEMA = {
    "基本信息": {
        "地理位置": {
            "type": "select",
            "options": PROVINCES,  # 31省份列表
            "required": True,
            "multiple": True  # 支持多选
        },
        "建筑类型": {
            "type": "select",
            "options": ["公寓", "酒店", "餐厅", "办公楼"],
            "required": True,
            "multiple": True
        },
        "建筑面积": {
            "type": "number",
            "unit": "m²",
            "min": 100,
            "max": 1000000,
            "required": True
        }
    },
    "负荷参数": {
        "电负荷峰值": {
            "type": "number",
            "unit": "kW",
            "min": 0,
            "required": True
        },
        "热负荷峰值": {
            "type": "number",
            "unit": "kW",
            "min": 0,
            "required": True
        },
        "冷负荷峰值": {
            "type": "number",
            "unit": "kW",
            "min": 0,
            "required": True
        }
    },
    "设备需求": {
        "可再生能源设备需求": {
            "type": "multiselect",
            "options": [
                {"value": "光伏板", "label": "光伏板 (PV)"},
                {"value": "风电", "label": "风电 (WT)"},
                {"value": "燃料电池", "label": "燃料电池 (FC)"},
                {"value": "电解槽", "label": "电解槽 (EL)"}
            ]
        },
        "供热设备需求": {
            "type": "multiselect",
            "options": [
                {"value": "太阳能集热器", "label": "太阳能集热器 (SC)"},
                {"value": "电锅炉", "label": "电锅炉 (EB)"},
                {"value": "空气源热泵", "label": "空气源热泵 (HP)"},
                {"value": "地源热泵", "label": "地源热泵 (GHP)"},
                {"value": "燃气锅炉", "label": "燃气锅炉 (GB)"},
                {"value": "热水箱", "label": "热水箱 (Tank)"}
            ]
        },
        "供冷设备需求": {
            "type": "multiselect",
            "options": [
                {"value": "空气源热泵", "label": "空气源热泵 (HP)"},
                {"value": "地源热泵", "label": "地源热泵 (GHP)"},
                {"value": "冷水机组", "label": "冷水机组 (CH)"},
                {"value": "吸收式制冷机", "label": "吸收式制冷机 (ABC)"},
                {"value": "冷水箱", "label": "冷水箱 (Tank)"}
            ]
        },
        "储能设备需求": {
            "type": "multiselect",
            "options": [
                {"value": "储氢罐", "label": "储氢罐 (HST)"},
                {"value": "蓄电池", "label": "蓄电池 (BS)"}
            ]
        }
    },
    "市场规则": {
        "允许买电": {"type": "checkbox", "default": True},
        "允许卖电": {"type": "checkbox", "default": True},
        "允许买氢": {"type": "checkbox", "default": True},
        "允许卖氢": {"type": "checkbox", "default": True}
    },
    "补充参数": {
        "分时电价": {
            "type": "array",
            "length": 24,
            "unit": "元/kWh",
            "optional": True
        },
        "氢气购买价格": {
            "type": "number",
            "unit": "元/kg",
            "default": 20.0,
            "optional": True
        },
        "氢气销售价格": {
            "type": "number",
            "unit": "元/kg",
            "default": 15.0,
            "optional": True
        },
        "天然气价格": {
            "type": "number",
            "unit": "元/kg",
            "default": 5.0,
            "optional": True
        }
    },
    "补充说明": {
        "text_description": {
            "type": "textarea",
            "placeholder": "请输入特殊需求或补充说明...",
            "optional": True
        }
    }
}
```

### 2.2 表单数据验证

```python
def validate_structured_input(data: dict) -> tuple:
    """
    验证结构化输入
    
    返回:
        (is_valid, errors)
    """
    errors = []
    
    # 必填字段检查
    required_fields = ["地理位置", "建筑类型", "建筑面积", "电负荷峰值", "热负荷峰值", "冷负荷峰值"]
    for field in required_fields:
        if not data.get(field):
            errors.append(f"缺少必填字段: {field}")
    
    # 数值范围检查
    if data.get("建筑面积") and data["建筑面积"] < 100:
        errors.append("建筑面积不能小于100m²")
    
    if data.get("电负荷峰值") and data["电负荷峰值"] < 0:
        errors.append("电负荷峰值不能为负数")
    
    # 设备组合检查
    devices = (
        data.get("可再生能源设备需求", []) +
        data.get("供热设备需求", []) +
        data.get("供冷设备需求", [])
    )
    if not devices:
        errors.append("请至少选择一种设备")
    
    return len(errors) == 0, errors
```

## 三、纯文本输入解析

### 3.1 LLM解析Prompt

```python
TEXT_PARSING_PROMPT = """
你是一个能源系统需求分析专家。请从以下文本中提取关键信息。

**用户输入**：
{text}

**需要提取的字段**：
1. 地理位置（省份）
2. 建筑类型
3. 建筑面积 (m²)
4. 电负荷峰值 (kW)
5. 热负荷峰值 (kW)
6. 冷负荷峰值 (kW)
7. 设备需求（列表）
8. 特殊要求

**输出格式**：
```json
{{
  "地理位置": ["省份"],
  "建筑类型": ["类型"],
  "建筑面积": 数值,
  "电负荷峰值": 数值,
  "热负荷峰值": 数值,
  "冷负荷峰值": 数值,
  "可再生能源设备需求": ["设备1", "设备2"],
  "供热设备需求": ["设备1", "设备2"],
  "供冷设备需求": ["设备1", "设备2"],
  "储能设备需求": ["设备1"],
  "text_description": "原始文本",
  "特殊要求": "补充说明"
}}
```

**注意**：
- 如果某个字段在文本中没有提及，设为null或空列表
- 数值字段只提取数字，不带单位
- 设备名称使用中文标准名称
"""
```

### 3.2 文本解析函数

```python
def parse_text_input(text: str, llm_client) -> dict:
    """
    从自然语言文本中提取结构化信息
    
    参数:
        text: 用户输入文本
        llm_client: LLM客户端
    
    返回:
        dict: 结构化信息
    """
    # 构建prompt
    prompt = TEXT_PARSING_PROMPT.format(text=text)
    
    # 调用LLM
    response = llm_client.call(
        system_prompt="你是一个能源系统需求分析专家。",
        user_prompt=prompt,
        temperature=0.0
    )
    
    # 解析JSON
    try:
        result = json.loads(response)
        # 合并原始文本
        result["text_description"] = text
        return result
    except json.JSONDecodeError:
        # 降级处理：返回基本信息
        return {
            "text_description": text,
            "parse_error": "无法解析为结构化数据"
        }
```

## 四、调研表处理

### 4.1 支持的文件格式

| 格式 | 扩展名 | 解析方式 |
|------|--------|---------|
| Excel | .xlsx, .xls | pandas读取 |
| Word | .docx | python-docx提取 |
| PDF | .pdf | pymupdf/markers提取 |
| 纯文本 | .txt, .md | 直接读取 |
| CSV | .csv | pandas读取 |

### 4.2 Excel调研表解析

```python
def parse_excel_survey(file_path: str) -> dict:
    """
    解析Excel格式调研表
    
    预期格式：
    - 第一列：字段名称
    - 第二列：字段值
    """
    df = pd.read_excel(file_path)
    
    result = {}
    
    # 字段映射
    field_mapping = {
        "项目名称": "项目名称",
        "地理位置": "地理位置",
        "省份": "地理位置",
        "建筑类型": "建筑类型",
        "建筑面积": "建筑面积",
        "电负荷峰值": "电负荷峰值",
        "热负荷峰值": "热负荷峰值",
        "冷负荷峰值": "冷负荷峰值",
        "设备需求": "设备需求",
        "光伏": "可再生能源设备需求",
        "热泵": "供热设备需求",
        "冷机": "供冷设备需求"
    }
    
    for _, row in df.iterrows():
        key = str(row.iloc[0]).strip()
        value = row.iloc[1]
        
        if key in field_mapping:
            mapped_key = field_mapping[key]
            
            # 数值类型转换
            if mapped_key in ["建筑面积", "电负荷峰值", "热负荷峰值", "冷负荷峰值"]:
                try:
                    result[mapped_key] = float(value)
                except:
                    pass
            else:
                result[mapped_key] = str(value).strip()
    
    return result
```

### 4.3 Word调研表解析

```python
def parse_word_survey(file_path: str) -> dict:
    """
    解析Word格式调研表
    """
    from docx import Document
    
    doc = Document(file_path)
    
    # 提取所有文本
    text = "\n".join([para.text for para in doc.paragraphs])
    
    # 提取表格
    tables_data = []
    for table in doc.tables:
        table_data = []
        for row in table.rows:
            row_data = [cell.text.strip() for cell in row.cells]
            table_data.append(row_data)
        tables_data.append(table_data)
    
    # 合并文本
    full_text = text + "\n\n" + "\n".join(
        ["\n".join([" | ".join(row) for row in table]) for table in tables_data]
    )
    
    # 使用LLM解析
    return parse_text_input(full_text, llm_client)
```

### 4.4 PDF调研表解析

```python
def parse_pdf_survey(file_path: str) -> dict:
    """
    解析PDF格式调研表
    """
    import pymupdf
    
    doc = pymupdf.open(file_path)
    
    # 提取所有文本
    text = ""
    for page in doc:
        text += page.get_text()
    
    # 使用LLM解析
    return parse_text_input(text, llm_client)
```

## 五、输入预处理

### 5.1 设备名称标准化

```python
DEVICE_NAME_MAPPING = {
    # 光伏相关
    "光伏": "光伏板",
    "PV": "光伏板",
    "太阳能光伏": "光伏板",
    "光伏电池": "光伏板",
    
    # 热泵相关
    "热泵": "空气源热泵",
    "空气源热泵": "空气源热泵",
    "ASHP": "空气源热泵",
    "地源热泵": "地源热泵",
    "GSHP": "地源热泵",
    "地热泵": "地源热泵",
    
    # 储能相关
    "储氢": "储氢罐",
    "储氢罐": "储氢罐",
    "氢储罐": "储氢罐",
    "蓄电池": "蓄电池",
    "电池": "蓄电池",
    "锂电池": "蓄电池",
    
    # 其他
    "电锅炉": "电锅炉",
    "燃气锅炉": "燃气锅炉",
    "天然气锅炉": "燃气锅炉",
    "冷水机": "冷水机组",
    "冷水机组": "冷水机组",
    "吸收式制冷": "吸收式制冷机"
}

def normalize_device_name(name: str) -> str:
    """标准化设备名称"""
    return DEVICE_NAME_MAPPING.get(name, name)
```

### 5.2 省份名称标准化

```python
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
    # ... 其他省份
}

def normalize_province_name(name: str) -> str:
    """标准化省份名称"""
    return PROVINCE_MAPPING.get(name, name)
```

### 5.3 数值提取

```python
import re

def extract_number(text: str) -> float:
    """
    从文本中提取数值
    
    示例：
    - "12000平方米" -> 12000
    - "4000kW" -> 4000
    - "约300" -> 300
    """
    # 移除空格
    text = text.replace(" ", "")
    
    # 匹配数值模式
    patterns = [
        r'(\d+\.?\d*)',  # 普通数值
        r'约(\d+\.?\d*)',  # "约xxx"
        r'(\d+\.?\d*)\s*(?:万|W|kW|MW|m²|kg)',  # 带单位
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return float(match.group(1))
    
    return None
```

## 六、输入解析流程

### 6.1 完整流程

```python
def parse_user_input(user_input, input_mode="auto", llm_client=None):
    """
    用户输入解析主函数
    
    参数:
        user_input: 用户输入（表单数据或文本）
        input_mode: 输入模式 ("structured", "text", "auto")
        llm_client: LLM客户端（纯文本模式需要）
    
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
        result = parse_text_input(user_input, llm_client)
    else:
        raise ValueError(f"不支持的输入模式: {input_mode}")
    
    # 后处理
    result = postprocess_input(result)
    
    return result


def parse_structured_input(data: dict) -> dict:
    """解析结构化输入"""
    result = {}
    
    # 直接复制
    direct_fields = [
        "地理位置", "建筑类型", "建筑面积",
        "电负荷峰值", "热负荷峰值", "冷负荷峰值",
        "可再生能源设备需求", "供热设备需求", "供冷设备需求",
        "允许买电", "允许卖电", "允许买氢", "允许卖氢",
        "text_description"
    ]
    
    for field in direct_fields:
        if field in data:
            result[field] = data[field]
    
    # 处理补充参数
    if "supplementary_params" in data:
        result["supplementary_params"] = data["supplementary_params"]
    
    return result


def postprocess_input(data: dict) -> dict:
    """输入后处理"""
    # 1. 标准化设备名称
    device_fields = ["可再生能源设备需求", "供热设备需求", "供冷设备需求", "储能设备需求"]
    for field in device_fields:
        if field in data and isinstance(data[field], list):
            data[field] = [normalize_device_name(d) for d in data[field]]
    
    # 2. 标准化省份名称
    if "地理位置" in data:
        if isinstance(data["地理位置"], list):
            data["地理位置"] = [normalize_province_name(p) for p in data["地理位置"]]
        elif isinstance(data["地理位置"], str):
            data["地理位置"] = [normalize_province_name(data["地理位置"])]
    
    # 3. 确保数值字段为数字
    numeric_fields = ["建筑面积", "电负荷峰值", "热负荷峰值", "冷负荷峰值"]
    for field in numeric_fields:
        if field in data and isinstance(data[field], str):
            num = extract_number(data[field])
            if num is not None:
                data[field] = num
    
    return data
```

## 七、使用示例

### 7.1 结构化输入

```python
# 用户表单输入
form_data = {
    "地理位置": ["陕西省"],
    "建筑类型": ["酒店"],
    "建筑面积": 12000,
    "电负荷峰值": 300,
    "热负荷峰值": 4000,
    "冷负荷峰值": 2000,
    "可再生能源设备需求": ["光伏板"],
    "供热设备需求": ["地源热泵"],
    "供冷设备需求": ["地源热泵"]
}

# 解析
result = parse_user_input(form_data, input_mode="structured")
```

### 7.2 纯文本输入

```python
# 用户文本输入
text_input = """
陕西某酒店，建筑面积12000平方米，需要光伏+地源热泵+储氢罐系统。
热负荷峰值4000kW，冷负荷峰值2000kW，电负荷峰值300kW。
"""

# 解析
result = parse_user_input(text_input, input_mode="text", llm_client=client)
```

### 7.3 调研表输入

```python
# 上传Excel调研表
file_path = "uploads/survey.xlsx"

# 解析
result = parse_excel_survey(file_path)
result = postprocess_input(result)
```
