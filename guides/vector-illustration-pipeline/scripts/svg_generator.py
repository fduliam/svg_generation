#!/usr/bin/env python3
"""
SVG 生成器：根据书稿内容和框架类型生成矢量图。
支持：流程框架、发散框架、嵌套框架、混合框架。
"""

import json
import re
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass
from enum import Enum


class FrameworkType(Enum):
    """框架类型枚举"""
    LINEAR = "linear"          # 流程框架（线性）
    RADIAL = "radial"          # 发散框架（放射状）
    HIERARCHICAL = "hierarchical"  # 嵌套框架（分层）
    HYBRID = "hybrid"          # 混合框架


@dataclass
class ContentNode:
    """内容节点"""
    title: str
    description: str
    icon_hint: Optional[str] = None
    level: int = 0
    children: List['ContentNode'] = None
    
    def __post_init__(self):
        if self.children is None:
            self.children = []


class ContentAnalyzer:
    """书稿内容分析器"""
    
    def __init__(self, manuscript: str):
        self.manuscript = manuscript
        self.nodes: List[ContentNode] = []
        self.framework_type = FrameworkType.LINEAR
        
    def analyze(self) -> List[ContentNode]:
        """分析书稿内容，提取节点和逻辑结构"""
        
        # 去除前导空白
        text = self.manuscript.strip()
        
        # 检测框架类型
        self.framework_type = self._detect_framework_type(text)
        
        # 提取主要内容块
        lines = text.split('\n')
        current_node = None
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # 检测标题（以数字开头或 ###）
            if re.match(r'^(\d+\.|###)', line):
                if current_node:
                    self.nodes.append(current_node)
                
                # 清理标题
                title = re.sub(r'^(\d+\.|###)\s*', '', line)
                current_node = ContentNode(
                    title=title,
                    description="",
                    icon_hint=self._suggest_icon(title)
                )
            elif current_node:
                # 添加到描述
                if current_node.description:
                    current_node.description += " " + line
                else:
                    current_node.description = line
        
        # 添加最后一个节点
        if current_node:
            self.nodes.append(current_node)
        
        # 如果没有检测到结构，将整个文本作为一个节点
        if not self.nodes:
            self.nodes = [ContentNode(
                title="主题",
                description=text,
                icon_hint=self._suggest_icon(text)
            )]
        
        return self.nodes
    
    def _detect_framework_type(self, text: str) -> FrameworkType:
        """检测最优框架类型"""
        
        # 关键词匹配
        radial_keywords = ['多维度', '分支', '包括', '分为', '方面', '维度']
        hierarchical_keywords = ['阶层', '分层', '上下游', '父', '子', '内部']
        linear_keywords = ['阶段', '步骤', '流程', '首先', '其次', '最后', '→']
        
        text_lower = text.lower()
        
        radial_score = sum(text_lower.count(kw) for kw in radial_keywords)
        hierarchical_score = sum(text_lower.count(kw) for kw in hierarchical_keywords)
        linear_score = sum(text_lower.count(kw) for kw in linear_keywords)
        
        # 检测分支符号（箭头、连接词）
        if '->' in text or '→' in text or '|' in text:
            linear_score += 2
        
        if radial_score > hierarchical_score and radial_score > linear_score:
            return FrameworkType.RADIAL
        elif hierarchical_score > linear_score:
            return FrameworkType.HIERARCHICAL
        else:
            return FrameworkType.LINEAR
    
    def _suggest_icon(self, text: str) -> str:
        """根据文本内容建议图标"""
        
        text_lower = text.lower()
        
        icon_map = {
            'alert|告警|警告': 'bell_alert',
            'user|用户|人': 'user_group',
            'robot|机器人|ai|智能': 'robot_face',
            'check|验证|成功': 'checkmark_circle',
            'flow|流程|过程': 'bidirectional_arrows',
            'data|数据|列表': 'data_list_card',
            'doc|文档|报告': 'document_report',
            'search|查询|检索': 'search_icon',
            'network|网络|图谱|关联': 'knowledge_graph',
            'loop|循环|闭环': 'closed_loop_automation',
            'execute|执行|处置': 'lightning_circle',
        }
        
        for keywords, icon in icon_map.items():
            for kw in keywords.split('|'):
                if kw in text_lower:
                    return icon
        
        return 'robot_face'  # 默认图标


class SVGFrameworkBuilder:
    """SVG 框架生成器"""
    
    COLORS = {
        'primary': '#1565C0',
        'success': '#43A047',
        'warning': '#EF6C00',
        'gray': '#90A4AE',
        'background': '#F7F8FA',
    }
    
    PADDING = 20
    NODE_WIDTH = 140
    NODE_HEIGHT = 80
    NODE_SPACING = 60
    
    def __init__(self, nodes: List[ContentNode], framework_type: FrameworkType):
        self.nodes = nodes
        self.framework_type = framework_type
        self.width = 800
        self.height = 600
        self.svg_content = []
    
    def build(self) -> str:
        """生成完整的 SVG 框架"""
        
        # 计算布局
        self._calculate_layout()
        
        # 开始 SVG
        self.svg_content.append(f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}" 
     font-family="'Microsoft YaHei', 'PingFang SC', sans-serif">
  <defs>
    <filter id="shadow" x="-2%" y="-2%" width="104%" height="104%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.1"/>
    </filter>
    <marker id="arrowhead" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto">
      <polygon points="0,0 10,5 0,10" fill="{self.COLORS['primary']}"/>
    </marker>
  </defs>
  
  <!-- 背景 -->
  <rect width="{self.width}" height="{self.height}" fill="{self.COLORS['background']}"/>
  
  <!-- 标题 -->
  <text x="{self.width/2}" y="30" text-anchor="middle" font-size="20" font-weight="bold" fill="#222">
    {self.nodes[0].title if self.nodes else '矢量框架'}
  </text>
''')
        
        # 根据框架类型绘制
        if self.framework_type == FrameworkType.LINEAR:
            self._draw_linear()
        elif self.framework_type == FrameworkType.RADIAL:
            self._draw_radial()
        elif self.framework_type == FrameworkType.HIERARCHICAL:
            self._draw_hierarchical()
        else:
            self._draw_linear()  # 默认使用线性
        
        # 结束 SVG
        self.svg_content.append('</svg>')
        
        return '\n'.join(self.svg_content)
    
    def _calculate_layout(self):
        """计算画布尺寸"""
        
        node_count = len(self.nodes)
        
        if self.framework_type == FrameworkType.LINEAR:
            # 水平排列
            self.width = min(1400, 100 + node_count * (self.NODE_WIDTH + self.NODE_SPACING))
            self.height = 300
        elif self.framework_type == FrameworkType.RADIAL:
            # 圆形排列
            self.width = 800
            self.height = 800
        elif self.framework_type == FrameworkType.HIERARCHICAL:
            # 树形排列
            self.width = 1000
            self.height = max(600, node_count * 150)
    
    def _draw_linear(self):
        """绘制线性流程框架"""
        
        node_count = len(self.nodes)
        start_x = 60
        start_y = 150
        
        positions = []
        
        # 绘制节点和连线
        for i, node in enumerate(self.nodes):
            x = start_x + i * (self.NODE_WIDTH + self.NODE_SPACING)
            y = start_y
            positions.append((x, y))
            
            # 连线到下一个节点
            if i < node_count - 1:
                next_x = x + self.NODE_WIDTH + self.NODE_SPACING
                self.svg_content.append(f'''  <!-- 连线 {i} -->
  <line x1="{x + self.NODE_WIDTH}" y1="{y + self.NODE_HEIGHT/2}" 
        x2="{next_x}" y2="{y + self.NODE_HEIGHT/2}" 
        stroke="{self.COLORS['primary']}" stroke-width="2" marker-end="url(#arrowhead)"/>
''')
            
            # 节点卡片
            self._draw_node_card(x, y, node)
    
    def _draw_radial(self):
        """绘制发散框架"""
        
        import math
        
        center_x = self.width / 2
        center_y = self.height / 2
        
        # 中心节点
        if self.nodes:
            self._draw_node_card(center_x - self.NODE_WIDTH/2, center_y - self.NODE_HEIGHT/2, self.nodes[0])
        
        # 周围节点
        node_count = len(self.nodes) - 1
        if node_count > 0:
            radius = 200
            
            for i in range(node_count):
                angle = 2 * math.pi * i / node_count
                x = center_x + radius * math.cos(angle) - self.NODE_WIDTH/2
                y = center_y + radius * math.sin(angle) - self.NODE_HEIGHT/2
                
                # 连线
                self.svg_content.append(f'''  <!-- 辐射线 {i} -->
  <line x1="{center_x}" y1="{center_y}" 
        x2="{x + self.NODE_WIDTH/2}" y2="{y + self.NODE_HEIGHT/2}" 
        stroke="{self.COLORS['gray']}" stroke-width="1.5" opacity="0.6"/>
''')
                
                self._draw_node_card(x, y, self.nodes[i + 1])
    
    def _draw_hierarchical(self):
        """绘制嵌套框架（暂用线性替代）"""
        self._draw_linear()
    
    def _draw_node_card(self, x: float, y: float, node: ContentNode):
        """绘制单个节点卡片"""
        
        self.svg_content.append(f'''  <!-- 节点: {node.title} -->
  <g>
    <!-- 背景卡片 -->
    <rect x="{x}" y="{y}" width="{self.NODE_WIDTH}" height="{self.NODE_HEIGHT}" 
          rx="8" fill="white" stroke="{self.COLORS['primary']}" stroke-width="2" filter="url(#shadow)"/>
    
    <!-- 标题 -->
    <text x="{x + self.NODE_WIDTH/2}" y="{y + 25}" text-anchor="middle" 
          font-size="12" font-weight="bold" fill="#222">
      {node.title[:10]}
    </text>
    
    <!-- 描述 -->
    <text x="{x + self.NODE_WIDTH/2}" y="{y + 50}" text-anchor="middle" 
          font-size="9" fill="#666">
      {(node.description or '')[:15]}
    </text>
  </g>
''')


def generate_framework_svg(manuscript: str) -> Tuple[str, str]:
    """
    主函数：从书稿生成 SVG 框架
    
    返回：(svg_content, framework_type)
    """
    
    # 分析内容
    analyzer = ContentAnalyzer(manuscript)
    nodes = analyzer.analyze()
    framework_type = analyzer.framework_type
    
    # 生成 SVG
    builder = SVGFrameworkBuilder(nodes, framework_type)
    svg_content = builder.build()
    
    return svg_content, framework_type.value


if __name__ == '__main__':
    # 测试
    test_manuscript = """
    1. 智能分级与影响分析
    根据告警内容和系统状态判断紧急程度
    
    2. 关联分析与根因定位
    查询知识图谱和依赖关系
    
    3. 诊断与自动化处置
    触发标准操作流程
    
    4. 人机协作与反馈
    提供诊断建议和用户交互
    """
    
    svg, fw_type = generate_framework_svg(test_manuscript)
    print(f"框架类型: {fw_type}")
    print(svg)
