# 规划报告模板规范

本文档定义了能源系统规划报告的格式要求、必备图表和模板。

## 一、报告格式要求

### 1.1 表格规范

- 使用**三线表**（booktabs宏包）
- 表格居中
- 表头加粗
- 数值右对齐

LaTeX示例：
```latex
\begin{table}[H]
\centering
\begin{tabular}{lcc}
\toprule
\textbf{设备类型} & \textbf{装机容量} & \textbf{单位} \\
\midrule
光伏板 & 2,487 & kW \\
地源热泵 & 563 & kW \\
\bottomrule
\end{tabular}
\caption{设备选型方案}
\end{table}
```

### 1.2 必备图表

**每份报告必须包含以下3张图：**

1. **全年负荷曲线图** (fig_annual_load.pdf)
   - 电/热/冷三种负荷叠加显示
   - 横轴：全年8760小时
   - 纵轴：功率 (kW)

2. **分项负荷曲线图** (fig_three_loads.pdf)
   - 电/热/冷三种负荷分别显示（3个子图）
   - 使用面积图展示

3. **典型日运行图** (fig_typical_day_operation.pdf)
   - 夏季典型日 vs 冬季典型日并排显示
   - 展示光伏发电、电网购电、负荷的关系
   - 使用堆叠面积图

### 1.3 图表生成代码

```python
import matplotlib.pyplot as plt
import numpy as np

def generate_report_figures(p_load, g_load, q_load, r_solar, 
                            opt_result, output_dir):
    """生成报告必备图表"""
    
    pv_inst = opt_result.get('pv_inst', 0)
    k_pv = 0.21
    
    hours = np.arange(8760)
    
    # 图1：全年负荷曲线
    fig1, ax1 = plt.subplots(figsize=(12, 4))
    ax1.plot(hours, p_load, 'b-', alpha=0.6, linewidth=0.5, label='Electric')
    ax1.plot(hours, g_load, 'r-', alpha=0.6, linewidth=0.5, label='Heating')
    ax1.plot(hours, q_load, 'g-', alpha=0.6, linewidth=0.5, label='Cooling')
    ax1.set_xlabel('Hour of Year')
    ax1.set_ylabel('Power (kW)')
    ax1.set_title('Annual Load Profile')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    plt.savefig(f"{output_dir}/fig_annual_load.pdf", dpi=300, bbox_inches='tight')
    
    # 图2：分项负荷
    fig2, axes = plt.subplots(3, 1, figsize=(12, 8), sharex=True)
    axes[0].fill_between(hours, p_load, alpha=0.3, color='blue')
    axes[0].set_ylabel('Electric Load (kW)')
    axes[1].fill_between(hours, g_load, alpha=0.3, color='red')
    axes[1].set_ylabel('Heating Load (kW)')
    axes[2].fill_between(hours, q_load, alpha=0.3, color='green')
    axes[2].set_ylabel('Cooling Load (kW)')
    axes[2].set_xlabel('Hour of Year')
    plt.savefig(f"{output_dir}/fig_three_loads.pdf", dpi=300, bbox_inches='tight')
    
    # 图3：典型日运行图
    summer_day = 192  # 7月15日
    winter_day = 14   # 1月15日
    
    p_load_s = p_load[summer_day*24:(summer_day+1)*24]
    r_solar_s = r_solar[summer_day*24:(summer_day+1)*24]
    p_pv_s = np.minimum(k_pv * pv_inst * r_solar_s, p_load_s)
    p_pur_s = p_load_s - p_pv_s
    
    p_load_w = p_load[winter_day*24:(winter_day+1)*24]
    r_solar_w = r_solar[winter_day*24:(winter_day+1)*24]
    p_pv_w = np.minimum(k_pv * pv_inst * r_solar_w, p_load_w)
    p_pur_w = p_load_w - p_pv_w
    
    fig3, (ax3a, ax3b) = plt.subplots(1, 2, figsize=(14, 5))
    hours_day = np.arange(24)
    
    ax3a.stackplot(hours_day, p_pv_s, p_pur_s,
                   labels=['PV', 'Grid'], colors=['#FFD700', '#4169E1'])
    ax3a.plot(hours_day, p_load_s, 'k-', linewidth=2, label='Load')
    ax3a.set_title('Summer Typical Day')
    ax3a.legend()
    
    ax3b.stackplot(hours_day, p_pv_w, p_pur_w,
                   labels=['PV', 'Grid'], colors=['#FFD700', '#4169E1'])
    ax3b.plot(hours_day, p_load_w, 'k-', linewidth=2, label='Load')
    ax3b.set_title('Winter Typical Day')
    ax3b.legend()
    
    plt.savefig(f"{output_dir}/fig_typical_day_operation.pdf", dpi=300, bbox_inches='tight')
    
    print(f"Figures saved to {output_dir}")
```

---

## 二、LaTeX报告模板

```latex
\documentclass[12pt,a4paper]{article}

% 中文支持
\usepackage[UTF8]{ctex}

% 表格
\usepackage{booktabs}
\usepackage{array}
\usepackage{multirow}

% 图片
\usepackage{graphicx}
\usepackage{float}

% 数学公式
\usepackage{amsmath}

% 页面设置
\usepackage{geometry}
\geometry{left=2.5cm,right=2.5cm,top=2.5cm,bottom=2.5cm}

% 页眉页脚
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhead[L]{项目名称 能源系统规划报告}
\fancyhead[R]{\thepage}
\fancyfoot[C]{}

% 超链接
\usepackage{hyperref}
\hypersetup{colorlinks=true,linkcolor=blue,urlcolor=blue}

\title{\textbf{项目名称 能源系统规划报告}}
\author{能源系统优化平台}
\date{\today}

\begin{document}

\maketitle

% 1. 项目概述
\section{项目概述}

\begin{table}[H]
\centering
\begin{tabular}{lc}
\toprule
\textbf{参数} & \textbf{值} \\
\midrule
项目名称 & XXX \\
地理位置 & XXX \\
建筑类型 & XXX \\
建筑面积 & XXX m$^2$ \\
\bottomrule
\end{tabular}
\caption{项目基本信息}
\end{table}

% 2. 负荷分析
\section{负荷分析}

\begin{table}[H]
\centering
\begin{tabular}{lcc}
\toprule
\textbf{负荷类型} & \textbf{年总量 (万kWh)} & \textbf{峰值 (kW)} \\
\midrule
电负荷 & XXX & XXX \\
热负荷 & XXX & XXX \\
冷负荷 & XXX & XXX \\
\bottomrule
\end{tabular}
\caption{项目负荷特征}
\end{table}

\subsection{全年负荷曲线}

\begin{figure}[H]
\centering
\includegraphics[width=0.95\textwidth]{fig_annual_load.pdf}
\caption{全年负荷曲线}
\label{fig:annual_load}
\end{figure}

\subsection{分项负荷曲线}

\begin{figure}[H]
\centering
\includegraphics[width=0.95\textwidth]{fig_three_loads.pdf}
\caption{电/热/冷分项负荷曲线}
\label{fig:three_loads}
\end{figure}

% 3. 优化方案
\section{优化方案}

\subsection{设备选型}

\begin{table}[H]
\centering
\begin{tabular}{lcccc}
\toprule
\textbf{设备类型} & \textbf{装机容量} & \textbf{单位} & \textbf{单价} & \textbf{投资 (万元)} \\
\midrule
光伏板 & XXX & kW & XXX & XXX \\
地源热泵 & XXX & kW & XXX & XXX \\
冷水机组 & XXX & kW & XXX & XXX \\
\midrule
\textbf{合计} & --- & --- & --- & \textbf{XXX} \\
\bottomrule
\end{tabular}
\caption{设备选型方案}
\end{table}

\subsection{典型日运行策略}

\begin{figure}[H]
\centering
\includegraphics[width=0.95\textwidth]{fig_typical_day_operation.pdf}
\caption{典型日电力平衡}
\label{fig:typical_day}
\end{figure}

% 4. 经济性分析
\section{经济性分析}

\begin{table}[H]
\centering
\begin{tabular}{lc}
\toprule
\textbf{指标} & \textbf{值} \\
\midrule
设备总投资 & XXX 万元 \\
年化总成本 & XXX 万元 \\
静态投资回收期 & XXX 年 \\
\bottomrule
\end{tabular}
\caption{经济性指标}
\end{table}

% 5. 碳排放分析
\section{碳排放分析}

\begin{table}[H]
\centering
\begin{tabular}{lc}
\toprule
\textbf{指标} & \textbf{值} \\
\midrule
年碳排放量 & XXX 吨CO$_2$ \\
年减排量 & XXX 吨CO$_2$ \\
减排比例 & XXX\% \\
\bottomrule
\end{tabular}
\caption{碳排放指标}
\end{table}

% 6. 结论
\section{结论与建议}

\subsection{方案优势}
\begin{enumerate}
    \item XXX
    \item XXX
\end{enumerate}

\subsection{风险提示}
\begin{enumerate}
    \item XXX
    \item XXX
\end{enumerate}

% 附录
\appendix
\section{设备参数表}

\begin{table}[H]
\centering
\begin{tabular}{llc}
\toprule
\textbf{设备} & \textbf{参数} & \textbf{值} \\
\midrule
光伏板 & 转换效率 & 0.21 \\
光伏板 & 装机价格 & XXX 元/kW \\
地源热泵 & 供热COP & 6.0 \\
冷水机组 & 制冷COP & 4.5 \\
\bottomrule
\end{tabular}
\caption{设备参数表}
\end{table}

\end{document}
```

---

## 三、Markdown报告模板

```markdown
# 项目名称 能源系统规划报告

**生成时间**: YYYY-MM-DD  
**数据来源**: EnergyPlus仿真

---

## 1. 项目概述

| 参数 | 值 |
|------|-----|
| 项目名称 | XXX |
| 地理位置 | XXX |
| 建筑类型 | XXX |
| 建筑面积 | XXX m² |

---

## 2. 负荷分析

| 负荷类型 | 年总量 (万kWh) | 峰值 (kW) |
|---------|---------------|-----------|
| 电负荷 | XXX | XXX |
| 热负荷 | XXX | XXX |
| 冷负荷 | XXX | XXX |

### 全年负荷曲线

![全年负荷曲线](fig_annual_load.png)

### 分项负荷曲线

![分项负荷曲线](fig_three_loads.png)

---

## 3. 优化方案

### 设备选型

| 设备 | 装机容量 | 单位 | 投资 (万元) |
|------|---------|------|------------|
| 光伏板 | XXX | kW | XXX |
| 地源热泵 | XXX | kW | XXX |
| 冷水机组 | XXX | kW | XXX |
| **合计** | | | **XXX** |

### 典型日运行策略

![典型日运行](fig_typical_day_operation.png)

---

## 4. 经济性分析

| 指标 | 值 |
|------|-----|
| 设备总投资 | XXX 万元 |
| 年化总成本 | XXX 万元 |
| 静态投资回收期 | XXX 年 |

---

## 5. 碳排放分析

| 指标 | 值 |
|------|-----|
| 年碳排放量 | XXX 吨CO₂ |
| 年减排量 | XXX 吨CO₂ |
| 减排比例 | XXX% |

---

## 6. 结论与建议

### 方案优势
1. XXX
2. XXX

### 风险提示
1. XXX
2. XXX

---

**报告完成**
```

---

## 四、报告生成检查清单

生成报告前，确认以下内容：

- [ ] 表格使用三线表格式
- [ ] 表格居中
- [ ] 包含全年负荷曲线图 (fig_annual_load)
- [ ] 包含分项负荷曲线图 (fig_three_loads)
- [ ] 包含典型日运行图 (fig_typical_day_operation)
- [ ] 图表有标题和标签
- [ ] 数值单位正确
- [ ] 结论与建议完整
