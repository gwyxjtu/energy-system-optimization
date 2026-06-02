"""
规划报告生成代码模板

支持生成Markdown和LaTeX格式的能源系统规划报告
"""

from datetime import datetime
from typing import Dict, List, Optional


# 设备单位映射
DEVICE_UNITS = {
    "pv": "kW",
    "sc": "m²",
    "fc": "kW",
    "el": "kW",
    "eb": "kW",
    "hp": "kW",
    "ghp": "kW",
    "gb": "kW",
    "ch": "kW",
    "abc": "kW",
    "hst": "kg",
    "tank": "kg",
    "bs": "kWh",
    "wt": "kW"
}

# 设备中文名称
DEVICE_NAMES = {
    "pv": "光伏板",
    "sc": "太阳能集热器",
    "fc": "燃料电池",
    "el": "电解槽",
    "eb": "电锅炉",
    "hp": "空气源热泵",
    "ghp": "地源热泵",
    "gb": "燃气锅炉",
    "ch": "冷水机组",
    "abc": "吸收式制冷机",
    "hst": "储氢罐",
    "tank": "蓄水箱",
    "bs": "蓄电池",
    "wt": "风电"
}


class ReportGenerator:
    """规划报告生成器"""
    
    def __init__(self, project_data: dict):
        """
        初始化报告生成器
        
        参数:
            project_data: 项目完整数据，包含:
                - meta: 项目元信息
                - description: 需求描述
                - parameters: 优化参数
                - opt_result: 优化结果
        """
        self.meta = project_data.get("meta", {})
        self.description = project_data.get("description", {})
        self.parameters = project_data.get("parameters", {})
        self.opt_result = project_data.get("opt_result", {})
        
        # 计算经济指标
        self.economic_indicators = self._calculate_economic_indicators()
        # 计算碳排放指标
        self.carbon_indicators = self._calculate_carbon_emissions()
    
    def generate_markdown(self) -> str:
        """生成Markdown格式报告"""
        report = []
        
        # 标题
        name = self.meta.get("name", "能源系统")
        report.append(f"# {name} 能源系统规划报告\n")
        report.append(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        report.append(f"**项目编号**: {self.meta.get('project_id', 'N/A')}\n")
        report.append("---\n")
        
        # 1. 项目概述
        report.append("## 1. 项目概述\n")
        report.append("### 1.1 地理位置\n")
        report.append(f"- **省份**: {self._get_location()}")
        report.append(f"- **建筑类型**: {self._get_building_type()}")
        report.append(f"- **建筑面积**: {self.description.get('建筑面积', '未知')} m²\n")
        
        # 2. 需求分析
        report.append("## 2. 需求分析\n")
        report.append("### 2.1 负荷特征\n")
        report.append("| 负荷类型 | 峰值 (kW) |")
        report.append("|---------|-----------|")
        report.append(f"| 电负荷 | {self.description.get('电负荷峰值', '未知')} |")
        report.append(f"| 热负荷 | {self.description.get('热负荷峰值', '未知')} |")
        report.append(f"| 冷负荷 | {self.description.get('冷负荷峰值', '未知')} |\n")
        
        report.append("### 2.2 设备需求\n")
        devices = self._get_selected_devices()
        if devices:
            for category, device_list in devices.items():
                if device_list:
                    report.append(f"**{category}**: {', '.join(device_list)}\n")
        
        # 3. 优化方案
        report.append("## 3. 优化方案\n")
        report.append("### 3.1 设备选型\n")
        report.append("| 设备类型 | 装机容量 | 单位 |")
        report.append("|---------|---------|------|")
        
        for key, value in self.opt_result.items():
            if key.endswith("_inst") and value > 0:
                device_prefix = key.replace("_inst", "")
                device_name = DEVICE_NAMES.get(device_prefix, device_prefix)
                unit = DEVICE_UNITS.get(device_prefix, "-")
                report.append(f"| {device_name} | {value:.2f} | {unit} |")
        
        report.append("")
        
        # 4. 经济性分析
        report.append("## 4. 经济性分析\n")
        report.append("### 4.1 投资成本\n")
        
        total_investment = self.economic_indicators.get("total_investment", 0)
        report.append(f"**设备总投资**: {total_investment:,.2f} 元\n")
        
        report.append("### 4.2 运行成本\n")
        annual_opex = self.opt_result.get("obj", 0)
        report.append(f"**年化总成本**: {annual_opex:,.2f} 元\n")
        
        report.append("### 4.3 投资回报\n")
        payback = self.economic_indicators.get("payback_period", 0)
        report.append(f"- **静态投资回收期**: {payback:.1f} 年\n")
        
        # 5. 碳排放分析
        report.append("## 5. 碳排放分析\n")
        
        annual_emission = self.carbon_indicators.get("annual_emission", 0)
        reduction = self.carbon_indicators.get("reduction", 0)
        reduction_ratio = self.carbon_indicators.get("reduction_ratio", 0)
        
        report.append(f"- **年碳排放量**: {annual_emission:.2f} 吨CO₂")
        report.append(f"- **年减排量**: {reduction:.2f} 吨CO₂")
        report.append(f"- **减排比例**: {reduction_ratio:.1f}%\n")
        
        # 6. 结论与建议
        report.append("## 6. 结论与建议\n")
        report.append("### 6.1 方案优势\n")
        report.append(f"1. 投资回收期{payback:.1f}年，具有良好的经济性")
        report.append(f"2. 年减排{reduction:.0f}吨CO₂，环保效益显著")
        report.append("3. 多能互补，保障供能稳定\n")
        
        report.append("### 6.2 风险提示\n")
        report.append("1. 电价、氢价波动可能影响经济性")
        report.append("2. 设备老化、效率衰减需关注")
        report.append("3. 政策变化可能影响项目收益\n")
        
        return "\n".join(report)
    
    def generate_latex(self) -> str:
        """生成LaTeX格式报告"""
        latex = []
        
        # 文档类和包
        latex.append("\\documentclass[12pt,a4paper]{article}")
        latex.append("\\usepackage[UTF8]{ctex}")
        latex.append("\\usepackage{booktabs}")
        latex.append("\\usepackage{longtable}")
        latex.append("\\usepackage{graphicx}")
        latex.append("\\usepackage{amsmath}")
        latex.append("\\usepackage{geometry}")
        latex.append("\\geometry{left=2.5cm,right=2.5cm,top=2.5cm,bottom=2.5cm}")
        latex.append("")
        
        # 标题
        name = self.meta.get("name", "能源系统")
        latex.append("\\title{" + name + " 能源系统规划报告}")
        latex.append("\\author{能源系统优化平台}")
        latex.append("\\date{\\today}")
        latex.append("")
        latex.append("\\begin{document}")
        latex.append("\\maketitle")
        latex.append("\\tableofcontents")
        latex.append("\\newpage")
        latex.append("")
        
        # 1. 项目概述
        latex.append("\\section{项目概述}")
        latex.append("")
        latex.append("\\subsection{地理位置}")
        latex.append("")
        latex.append("\\begin{table}[h]")
        latex.append("\\centering")
        latex.append("\\begin{tabular}{ll}")
        latex.append("\\toprule")
        latex.append("参数 & 值 \\\\")
        latex.append("\\midrule")
        latex.append("省份 & " + self._get_location() + " \\\\")
        latex.append("建筑类型 & " + self._get_building_type() + " \\\\")
        latex.append("建筑面积 & " + str(self.description.get('建筑面积', '未知')) + " m² \\\\")
        latex.append("\\bottomrule")
        latex.append("\\end{tabular}")
        latex.append("\\caption{地理位置信息}")
        latex.append("\\end{table}")
        latex.append("")
        
        # 2. 需求分析
        latex.append("\\section{需求分析}")
        latex.append("")
        latex.append("\\subsection{负荷特征}")
        latex.append("")
        latex.append("\\begin{table}[h]")
        latex.append("\\centering")
        latex.append("\\begin{tabular}{lc}")
        latex.append("\\toprule")
        latex.append("负荷类型 & 峰值 (kW) \\\\")
        latex.append("\\midrule")
        latex.append("电负荷 & " + str(self.description.get('电负荷峰值', '未知')) + " \\\\")
        latex.append("热负荷 & " + str(self.description.get('热负荷峰值', '未知')) + " \\\\")
        latex.append("冷负荷 & " + str(self.description.get('冷负荷峰值', '未知')) + " \\\\")
        latex.append("\\bottomrule")
        latex.append("\\end{tabular}")
        latex.append("\\caption{负荷特征}")
        latex.append("\\end{table}")
        latex.append("")
        
        # 3. 优化方案
        latex.append("\\section{优化方案}")
        latex.append("")
        latex.append("\\subsection{设备选型}")
        latex.append("")
        latex.append("\\begin{table}[h]")
        latex.append("\\centering")
        latex.append("\\begin{tabular}{llc}")
        latex.append("\\toprule")
        latex.append("设备类型 & 装机容量 & 单位 \\\\")
        latex.append("\\midrule")
        
        for key, value in self.opt_result.items():
            if key.endswith("_inst") and value > 0:
                device_prefix = key.replace("_inst", "")
                device_name = DEVICE_NAMES.get(device_prefix, device_prefix)
                unit = DEVICE_UNITS.get(device_prefix, "-")
                latex.append(f"{device_name} & {value:.2f} & {unit} \\\\")
        
        latex.append("\\bottomrule")
        latex.append("\\end{tabular}")
        latex.append("\\caption{设备选型方案}")
        latex.append("\\end{table}")
        latex.append("")
        
        # 4. 经济性分析
        latex.append("\\section{经济性分析}")
        latex.append("")
        
        total_investment = self.economic_indicators.get("total_investment", 0)
        annual_opex = self.opt_result.get("obj", 0)
        payback = self.economic_indicators.get("payback_period", 0)
        
        latex.append("\\begin{table}[h]")
        latex.append("\\centering")
        latex.append("\\begin{tabular}{lc}")
        latex.append("\\toprule")
        latex.append("指标 & 值 \\\\")
        latex.append("\\midrule")
        latex.append(f"设备总投资 & {total_investment:,.2f} 元 \\\\")
        latex.append(f"年化总成本 & {annual_opex:,.2f} 元 \\\\")
        latex.append(f"静态投资回收期 & {payback:.1f} 年 \\\\")
        latex.append("\\bottomrule")
        latex.append("\\end{tabular}")
        latex.append("\\caption{经济性指标}")
        latex.append("\\end{table}")
        latex.append("")
        
        # 5. 碳排放分析
        latex.append("\\section{碳排放分析}")
        latex.append("")
        
        annual_emission = self.carbon_indicators.get("annual_emission", 0)
        reduction = self.carbon_indicators.get("reduction", 0)
        reduction_ratio = self.carbon_indicators.get("reduction_ratio", 0)
        
        latex.append("\\begin{table}[h]")
        latex.append("\\centering")
        latex.append("\\begin{tabular}{lcc}")
        latex.append("\\toprule")
        latex.append("指标 & 值 & 单位 \\\\")
        latex.append("\\midrule")
        latex.append(f"年碳排放量 & {annual_emission:.2f} & 吨CO$_2$ \\\\")
        latex.append(f"年减排量 & {reduction:.2f} & 吨CO$_2$ \\\\")
        latex.append(f"减排比例 & {reduction_ratio:.1f} & \\% \\\\")
        latex.append("\\bottomrule")
        latex.append("\\end{tabular}")
        latex.append("\\caption{碳排放指标}")
        latex.append("\\end{table}")
        latex.append("")
        
        # 结论
        latex.append("\\section{结论与建议}")
        latex.append("")
        latex.append("\\begin{enumerate}")
        latex.append(f"    \\item 投资回收期{payback:.1f}年，具有良好的经济性")
        latex.append(f"    \\item 年减排{reduction:.0f}吨CO$_2$，环保效益显著")
        latex.append("    \\item 多能互补，保障供能稳定")
        latex.append("\\end{enumerate}")
        latex.append("")
        
        latex.append("\\end{document}")
        
        return "\n".join(latex)
    
    # ===== 内部方法 =====
    
    def _get_location(self) -> str:
        """获取地理位置"""
        loc = self.description.get("地理位置", [])
        if isinstance(loc, list):
            return ", ".join(loc) if loc else "未知"
        return str(loc) if loc else "未知"
    
    def _get_building_type(self) -> str:
        """获取建筑类型"""
        btype = self.description.get("建筑类型", [])
        if isinstance(btype, list):
            return ", ".join(btype) if btype else "未知"
        return str(btype) if btype else "未知"
    
    def _get_selected_devices(self) -> Dict[str, List[str]]:
        """获取用户选择的设备"""
        return {
            "可再生能源设备": self.description.get("可再生能源设备需求", []),
            "供热设备": self.description.get("供热设备需求", []),
            "供冷设备": self.description.get("供冷设备需求", []),
            "储能设备": self.description.get("储能设备需求", [])
        }
    
    def _calculate_economic_indicators(self) -> dict:
        """计算经济指标"""
        # 设备单价
        device_costs = {
            "pv": 700, "sc": 800, "fc": 8000, "el": 2240,
            "eb": 500, "hp": 3000, "ghp": 6000, "gb": 500,
            "ch": 3000, "abc": 3000, "hst": 3000, "tank": 5,
            "bs": 1500, "wt": 5000
        }
        
        # 计算总投资
        total_investment = 0
        for key, capacity in self.opt_result.items():
            if key.endswith("_inst") and capacity > 0:
                device_prefix = key.replace("_inst", "")
                cost = device_costs.get(device_prefix, 0)
                total_investment += cost * capacity
        
        # 年运行成本
        annual_opex = self.opt_result.get("obj", 0)
        
        # 静态投资回收期
        payback_period = total_investment / annual_opex if annual_opex > 0 else float('inf')
        
        return {
            "total_investment": total_investment,
            "annual_opex": annual_opex,
            "payback_period": payback_period
        }
    
    def _calculate_carbon_emissions(self) -> dict:
        """计算碳排放指标"""
        # 碳排放因子
        carbon = self.parameters.get("carbon", {})
        alpha_e = carbon.get("alpha_e", 0.5839)  # 电网排放因子 kg/kWh
        
        # 购电量（如果有）
        p_pur = self.opt_result.get("p_pur", [])
        total_purchase = sum(p_pur) if isinstance(p_pur, list) else 0
        
        # 购电排放
        electricity_emission = total_purchase * alpha_e / 1000  # 吨
        
        # 传统系统排放（假设为1.5倍）
        traditional_emission = electricity_emission * 1.5
        
        # 减排量
        reduction = traditional_emission - electricity_emission
        reduction_ratio = (reduction / traditional_emission * 100) if traditional_emission > 0 else 0
        
        return {
            "annual_emission": electricity_emission,
            "traditional_emission": traditional_emission,
            "reduction": reduction,
            "reduction_ratio": reduction_ratio
        }


# ===== 使用示例 =====

if __name__ == "__main__":
    # 示例项目数据
    project_data = {
        "meta": {
            "project_id": "test_20260601",
            "name": "陕西酒店能源规划"
        },
        "description": {
            "地理位置": ["陕西省"],
            "建筑类型": ["酒店"],
            "建筑面积": 12000,
            "电负荷峰值": 300,
            "热负荷峰值": 4000,
            "冷负荷峰值": 2000,
            "可再生能源设备需求": ["光伏板"],
            "供热设备需求": ["地源热泵"],
            "供冷设备需求": ["地源热泵"]
        },
        "parameters": {
            "carbon": {"alpha_e": 0.5839}
        },
        "opt_result": {
            "pv_inst": 5000.0,
            "ghp_inst": 800.0,
            "tank_inst": 5000.0,
            "obj": 500000.0,
            "p_pur": [100] * 8760
        }
    }
    
    # 生成报告
    generator = ReportGenerator(project_data)
    
    # Markdown报告
    md_report = generator.generate_markdown()
    with open("report.md", "w", encoding="utf-8") as f:
        f.write(md_report)
    print("Markdown报告已生成: report.md")
    
    # LaTeX报告
    tex_report = generator.generate_latex()
    with open("report.tex", "w", encoding="utf-8") as f:
        f.write(tex_report)
    print("LaTeX报告已生成: report.tex")
