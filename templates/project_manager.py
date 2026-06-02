"""
项目管理代码模板

提供能源系统优化项目的文件管理和存储功能
"""

import json
import re
import shutil
import uuid
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional


class ProjectManager:
    """项目管理器"""
    
    def __init__(self, base_path: str = "./projects"):
        """
        初始化项目管理器
        
        参数:
            base_path: 项目存储根目录
        """
        self.base_path = Path(base_path)
        self.base_path.mkdir(parents=True, exist_ok=True)
    
    def create_project(self, name: str, description: dict, input_mode: str = "auto") -> dict:
        """
        创建新项目
        
        参数:
            name: 项目名称
            description: 需求描述
            input_mode: 输入模式 ("structured", "text", "auto")
        
        返回:
            meta: 项目元信息
        """
        project_id = self._generate_project_id(name)
        project_dir = self.base_path / project_id
        project_dir.mkdir(parents=True, exist_ok=True)
        
        # 自动检测输入模式
        if input_mode == "auto":
            input_mode = self._detect_input_mode(description)
        
        # 创建meta
        now = datetime.now().isoformat()
        meta = {
            "project_id": project_id,
            "name": name,
            "created_at": now,
            "updated_at": now,
            "input_mode": input_mode,
            "status": "created",
            "summary": self._make_summary(description, input_mode),
            "stages_completed": ["input"]
        }
        
        # 写入文件
        self._write_json(project_dir / "meta.json", meta)
        self._write_json(project_dir / "description.json", description)
        
        # 纯文本模式额外保存原始文本
        if input_mode == "text":
            text = description.get("text_description", "")
            self._write_text(project_dir / "user_text_input.md", text)
        
        return meta
    
    def save_stage_result(self, project_id: str, stage: str, data: dict) -> bool:
        """
        保存某个阶段的结果
        
        参数:
            project_id: 项目ID
            stage: 阶段名称
            data: 阶段数据
        """
        project_dir = self.base_path / project_id
        
        if not project_dir.exists():
            return False
        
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
        
        if filename.endswith(('.py', '.md', '.tex')):
            self._write_text(file_path, content)
        else:
            self._write_json(file_path, content)
        
        # 更新meta
        self._update_meta(project_id, {
            "updated_at": datetime.now().isoformat(),
            "status": "in_progress"
        })
        
        # 更新stages_completed
        meta = self._read_json(project_dir / "meta.json")
        if stage not in meta.get("stages_completed", []):
            meta.setdefault("stages_completed", []).append(stage)
            self._write_json(project_dir / "meta.json", meta)
        
        return True
    
    def load_project(self, project_id: str) -> Optional[dict]:
        """
        加载项目全部内容
        """
        project_dir = self.base_path / project_id
        
        if not project_dir.exists():
            return None
        
        return {
            "meta": self._read_json(project_dir / "meta.json"),
            "description": self._read_json(project_dir / "description.json"),
            "text_input": self._read_text(project_dir / "user_text_input.md"),
            "json_description": self._read_json(project_dir / "json_description.json"),
            "parameters": self._read_json(project_dir / "parameters.json"),
            "code": self._read_text(project_dir / "code.py"),
            "period_data_code": self._read_text(project_dir / "period_data_code.py"),
            "opt_result": self._read_json(project_dir / "opt_res/planning_result.json"),
            "report_md": self._read_text(project_dir / "report/report.md"),
            "report_tex": self._read_text(project_dir / "report/report.tex")
        }
    
    def list_projects(self, limit: int = 50) -> List[dict]:
        """
        列出所有项目，按更新时间倒序
        """
        projects = []
        
        for project_dir in self.base_path.iterdir():
            if not project_dir.is_dir():
                continue
            
            meta_path = project_dir / "meta.json"
            if not meta_path.exists():
                continue
            
            meta = self._read_json(meta_path)
            if meta:
                meta["path"] = str(project_dir)
                projects.append(meta)
        
        # 按更新时间排序
        projects.sort(key=lambda x: x.get("updated_at", ""), reverse=True)
        
        return projects[:limit]
    
    def delete_project(self, project_id: str) -> bool:
        """删除项目"""
        project_dir = self.base_path / project_id
        
        if project_dir.exists():
            shutil.rmtree(project_dir)
            return True
        
        return False
    
    def update_meta(self, project_id: str, updates: dict) -> bool:
        """更新项目meta"""
        project_dir = self.base_path / project_id
        meta_path = project_dir / "meta.json"
        
        if not meta_path.exists():
            return False
        
        meta = self._read_json(meta_path)
        meta.update(updates)
        self._write_json(meta_path, meta)
        
        return True
    
    # ===== 内部方法 =====
    
    def _generate_project_id(self, name: str) -> str:
        """生成项目ID"""
        slug = self._slugify(name)[:40]
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        short_uuid = uuid.uuid4().hex[:6]
        return f"{slug}_{timestamp}_{short_uuid}"
    
    def _slugify(self, name: str) -> str:
        """将名称转为安全的文件夹名"""
        if not name:
            return "project"
        name = name.strip()
        name = re.sub(r'[\\/:*?"<>|]+', '', name)
        name = re.sub(r'\s+', '_', name)
        return name[:40] or "project"
    
    def _detect_input_mode(self, description: dict) -> str:
        """自动检测输入模式"""
        structural_keys = [k for k in description.keys() 
                          if k not in {"text_description", "supplementary_params"}]
        text_val = (description.get("text_description") or "").strip()
        
        if text_val and not structural_keys:
            return "text"
        
        return "structured"
    
    def _make_summary(self, description: dict, input_mode: str) -> str:
        """生成项目摘要"""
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
    
    def _write_json(self, path: Path, data: Any) -> None:
        """写入JSON文件"""
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def _read_json(self, path: Path) -> Any:
        """读取JSON文件"""
        if not path.exists():
            return None
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return None
    
    def _write_text(self, path: Path, content: str) -> None:
        """写入文本文件"""
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
    
    def _read_text(self, path: Path) -> str:
        """读取文本文件"""
        if not path.exists():
            return ""
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    
    def _update_meta(self, project_id: str, updates: dict) -> None:
        """更新meta"""
        project_dir = self.base_path / project_id
        meta_path = project_dir / "meta.json"
        
        if meta_path.exists():
            meta = self._read_json(meta_path)
            meta.update(updates)
            self._write_json(meta_path, meta)


# ===== 使用示例 =====

if __name__ == "__main__":
    # 初始化项目管理器
    pm = ProjectManager("./my_projects")
    
    # 创建项目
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
    
    meta = pm.create_project("陕西酒店能源规划", description)
    print(f"创建项目: {meta['project_id']}")
    
    # 保存阶段结果
    project_id = meta["project_id"]
    
    pm.save_stage_result(project_id, "json", {
        "背景知识": "...",
        "约束条件": ["..."],
        "目标函数": "..."
    })
    
    pm.save_stage_result(project_id, "parameters", {
        "load": {"province": "Shaanxi", "building_type": "Hotel"},
        "device": {"pv": {"pv_max": 10000}}
    })
    
    pm.save_stage_result(project_id, "code", {
        "code": "import gurobipy as gp\n..."
    })
    
    # 列出项目
    projects = pm.list_projects()
    for p in projects:
        print(f"{p['name']} - {p['summary']}")
    
    # 加载项目
    project = pm.load_project(project_id)
    print(f"加载项目: {project['meta']['name']}")
