---
name: energy-system-optimization
description: "能源系统容量规划优化建模 —— LLM驱动的设备选型与容量优化（Gurobi/SCIP）"
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [energy, optimization, gurobi, capacity-planning, milp, zero-carbon]
    related_skills: [gurobi-optimization]
---

# 能源系统容量规划优化建模

本skill聚焦于**能源系统的设备容量规划问题**，通过LLM将自然语言需求转化为Gurobi优化代码，求解最优装机方案。

## 适用场景

- 零碳园区/数据中心的能源系统规划
- 可再生能源（光伏、风电）+ 储能系统的容量优化
- 冷热电三联供系统的设备选型
- 氢能系统（电解槽+燃料电池+储氢罐）的容量规划
- 综合能源系统的经济性分析

## 核心工作流

```
用户需求 → 结构化JSON → 参数JSON → Gurobi代码 → 优化求解 → 结果输出
```

### 阶段1：需求解析（user → json）

将用户自然语言描述解析为结构化JSON，包含：
- 地理位置（省份）
- 建筑类型（公寓/酒店/餐厅/办公楼）
- 设备需求（发电/制热/制冷/储能设备）
- 负荷峰值（电/热/冷）
- 市场规则（允许买卖电/氢）

### 阶段2：参数完备性检查（clarify）

检查设备建模所需参数是否完整：
- 最大装机容量
- 转换效率
- 使用寿命
- 装机价格

缺失参数自动从知识库默认值填充或向用户追问。

### 阶段3：参数生成（json → parameters）

生成完整的优化模型参数JSON，包含：
- 负荷信息（province, building_type, p_max, g_max, q_max）
- 价格信息（分时电价、热价、冷价、氢价）
- 设备参数（各设备的效率、价格、寿命）
- 碳排放因子

### 阶段4：代码生成（parameters → code）

根据参数JSON生成Gurobi求解代码，包含：
- 变量定义（装机容量 + 逐时运行变量）
- 设备约束（容量约束 + 运行约束）
- 能量平衡约束（电/热/冷/氢）
- 目标函数（年化CAPEX + OPEX最小化）

### 阶段5：求解与结果提取

执行优化代码，提取：
- 装机容量规划结果（各设备最优装机量）
- 年度运行成本
- 逐时运行数据（8760小时或典型日）

## 设备知识库

支持14类能源设备，详见 [01-device-knowledge.md](references/01-device-knowledge.md)：

| 类别 | 设备 | 代码前缀 | 能量平衡 |
|------|------|----------|----------|
| 发电 | 光伏板 | pv | 电平衡(+) |
| 发电 | 燃料电池 | fc | 电(+), 热(+), 氢(-) |
| 发电 | 风电 | wt | 电(+) |
| 制热 | 太阳能集热器 | sc | 热(+) |
| 制热 | 电锅炉 | eb | 热(+), 电(-) |
| 制热 | 空气源热泵 | hp | 热(+), 冷(+), 电(-) |
| 制热 | 地源热泵 | ghp | 热(+), 冷(+), 电(-) |
| 制热 | 中深层地源热泵 | ghp_d | 热(+), 电(-) (不能供冷) |
| 制热 | 燃气锅炉 | gb | 热(+), 气(-) |
| 制冷 | 冷水机组 | ch | 冷(+), 电(-) |
| 制冷 | 吸收式制冷机 | abc | 冷(+), 热(-) |
| 储能 | 储氢罐 | hst | 氢(储/放) |
| 储能 | 蓄水箱 | tank | 热/冷(储/放) |
| 储能 | 蓄电池 | bs | 电(储/放) |
| 氢能 | 电解槽 | el | 氢(+), 电(-) |

## 能量平衡体系

详见 [02-energy-balance-patterns.md](references/02-energy-balance-patterns.md)：

```
电平衡：购电 + 光伏 + 燃料电池 - 卖电 = 电负荷 + 电解槽 + 电锅炉 + 热泵 + 地源热泵 + 冷水机组
热平衡：集热器 + 燃料电池 + 电锅炉 + 热泵 + 地源热泵 + 热水箱 = 热负荷 + 吸收式制冷机
冷平衡：热泵 + 地源热泵 + 冷水机组 + 冷水箱 = 冷负荷
氢平衡：购氢 + 电解槽 - 燃料电池 - 卖氢 = 储氢罐变化量
```

## 快速开始

### 1. 描述需求

```
用户：陕西某酒店，建筑面积12000m²，需要光伏+地源热泵+储氢罐，
     热负荷峰值4000kW，冷负荷峰值2000kW，电负荷峰值300kW
```

### 2. 生成参数JSON

参考 [04-prompt-templates.md](references/04-prompt-templates.md) 中的param_prompt模板。

### 3. 生成求解代码

参考 [templates/planning_problem_full.py](templates/planning_problem_full.py) 中的完整代码模板。

### 4. 执行求解

```python
model = planning_problem(period_data, input_param)
model.optimize()
```

## 完整工作流

```
用户输入（调研表/文本/表单）
    ↓
[阶段1] 输入解析
    ├── 结构化模式 → 直接解析表单
    └── 纯文本模式 → LLM提取关键信息
    ↓
[阶段2] 参数完备性检查（Clarify）
    ├── 信息完备 → 继续
    └── 信息缺失 → 追问补充参数 → 用户补充 → 重新检查
    ↓
[阶段3] 生成JSON描述（user → json）
    ↓
[阶段4] 生成优化参数（json → parameters）
    ↓
[阶段5] 生成Gurobi代码（parameters → code）
    ↓
[阶段6] 执行优化求解（exec_opt）
    ↓
[阶段7] 生成规划报告
    ├── Markdown格式
    └── LaTeX格式（可选）
    ↓
项目保存（自动/手动）
```

### 阶段1：输入解析

支持两种输入模式：

**结构化模式**：
- 通过表单选择地理位置、建筑类型
- 填写负荷峰值、建筑面积
- 选择设备需求（多选）
- 上传负荷数据文件（可选）

**纯文本模式**：
- 自然语言描述需求
- 调研表文档解析（Word/PDF）
- LLM自动提取关键信息

详见 [08-input-parsing.md](references/08-input-parsing.md)

### 阶段2：参数完备性检查（Clarify）

当用户输入信息不全时，系统自动追问：

```
┌─────────────────────────────────────────────────────────┐
│ 检测到以下参数缺失，请补充：                              │
├─────────────────────────────────────────────────────────┤
│ 【光伏板】最大装机容量 (kW)：[________]                  │
│ 【光伏板】装机价格 (元/m²)：[________]                   │
│ 【燃料电池】电转换效率 (kWh/kg)：[________]              │
│ 【储氢罐】最大装机容量 (kg)：[________]                  │
├─────────────────────────────────────────────────────────┤
│ [跳过并使用默认值]    [提交补充信息]                      │
└─────────────────────────────────────────────────────────┘
```

**参数优先级**：
```
用户输入 > 补充参数 > 知识库默认值 > 推荐值
```

### 阶段7：规划报告生成

支持两种输出格式：

| 格式 | 适用场景 | 文件扩展名 |
|------|---------|-----------|
| Markdown | 快速查看、在线分享 | .md |
| LaTeX | 学术论文、正式文档 | .tex |

报告内容包括：
1. 项目概述
2. 需求分析
3. 优化方案（设备选型、能量平衡）
4. 经济性分析（投资成本、运行成本、投资回报）
5. 碳排放分析
6. 结论与建议
7. 附录（设备参数、负荷数据、优化代码）

详见 [07-report-template.md](references/07-report-template.md)

## 项目管理

每个优化项目独立存储，包含完整的输入、中间结果和输出：

```
projects/{project_id}/
├── meta.json                # 项目元信息
├── description.json         # 结构化需求描述
├── user_text_input.md       # 用户原始文本输入
├── json_description.json    # LLM生成的JSON描述
├── parameters.json          # 优化模型参数
├── code.py                  # 生成的Gurobi代码
├── opt_res/                 # 优化结果
│   ├── planning_result.json
│   └── operation_value.xlsx
├── report/                  # 规划报告
│   ├── report.md
│   └── report.tex
└── uploads/                 # 用户上传文件
```

详见 [06-project-management.md](references/06-project-management.md)

## 文件索引

| 文件 | 说明 |
|------|------|
| **参考文档** | |
| [01-device-knowledge.md](references/01-device-knowledge.md) | 14类设备的变量、参数、约束定义 |
| [02-energy-balance-patterns.md](references/02-energy-balance-patterns.md) | 电/热/冷/氢/气平衡方程模板 |
| [03-price-and-region-data.md](references/03-price-and-region-data.md) | 31省份电价、光伏辐照、负荷数据索引 |
| [04-prompt-templates.md](references/04-prompt-templates.md) | 5阶段LLM Prompt模板 |
| [05-code-generation-guide.md](references/05-code-generation-guide.md) | Gurobi代码生成规范和最佳实践 |
| [06-project-management.md](references/06-project-management.md) | 项目管理规范 |
| [07-report-template.md](references/07-report-template.md) | 规划报告模板规范 |
| [08-input-parsing.md](references/08-input-parsing.md) | 输入解析规范 |
| [09-medium-deep-geothermal.md](references/09-medium-deep-geothermal.md) | 中深层地源热泵设备知识（新设备） |
| [llm-api-wrapper.md](references/llm-api-wrapper.md) | LLM API调用封装（重试、续写、代码提取） |
| [case-study-mining-area.md](references/case-study-mining-area.md) | 案例：肃北矿区项目 |
| [device_defaults.json](references/device_defaults.json) | 设备默认参数 |
| **代码模板** | |
| [templates/planning_problem_full.py](templates/planning_problem_full.py) | 完整能源规划问题代码模板 |
| [templates/device_constraints_snippets.py](templates/device_constraints_snippets.py) | 各设备约束代码片段 |
| [templates/energy_balance_templates.py](templates/energy_balance_templates.py) | 能量平衡代码模板 |
| [templates/project_manager.py](templates/project_manager.py) | 项目管理代码 |
| [templates/report_generator.py](templates/report_generator.py) | 报告生成代码 |
| **辅助脚本** | |
| [scripts/validate_model.py](scripts/validate_model.py) | 模型验证脚本 |
| [scripts/parameter_checker.py](scripts/parameter_checker.py) | 参数完备性检查 |
| [scripts/input_parser.py](scripts/input_parser.py) | 输入解析脚本 |
| [templates/planning_problem_full.py](templates/planning_problem_full.py) | 完整能源规划问题代码模板 |
| [templates/device_constraints_snippets.py](templates/device_constraints_snippets.py) | 各设备约束代码片段 |
| [templates/energy_balance_templates.py](templates/energy_balance_templates.py) | 能量平衡代码模板 |
| [templates/project_manager.py](templates/project_manager.py) | 项目管理代码 |
| [templates/report_generator.py](templates/report_generator.py) | 报告生成代码 |
| **辅助脚本** | |
| [scripts/validate_model.py](scripts/validate_model.py) | 模型验证脚本 |
| [scripts/parameter_checker.py](scripts/parameter_checker.py) | 参数完备性检查 |
| [scripts/input_parser.py](scripts/input_parser.py) | 输入解析脚本 |
| **数据文件** | |
| [references/device_defaults.json](references/device_defaults.json) | 设备默认参数 |

## 常见问题与陷阱

### 1. 代码模板log_dir路径问题

**问题**：生成的代码使用 `log_dir = str(Path(__file__).parent)`，但执行时可能路径不对。

**解决**：在代码开头设置正确的log_dir：
```python
log_dir = str(Path(__file__).parent)
Path(log_dir + "/opt_res").mkdir(parents=True, exist_ok=True)
```

**注意**：确保从项目目录执行代码，或使用绝对路径。

### 2. 非标准建筑类型处理

**问题**：矿区、工业园区等非标准建筑类型无法匹配负荷数据。

**解决**：使用最接近的建筑类型作为代理：
- 矿区 → 办公楼 (Office)
- 工业园区 → 办公楼 (Office)
- 仓库 → 餐厅 (Restaurant) - 24小时运行

### 3. 中深层地源热泵供冷问题

**问题**：中深层地源热泵只能供热，不能供冷。

**解决**：如果项目需要供冷，必须额外配置冷水机组：
```python
# 热平衡：使用地源热泵
model.addConstr(g_ghp_d[t] == g_load[t])

# 冷平衡：使用冷水机组
model.addConstr(q_ch[t] == q_load[t])
```

### 4. 平均电价处理

**问题**：用户只提供平均综合电价，没有分时电价。

**解决**：假设24小时统一电价：
```python
p_price = [0.4626] * 24  # 使用平均电价
```

### 5. 不允许卖电的处理

**问题**：用户明确不允许向电网售电。

**解决**：不定义卖电变量，或设置为0：
```python
# 方案1：不定义卖电变量
# 电平衡：购电 + 光伏 = 电负荷 + 设备耗电

# 方案2：定义但限制为0
p_sell = [model.addVar(vtype=GRB.CONTINUOUS, lb=0, ub=0, name=f"p_sell[{t}]") for t in range(period)]
```

### 6. 调研表数据提取

**问题**：Word调研表格式复杂，数据分散在多处。

**解决**：按以下优先级提取：
1. 表格中的结构化数据
2. 段落中的关键数值（使用正则表达式）
3. 注释和附录中的补充信息

## 必需数据文件

本skill需要配合以下数据文件使用（来自ChickenPlan4LLM项目）：

### 负荷仿真数据 (data/load/)
- **路径**: `ChickenPlan4LLM/data/load/`
- **大小**: 72MB, 123个CSV文件
- **格式**: `{建筑类型}_{省份}_{城市}_load.csv`
- **内容**: EnergyPlus仿真生成的逐时负荷数据（8760小时）
- **列**: Electricity Load, Heating Load, Cooling Load, Solar Radiation

### 光伏辐照数据 (data/solar/)
- **路径**: `ChickenPlan4LLM/data/solar/`
- **大小**: 9.6MB, 32个CSV文件
- **格式**: `{省份}_{城市}_pv.csv`
- **内容**: 典型气象年逐时太阳辐射强度

### 知识库映射文件
- `load_knowledge_set.json`: 省份→建筑类型→负荷文件路径映射
- `ggp_knowledge_set.json`: 省份→光伏文件路径、分时电价、热价、冷价

### 数据加载方法
```python
# 根据省份和建筑类型加载负荷数据
def load_data(province, building_type, p_max, g_max, q_max):
    # 从load_knowledge_set.json获取文件路径
    # 读取CSV并按峰值缩放
    load = pd.read_csv(file_path)
    p_load = load['Electricity Load [kwh]'] / max(load['Electricity Load [kwh]']) * p_max
    g_load = load['Heating Load [kwh]'] / max(load['Heating Load [kwh]']) * g_max
    q_load = load['Cooling Load [kwh]'] / max(load['Cooling Load [kwh]']) * q_max
    r_solar = load['Environment:Site Direct Solar Radiation Rate per Area [W/m2](Hourly)']
    return p_load, g_load, q_load, r_solar
```

**⚠️ 重要**: 不要用数学公式生成负荷数据，必须使用真实仿真数据。动态生成的数据不准确，没有地区和建筑类型差异。

## LLM调用封装

原项目提供了完整的OpenAI API调用封装（`module/utils.py`），包含：
- `call_openai()`: 非流式调用，支持重试和续写
- `call_openai_stream()`: 流式输出
- `count_tokens()`: token计算
- `extract_code_block()`: 从LLM输出提取代码块
- `insert_print()`: 在代码中插入结果打印

详见 [references/llm-api-wrapper.md](references/llm-api-wrapper.md)

## 注意事项

1. **变量命名规范**：装机容量用`{prefix}_inst`，逐时变量用`{prefix}_{name}[t]`
2. **能量平衡完整性**：每个出现在能量平衡中的设备都必须有对应的设备约束
3. **储能周期性**：储氢罐/蓄水箱在调度周期结束时须与初始状态一致
4. **目标函数**：必须包含所有设备的年化投资成本(capex)和运行成本(opex)
5. **负荷方向**：g_load、p_load、q_load必须在能量平衡等式右侧
6. **参数优先级**：用户输入 > 补充参数 > 知识库默认值
7. **项目独立性**：每个项目独立存储，支持随时保存和恢复
8. **数据真实性**：必须使用EnergyPlus仿真数据，不要用数学公式近似生成
