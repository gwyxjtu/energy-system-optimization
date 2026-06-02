# 项目管理规范

本文档定义了能源系统优化项目的文件管理和存储规范。

## 一、项目目录结构

```
projects/{project_id}/
├── meta.json                    # 项目元信息（必需）
├── description.json             # 结构化需求描述（必需）
├── user_text_input.md           # 用户原始文本输入（纯文本模式）
├── json_description.json        # LLM生成的JSON描述
├── parameters.json              # 优化模型参数
├── code.py                      # 生成的Gurobi代码
├── period_data_code.py          # 时序数据代码
├── opt_res/                     # 优化结果目录
│   ├── planning_result.json     # 装机容量规划结果
│   ├── operation_value.xlsx     # 逐时运行数据
│   └── mip.log                  # 求解器日志
├── report/                      # 规划报告目录
│   ├── report.md                # Markdown格式报告
│   └── report.tex               # LaTeX格式报告
├── uploads/                     # 用户上传文件目录
│   ├── load_data.csv            # 负荷数据
│   └── solar_data.csv           # 光伏数据
└── failed_prompts/              # 失败的prompt记录（调试用）
    └── clarify_20260601.json
```

## 二、项目ID生成规则

```python
def generate_project_id(name: str) -> str:
    """
    项目ID格式: {slug}_{timestamp}_{uuid}
    
    示例:
    - 陕西酒店光伏项目_20260601_204845_d0dc08
    - 零碳园区规划_20260602_101530_a1b2c3
    """
    slug = slugify(name)[:40]  # 项目名称拼音/英文
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    short_uuid = uuid.uuid4().hex[:6]
    return f"{slug}_{timestamp}_{short_uuid}"
```

### slugify函数

```python
def slugify(name: str) -> str:
    """将任意项目名称转成安全的文件夹片段"""
    if not name:
        return "project"
    name = name.strip()
    # 移除非法字符
    name = re.sub(r'[\\/:*?"<>|]+', '', name)
    # 空格转下划线
    name = re.sub(r'\s+', '_', name)
    return name[:40] or "project"
```

## 三、meta.json格式

```json
{
  "project_id": "陕西酒店_20260601_204845_d0dc08",
  "name": "陕西某酒店能源系统规划",
  "created_at": "2026-06-01T20:48:45",
  "updated_at": "2026-06-01T21:30:00",
  "input_mode": "structured",
  "status": "completed",
  "summary": "位置: 陕西 | 类型: 酒店 | 光伏+地源热泵+储氢罐",
  "tags": ["酒店", "光伏", "氢能"],
  "stages_completed": ["input", "clarify", "json", "parameters", "code", "optimize", "report"],
  "has_opt_res": true,
  "has_report": true
}
```

### 字段说明

| 字段 | 类型 | 说明 |
|------|------|------|
| project_id | string | 项目唯一标识 |
| name | string | 用户可见的项目名称 |
| created_at | ISO datetime | 创建时间 |
| updated_at | ISO datetime | 最后更新时间 |
| input_mode | enum | "structured" 或 "text" |
| status | enum | "created" / "in_progress" / "completed" / "failed" |
| summary | string | 项目摘要（用于列表展示） |
| tags | array | 项目标签 |
| stages_completed | array | 已完成的阶段列表 |
| has_opt_res | bool | 是否有优化结果 |
| has_report | bool | 是否有规划报告 |

## 四、description.json格式

### 结构化模式

```json
{
  "地理位置": ["陕西省"],
  "建筑类型": ["酒店"],
  "建筑面积": 12000,
  "电负荷峰值": 300,
  "热负荷峰值": 4000,
  "冷负荷峰值": 2000,
  "可再生能源设备需求": ["光伏板", "储氢罐"],
  "供热设备需求": ["地源热泵", "热水箱"],
  "供冷设备需求": ["地源热泵", "冷水箱"],
  "允许买电": true,
  "允许卖电": true,
  "允许买氢": true,
  "允许卖氢": true,
  "text_description": "需要光伏+地源热泵+储氢罐系统",
  "supplementary_params": {
    "光伏板_k_pv": {"device": "光伏板", "label": "转换效率", "value": 0.21},
    "地源热泵_k_ghp_g": {"device": "地源热泵", "label": "热转换效率", "value": 3.8}
  },
  "分时电价": [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5],
  "氢气购买价格": 20.0,
  "氢气销售价格": 15.0
}
```

### 纯文本模式

```json
{
  "text_description": "陕西某酒店，建筑面积12000平方米，需要光伏+地源热泵+储氢罐系统，热负荷峰值4000kW，冷负荷峰值2000kW，电负荷峰值300kW",
  "supplementary_params": {}
}
```

## 五、项目管理API

### 5.1 创建项目

```python
def create_project(name: str, description: dict, input_mode: str = "auto") -> dict:
    """
    创建新项目
    
    参数:
        name: 项目名称
        description: 需求描述
        input_mode: 输入模式 ("structured", "text", "auto")
    
    返回:
        meta: 项目元信息
    """
    project_id = generate_project_id(name)
    project_dir = PROJECTS_ROOT / project_id
    project_dir.mkdir(parents=True, exist_ok=True)
    
    # 自动检测输入模式
    if input_mode == "auto":
        input_mode = detect_input_mode(description)
    
    # 创建meta
    now = datetime.now().isoformat()
    meta = {
        "project_id": project_id,
        "name": name,
        "created_at": now,
        "updated_at": now,
        "input_mode": input_mode,
        "status": "created",
        "summary": make_summary(description, input_mode),
        "stages_completed": ["input"]
    }
    
    # 写入文件
    write_json(project_dir / "meta.json", meta)
    write_json(project_dir / "description.json", description)
    
    # 纯文本模式额外保存原始文本
    if input_mode == "text":
        text = description.get("text_description", "")
        write_text(project_dir / "user_text_input.md", text)
    
    return meta
```

### 5.2 保存阶段结果

```python
def save_stage_result(project_id: str, stage: str, data: dict) -> bool:
    """
    保存某个阶段的结果
    
    参数:
        project_id: 项目ID
        stage: 阶段名称 ("json", "parameters", "code", "optimize", "report")
        data: 阶段数据
    """
    project_dir = PROJECTS_ROOT / project_id
    
    stage_mapping = {
        "json": ("json_description.json", lambda d: d),
        "parameters": ("parameters.json", lambda d: d),
        "code": ("code.py", lambda d: d.get("code", "")),
        "period_data": ("period_data_code.py", lambda d: d.get("code", "")),
        "optimize": ("opt_res/planning_result.json", lambda d: d),
        "report_md": ("report/report.md", lambda d: d.get("content", "")),
        "report_tex": ("report/report.tex", lambda d: d.get("content", ""))
    }
    
    if stage not in stage_mapping:
        return False
    
    filename, extractor = stage_mapping[stage]
    file_path = project_dir / filename
    file_path.parent.mkdir(parents=True, exist_ok=True)
    
    content = extractor(data)
    
    if filename.endswith('.py') or filename.endswith('.md') or filename.endswith('.tex'):
        write_text(file_path, content)
    else:
        write_json(file_path, content)
    
    # 更新meta
    update_meta(project_id, {
        "updated_at": datetime.now().isoformat(),
        "status": "in_progress"
    })
    
    # 更新stages_completed
    meta = read_json(project_dir / "meta.json")
    if stage not in meta.get("stages_completed", []):
        meta.setdefault("stages_completed", []).append(stage)
        write_json(project_dir / "meta.json", meta)
    
    return True
```

### 5.3 加载项目

```python
def load_project(project_id: str) -> dict:
    """
    加载项目全部内容
    
    返回:
        dict: 包含所有阶段数据的字典
    """
    project_dir = PROJECTS_ROOT / project_id
    
    if not project_dir.exists():
        return None
    
    return {
        "meta": read_json(project_dir / "meta.json"),
        "description": read_json(project_dir / "description.json"),
        "text_input": read_text(project_dir / "user_text_input.md"),
        "json_description": read_json(project_dir / "json_description.json"),
        "parameters": read_json(project_dir / "parameters.json"),
        "code": read_text(project_dir / "code.py"),
        "period_data_code": read_text(project_dir / "period_data_code.py"),
        "opt_result": read_json(project_dir / "opt_res/planning_result.json"),
        "report_md": read_text(project_dir / "report/report.md"),
        "report_tex": read_text(project_dir / "report/report.tex")
    }
```

### 5.4 列出项目

```python
def list_projects(limit: int = 50) -> list:
    """
    列出所有项目，按更新时间倒序
    """
    projects = []
    
    for project_dir in PROJECTS_ROOT.iterdir():
        if not project_dir.is_dir():
            continue
        
        meta_path = project_dir / "meta.json"
        if not meta_path.exists():
            continue
        
        meta = read_json(meta_path)
        if meta:
            meta["path"] = str(project_dir)
            projects.append(meta)
    
    # 按更新时间排序
    projects.sort(key=lambda x: x.get("updated_at", ""), reverse=True)
    
    return projects[:limit]
```

### 5.5 删除项目

```python
def delete_project(project_id: str) -> bool:
    """删除项目目录"""
    project_dir = PROJECTS_ROOT / project_id
    
    if project_dir.exists():
        shutil.rmtree(project_dir)
        return True
    
    return False
```

## 六、辅助函数

### 6.1 输入模式检测

```python
def detect_input_mode(description: dict) -> str:
    """自动检测输入模式"""
    # 纯文本模式：只有text_description字段
    structural_keys = [k for k in description.keys() 
                      if k not in {"text_description", "supplementary_params"}]
    text_val = (description.get("text_description") or "").strip()
    
    if text_val and not structural_keys:
        return "text"
    
    return "structured"
```

### 6.2 生成摘要

```python
def make_summary(description: dict, input_mode: str) -> str:
    """生成项目摘要（用于列表展示）"""
    if input_mode == "text":
        text = (description.get("text_description") or "").strip()
        return f"纯文本: {text[:60]}{'...' if len(text) > 60 else ''}"
    
    parts = []
    
    loc = description.get("地理位置")
    if loc:
        parts.append(f"位置: {loc if isinstance(loc, str) else ','.join(loc)}")
    
    btype = description.get("建筑类型")
    if btype:
        parts.append(f"类型: {btype if isinstance(btype, str) else ','.join(btype)}")
    
    devices = (
        description.get("可再生能源设备需求", []) +
        description.get("供热设备需求", []) +
        description.get("供冷设备需求", [])
    )
    if devices:
        parts.append(f"设备: {','.join(devices[:3])}{'...' if len(devices) > 3 else ''}")
    
    return " | ".join(parts) if parts else "(结构化模式)"
```

## 七、使用示例

```python
# 1. 创建项目
description = {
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
meta = create_project("陕西酒店能源规划", description)
project_id = meta["project_id"]

# 2. 保存各阶段结果
save_stage_result(project_id, "json", json_description)
save_stage_result(project_id, "parameters", parameters)
save_stage_result(project_id, "code", {"code": generated_code})
save_stage_result(project_id, "optimize", planning_result)

# 3. 生成报告
report_md = generate_markdown_report(load_project(project_id))
save_stage_result(project_id, "report_md", {"content": report_md})

# 4. 更新状态
update_meta(project_id, {"status": "completed"})

# 5. 列出所有项目
projects = list_projects()
for p in projects:
    print(f"{p['name']} - {p['summary']}")
```
