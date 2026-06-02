# 规划报告模板规范

本文档定义了能源系统规划报告的结构、内容和格式规范。

## 一、报告结构

### 1.1 标准章节

```
# {项目名称} 能源系统规划报告

## 1. 项目概述
   1.1 项目背景
   1.2 地理位置
   1.3 建筑信息

## 2. 需求分析
   2.1 负荷特征
   2.2 设备需求
   2.3 约束条件

## 3. 优化方案
   3.1 设备选型
   3.2 能量平衡分析
   3.3 运行策略

## 4. 经济性分析
   4.1 投资成本
   4.2 运行成本
   4.3 投资回报

## 5. 碳排放分析
   5.1 碳排放量
   5.2 减排效益

## 6. 结论与建议
   6.1 方案优势
   6.2 风险提示
   6.3 优化建议

## 附录
   A. 设备参数表
   B. 负荷数据
   C. 优化代码
```

## 二、Markdown报告模板

```markdown
# {项目名称} 能源系统规划报告

**生成时间**: {datetime}  
**项目编号**: {project_id}

---

## 1. 项目概述

### 1.1 项目背景

本报告针对{地理位置}的{建筑类型}进行能源系统规划，旨在实现零碳/低碳运行目标。

### 1.2 地理位置

| 参数 | 值 |
|------|-----|
| 省份 | {地理位置} |
| 气候区 | {气候区} |
| 年日照时数 | {日照时数}小时 |

### 1.3 建筑信息

| 参数 | 值 |
|------|-----|
| 建筑类型 | {建筑类型} |
| 建筑面积 | {建筑面积} m² |
| 供热面积 | {供热面积} m² |
| 供冷面积 | {供冷面积} m² |

---

## 2. 需求分析

### 2.1 负荷特征

| 负荷类型 | 峰值 (kW) | 年总量 (万kWh) |
|---------|-----------|---------------|
| 电负荷 | {电负荷峰值} | {年电负荷} |
| 热负荷 | {热负荷峰值} | {年热负荷} |
| 冷负荷 | {冷负荷峰值} | {年冷负荷} |

### 2.2 设备需求

用户选择的设备组合：

**可再生能源设备**:
{设备列表}

**供热设备**:
{设备列表}

**供冷设备**:
{设备列表}

### 2.3 约束条件

- 允许从电网购电: {是/否}
- 允许向电网售电: {是/否}
- 允许购买氢气: {是/否}
- 允许销售氢气: {是/否}

---

## 3. 优化方案

### 3.1 设备选型

根据优化计算，推荐以下设备配置方案：

| 序号 | 设备类型 | 装机容量 | 单位 | 装机单价 | 投资成本 (万元) |
|------|---------|---------|------|---------|----------------|
| 1 | 光伏板 | {容量} | kW | {单价} | {成本} |
| 2 | 地源热泵 | {容量} | kW | {单价} | {成本} |
| ... | ... | ... | ... | ... | ... |
| **合计** | | | | | **{总投资}** |

### 3.2 能量平衡分析

#### 电力平衡

```
供给侧 = 需求侧
购电 + 光伏 + 燃料电池 = 电负荷 + 电解槽 + 热泵 + 地源热泵
```

- 年购电量: {购电量} 万kWh
- 年光伏发电量: {光伏发电} 万kWh
- 年燃料电池发电量: {燃料电池发电} 万kWh

#### 热力平衡

```
集热器 + 燃料电池 + 电锅炉 + 热泵 + 地源热泵 + 热水箱 = 热负荷
```

#### 冷量平衡

```
热泵 + 地源热泵 + 冷水机组 + 冷水箱 = 冷负荷
```

### 3.3 运行策略

**供暖季运行策略**:
- 白天: 光伏发电优先供给电负荷，余电制热/制氢
- 夜间: 燃料电池发电，地源热泵供热

**供冷季运行策略**:
- 白天: 光伏发电驱动热泵/冷水机组制冷
- 夜间: 蓄冷系统放冷

**过渡季运行策略**:
- 光伏余电制氢储能
- 电解槽消纳多余电力

---

## 4. 经济性分析

### 4.1 投资成本

| 成本项目 | 金额 (万元) | 占比 |
|---------|-------------|------|
| 设备投资 | {设备投资} | {占比}% |
| 安装费用 | {安装费用} | {占比}% |
| 其他费用 | {其他费用} | {占比}% |
| **总投资** | **{总投资}** | **100%** |

### 4.2 运行成本

| 成本项目 | 年化成本 (万元) |
|---------|-----------------|
| 购电成本 | {购电成本} |
| 购氢成本 | {购氢成本} |
| 维护费用 | {维护费用} |
| **年总运行成本** | **{年运行成本}** |

**年运行收益**:

| 收益项目 | 年化收益 (万元) |
|---------|-----------------|
| 售电收入 | {售电收入} |
| 售热收入 | {售热收入} |
| 售冷收入 | {售冷收入} |
| **年总收益** | **{年收益}** |

**年净运行成本**: {年净运行成本} 万元

### 4.3 投资回报

| 指标 | 值 |
|------|-----|
| 静态投资回收期 | {回收期} 年 |
| 内部收益率 (IRR) | {IRR}% |
| 净现值 (NPV) | {NPV} 万元 |
| 投资回报率 (ROI) | {ROI}% |

---

## 5. 碳排放分析

### 5.1 碳排放量

| 排放源 | 年排放量 (吨CO₂) | 占比 |
|--------|------------------|------|
| 购电 | {购电排放} | {占比}% |
| 购氢 | {购氢排放} | {占比}% |
| 天然气 | {天然气排放} | {占比}% |
| **年总排放** | **{年排放}** | **100%** |

### 5.2 减排效益

| 指标 | 值 |
|------|-----|
| 传统系统年排放量 | {传统排放} 吨CO₂ |
| 本方案年排放量 | {本方案排放} 吨CO₂ |
| 年减排量 | {减排量} 吨CO₂ |
| 减排比例 | {减排比例}% |
| 单位面积减排 | {单位减排} kg/m² |

---

## 6. 结论与建议

### 6.1 方案优势

1. **经济性**: 投资回收期{回收期}年，具有良好的经济性
2. **环保性**: 年减排{减排量}吨CO₂，实现{减排比例}%减排
3. **可靠性**: 多能互补，保障供能稳定

### 6.2 风险提示

1. 政策风险: 电价、氢价波动可能影响经济性
2. 技术风险: 设备老化、效率衰减
3. 市场风险: 能源市场价格波动

### 6.3 优化建议

1. 建议分期实施，降低初期投资压力
2. 关注政策动态，适时调整运行策略
3. 建立完善的运维体系，保障系统长期稳定运行

---

## 附录

### A. 设备参数表

| 设备 | 参数 | 值 | 单位 |
|------|------|-----|------|
| 光伏板 | 转换效率 | {k_pv} | - |
| 光伏板 | 装机价格 | {cost_pv} | 元/m² |
| 光伏板 | 使用寿命 | {life_pv} | 年 |
| ... | ... | ... | ... |

### B. 负荷数据

（此处可插入负荷曲线图或数据表）

### C. 优化代码

```python
（此处可插入生成的Gurobi代码）
```
```

## 三、LaTeX报告模板

```latex
\documentclass[12pt,a4paper]{article}

% 中文支持
\usepackage[UTF8]{ctex}

% 表格
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{multirow}

% 图片
\usepackage{graphicx}
\usepackage{float}

% 数学公式
\usepackage{amsmath}
\usepackage{amssymb}

% 页面设置
\usepackage{geometry}
\geometry{left=2.5cm,right=2.5cm,top=2.5cm,bottom=2.5cm}

% 页眉页脚
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhead[L]{能源系统规划报告}
\fancyhead[R]{\thepage}
\fancyfoot[C]{}

% 超链接
\usepackage{hyperref}
\hypersetup{
    colorlinks=true,
    linkcolor=blue,
    urlcolor=blue
}

\title{{项目名称} 能源系统规划报告}
\author{能源系统优化平台}
\date{\today}

\begin{document}

\maketitle

\tableofcontents
\newpage

\section{项目概述}

\subsection{项目背景}

本报告针对{地理位置}的{建筑类型}进行能源系统规划。

\subsection{地理位置}

\begin{table}[h]
\centering
\begin{tabular}{ll}
\toprule
参数 & 值 \\
\midrule
省份 & {地理位置} \\
气候区 & {气候区} \\
年日照时数 & {日照时数}小时 \\
\bottomrule
\end{tabular}
\caption{地理位置信息}
\end{table}

\subsection{建筑信息}

\begin{table}[h]
\centering
\begin{tabular}{ll}
\toprule
参数 & 值 \\
\midrule
建筑类型 & {建筑类型} \\
建筑面积 & {建筑面积} m² \\
\bottomrule
\end{tabular}
\caption{建筑信息}
\end{table}

\section{需求分析}

\subsection{负荷特征}

\begin{table}[h]
\centering
\begin{tabular}{lcc}
\toprule
负荷类型 & 峰值 (kW) & 年总量 (万kWh) \\
\midrule
电负荷 & {电负荷峰值} & {年电负荷} \\
热负荷 & {热负荷峰值} & {年热负荷} \\
冷负荷 & {冷负荷峰值} & {年冷负荷} \\
\bottomrule
\end{tabular}
\caption{负荷特征}
\end{table}

\section{优化方案}

\subsection{设备选型}

\begin{table}[h]
\centering
\begin{tabular}{llclc}
\toprule
序号 & 设备类型 & 装机容量 & 单位 & 投资成本 (万元) \\
\midrule
1 & 光伏板 & {容量} & kW & {成本} \\
2 & 地源热泵 & {容量} & kW & {成本} \\
\midrule
\multicolumn{4}{r}{合计} & {总投资} \\
\bottomrule
\end{tabular}
\caption{设备选型方案}
\end{table}

\section{经济性分析}

\subsection{投资成本}

\begin{table}[h]
\centering
\begin{tabular}{lcc}
\toprule
成本项目 & 金额 (万元) & 占比 \\
\midrule
设备投资 & {设备投资} & {占比}\% \\
安装费用 & {安装费用} & {占比}\% \\
\midrule
总投资 & {总投资} & 100\% \\
\bottomrule
\end{tabular}
\caption{投资成本}
\end{table}

\subsection{投资回报}

\begin{table}[h]
\centering
\begin{tabular}{lc}
\toprule
指标 & 值 \\
\midrule
静态投资回收期 & {回收期} 年 \\
内部收益率 (IRR) & {IRR}\% \\
净现值 (NPV) & {NPV} 万元 \\
\bottomrule
\end{tabular}
\caption{投资回报指标}
\end{table}

\section{碳排放分析}

\begin{table}[h]
\centering
\begin{tabular}{lcc}
\toprule
指标 & 值 & 单位 \\
\midrule
年总排放量 & {年排放} & 吨CO$_2$ \\
年减排量 & {减排量} & 吨CO$_2$ \\
减排比例 & {减排比例} & \% \\
\bottomrule
\end{tabular}
\caption{碳排放分析}
\end{table}

\section{结论与建议}

\subsection{方案优势}

\begin{enumerate}
    \item 经济性: 投资回收期{回收期}年
    \item 环保性: 年减排{减排量}吨CO$_2$
    \item 可靠性: 多能互补，保障供能稳定
\end{enumerate}

\appendix

\section{设备参数表}

（设备参数详细表格）

\section{负荷数据}

（负荷曲线图或数据表）

\section{优化代码}

\begin{verbatim}
（生成的Gurobi代码）
\end{verbatim}

\end{document}
```

## 四、报告生成函数

### 4.1 Markdown报告生成

```python
def generate_markdown_report(project_data: dict) -> str:
    """
    生成Markdown格式报告
    
    参数:
        project_data: 项目完整数据
    
    返回:
        str: Markdown格式报告内容
    """
    description = project_data.get("description", {})
    parameters = project_data.get("parameters", {})
    opt_result = project_data.get("opt_result", {})
    
    report = []
    
    # 标题
    name = description.get("项目名称", "能源系统")
    report.append(f"# {name} 能源系统规划报告\n")
    report.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    report.append(f"**项目编号**: {project_data.get('meta', {}).get('project_id', 'N/A')}\n")
    report.append("---\n")
    
    # 1. 项目概述
    report.append("## 1. 项目概述\n")
    report.append("### 1.1 地理位置\n")
    report.append(f"- 省份: {description.get('地理位置', '未知')}")
    report.append(f"- 建筑类型: {description.get('建筑类型', '未知')}")
    report.append(f"- 建筑面积: {description.get('建筑面积', '未知')} m²\n")
    
    # 2. 需求分析
    report.append("## 2. 需求分析\n")
    report.append("### 2.1 负荷特征\n")
    report.append("| 负荷类型 | 峰值 (kW) |")
    report.append("|---------|-----------|")
    report.append(f"| 电负荷 | {description.get('电负荷峰值', '未知')} |")
    report.append(f"| 热负荷 | {description.get('热负荷峰值', '未知')} |")
    report.append(f"| 冷负荷 | {description.get('冷负荷峰值', '未知')} |\n")
    
    # 3. 优化方案
    report.append("## 3. 优化方案\n")
    report.append("### 3.1 设备选型\n")
    report.append("| 设备类型 | 装机容量 | 单位 |")
    report.append("|---------|---------|------|")
    
    for key, value in opt_result.items():
        if key.endswith("_inst") and value > 0:
            device_name = key.replace("_inst", "")
            unit = get_device_unit(device_name)
            report.append(f"| {device_name} | {value:.2f} | {unit} |")
    
    report.append("")
    
    # 4. 经济性分析
    report.append("## 4. 经济性分析\n")
    obj_value = opt_result.get("obj", 0)
    report.append(f"**年化总成本**: {obj_value:,.2f} 元\n")
    
    # ...
    
    return "\n".join(report)
```

### 4.2 LaTeX报告生成

```python
def generate_latex_report(project_data: dict) -> str:
    """
    生成LaTeX格式报告
    """
    # 类似Markdown，但使用LaTeX语法
    # 参考上面的LaTeX模板
    pass
```

## 五、报告内容计算

### 5.1 经济指标计算

```python
def calculate_economic_indicators(opt_result: dict, parameters: dict) -> dict:
    """
    计算经济性指标
    """
    # 总投资
    total_investment = sum(
        get_device_cost(device) * capacity
        for device, capacity in opt_result.items()
        if device.endswith("_inst")
    )
    
    # 年运行成本
    annual_opex = opt_result.get("obj", 0)
    
    # 静态投资回收期
    if annual_opex > 0:
        payback_period = total_investment / annual_opex
    else:
        payback_period = float('inf')
    
    return {
        "total_investment": total_investment,
        "annual_opex": annual_opex,
        "payback_period": payback_period
    }
```

### 5.2 碳排放计算

```python
def calculate_carbon_emissions(opt_result: dict, parameters: dict) -> dict:
    """
    计算碳排放指标
    """
    carbon = parameters.get("carbon", {})
    alpha_e = carbon.get("alpha_e", 0.5839)  # 电网排放因子 kg/kWh
    
    # 购电量
    total_purchase = sum(opt_result.get("p_pur", []))
    
    # 购电排放
    electricity_emission = total_purchase * alpha_e / 1000  # 转换为吨
    
    # 传统系统排放（假设）
    traditional_emission = electricity_emission * 1.5  # 示例
    
    return {
        "annual_emission": electricity_emission,
        "traditional_emission": traditional_emission,
        "reduction": traditional_emission - electricity_emission,
        "reduction_ratio": (traditional_emission - electricity_emission) / traditional_emission * 100
    }
```

## 六、设备单位映射

```python
DEVICE_UNITS = {
    "pv": "kW",      # 光伏板
    "sc": "m²",      # 太阳能集热器
    "fc": "kW",      # 燃料电池
    "el": "kW",      # 电解槽
    "eb": "kW",      # 电锅炉
    "hp": "kW",      # 空气源热泵
    "ghp": "kW",     # 地源热泵
    "gb": "kW",      # 燃气锅炉
    "ch": "kW",      # 冷水机组
    "abc": "kW",     # 吸收式制冷机
    "hst": "kg",     # 储氢罐
    "tank": "kg",    # 蓄水箱
    "bs": "kWh",     # 蓄电池
    "wt": "kW"       # 风电
}

def get_device_unit(device_prefix: str) -> str:
    """获取设备单位"""
    return DEVICE_UNITS.get(device_prefix, "-")
```
