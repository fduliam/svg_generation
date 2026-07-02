#!/usr/bin/env python3
"""
矢量元素库管理：美观元素的生成和应用。
"""

import os
import json
from typing import Dict, List, Optional
import random


class ElementLibrary:
    """矢量元素库"""
    
    # 元素模板集合（SVG 片段）
    ELEMENTS = {
        'bell_alert': {
            'name': '告警铃铛',
            'category': 'icon',
            'svg': '''<g>
  <circle cx="25" cy="25" r="20" fill="none" stroke="#90A4AE" stroke-width="2"/>
  <path d="M18,20 C18,12 22,8 25,8 C28,8 32,12 32,20 L32,28 L18,28 Z" 
        fill="none" stroke="#546E7A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <line x1="18" y1="28" x2="32" y2="28" stroke="#546E7A" stroke-width="2" stroke-linecap="round"/>
  <circle cx="33" cy="12" r="5" fill="#E53935"/>
  <text x="33" y="15" text-anchor="middle" font-size="6" fill="white" font-weight="bold">!</text>
</g>''',
            'width': 50,
            'height': 50,
        },
        'robot_face': {
            'name': '机器人头像',
            'category': 'character',
            'svg': '''<g>
  <circle cx="25" cy="25" r="18" fill="#E3F2FD" stroke="#1565C0" stroke-width="1.5"/>
  <rect x="17" y="20" width="16" height="10" rx="2" fill="#1565C0"/>
  <circle cx="21" cy="24" r="1.5" fill="white"/>
  <circle cx="29" cy="24" r="1.5" fill="white"/>
  <rect x="23" y="28" width="4" height="1.5" rx="0.75" fill="white"/>
  <line x1="25" y1="5" x2="25" y2="10" stroke="#1565C0" stroke-width="1" stroke-linecap="round"/>
  <circle cx="25" cy="4" r="1.5" fill="#1565C0"/>
</g>''',
            'width': 50,
            'height': 50,
        },
        'knowledge_graph': {
            'name': '知识图谱',
            'category': 'diagram',
            'svg': '''<g>
  <line x1="22" y1="18" x2="38" y2="8" stroke="#1565C0" stroke-width="1.2" opacity="0.6"/>
  <line x1="22" y1="18" x2="12" y2="30" stroke="#1565C0" stroke-width="1.2" opacity="0.6"/>
  <line x1="22" y1="18" x2="38" y2="30" stroke="#1565C0" stroke-width="1.2" opacity="0.6"/>
  <circle cx="22" cy="18" r="4" fill="#1565C0"/>
  <circle cx="38" cy="8" r="3" fill="#43A047"/>
  <circle cx="12" cy="30" r="3" fill="#43A047"/>
  <circle cx="38" cy="30" r="4" fill="#1565C0"/>
</g>''',
            'width': 50,
            'height': 40,
        },
        'checkmark_circle': {
            'name': '成功勾选',
            'category': 'status',
            'svg': '''<g>
  <circle cx="25" cy="25" r="18" fill="#E8F5E9" stroke="#43A047" stroke-width="1.8"/>
  <path d="M16,25 L22,31 L35,18" fill="none" stroke="#43A047" stroke-width="2.5" 
        stroke-linecap="round" stroke-linejoin="round"/>
</g>''',
            'width': 50,
            'height': 50,
        },
        'lightning_circle': {
            'name': '闪电执行',
            'category': 'status',
            'svg': '''<g>
  <circle cx="25" cy="25" r="18" fill="#FFF3E0" stroke="#EF6C00" stroke-width="1.8"/>
  <path d="M21,14 L26,14 L23,22 L31,22 L18,35 L22,26 L14,26 Z" fill="#EF6C00"/>
</g>''',
            'width': 50,
            'height': 50,
        },
        'user_group': {
            'name': '用户群组',
            'category': 'character',
            'svg': '''<g>
  <circle cx="14" cy="10" r="8" fill="#1565C0"/>
  <circle cx="14" cy="5" r="4" fill="#E3F2FD"/>
  <ellipse cx="14" cy="16" rx="6" ry="3" fill="#E3F2FD"/>
  <circle cx="36" cy="14" r="7" fill="#64B5F6"/>
  <circle cx="36" cy="10" r="3.5" fill="#E3F2FD"/>
  <ellipse cx="36" cy="19" rx="5" ry="2.5" fill="#E3F2FD"/>
</g>''',
            'width': 50,
            'height': 35,
        },
        'document_report': {
            'name': '文档报告',
            'category': 'document',
            'svg': '''<g>
  <rect x="5" y="5" width="40" height="50" rx="3" fill="#FAFAFA" stroke="#BDBDBD" stroke-width="1"/>
  <rect x="10" y="12" width="30" height="3" rx="1" fill="#BDBDBD"/>
  <rect x="10" y="18" width="30" height="3" rx="1" fill="#BDBDBD"/>
  <rect x="10" y="24" width="20" height="3" rx="1" fill="#BDBDBD"/>
  <rect x="10" y="30" width="30" height="3" rx="1" fill="#E0E0E0"/>
  <rect x="10" y="36" width="16" height="3" rx="1" fill="#E0E0E0"/>
  <rect x="10" y="42" width="24" height="3" rx="1" fill="#E0E0E0"/>
</g>''',
            'width': 50,
            'height': 60,
        },
        'search_icon': {
            'name': '搜索检索',
            'category': 'icon',
            'svg': '''<g>
  <circle cx="20" cy="20" r="14" fill="#E3F2FD" stroke="#1565C0" stroke-width="1.2"/>
  <circle cx="17" cy="18" r="7" fill="none" stroke="#1565C0" stroke-width="1.8"/>
  <line x1="24" y1="24" x2="32" y2="32" stroke="#1565C0" stroke-width="2" stroke-linecap="round"/>
</g>''',
            'width': 35,
            'height': 35,
        },
        'chart_bars': {
            'name': '图表柱子',
            'category': 'diagram',
            'svg': '''<g>
  <rect x="10" y="20" width="6" height="25" rx="1" fill="#1565C0"/>
  <rect x="20" y="15" width="6" height="30" rx="1" fill="#43A047"/>
  <rect x="30" y="18" width="6" height="27" rx="1" fill="#EF6C00"/>
  <line x1="8" y1="48" x2="38" y2="48" stroke="#BDBDBD" stroke-width="1"/>
</g>''',
            'width': 48,
            'height': 50,
        },
        'loop_arrow': {
            'name': '循环箭头',
            'category': 'arrow',
            'svg': '''<g>
  <path d="M15,10 Q35,5 40,20" fill="none" stroke="#1565C0" stroke-width="2" stroke-linecap="round"/>
  <polygon points="40,20 42,28 32,24" fill="#1565C0"/>
  <path d="M45,35 Q25,40 20,25" fill="none" stroke="#1565C0" stroke-width="2" stroke-linecap="round"/>
  <polygon points="20,25 12,28 18,18" fill="#1565C0"/>
</g>''',
            'width': 50,
            'height': 45,
        },
        'forward_arrow': {
            'name': '前进箭头',
            'category': 'arrow',
            'svg': '''<g>
  <line x1="10" y1="25" x2="35" y2="25" stroke="#1565C0" stroke-width="2" stroke-linecap="round"/>
  <polygon points="35,25 45,25 35,20 35,30" fill="#1565C0"/>
</g>''',
            'width': 45,
            'height': 30,
        },
        'data_stack': {
            'name': '数据堆栈',
            'category': 'diagram',
            'svg': '''<g>
  <rect x="8" y="5" width="34" height="6" rx="2" fill="#BBDEFB"/>
  <rect x="8" y="13" width="34" height="6" rx="2" fill="#BBDEFB"/>
  <rect x="8" y="21" width="34" height="6" rx="2" fill="#BBDEFB"/>
  <rect x="8" y="29" width="20" height="6" rx="2" fill="#E0E0E0"/>
</g>''',
            'width': 50,
            'height': 40,
        },
        'network_node': {
            'name': '网络节点',
            'category': 'diagram',
            'svg': '''<g>
  <circle cx="15" cy="15" r="6" fill="#1565C0"/>
  <circle cx="35" cy="15" r="6" fill="#43A047"/>
  <circle cx="25" cy="30" r="6" fill="#EF6C00"/>
  <line x1="15" y1="21" x2="25" y2="24" stroke="#BDBDBD" stroke-width="1.5"/>
  <line x1="35" y1="21" x2="25" y2="24" stroke="#BDBDBD" stroke-width="1.5"/>
</g>''',
            'width': 45,
            'height': 40,
        },
        'cloud_storage': {
            'name': '云存储',
            'category': 'icon',
            'svg': '''<g>
  <path d="M12,25 Q10,20 15,18 Q18,10 28,12 Q35,10 38,18 Q42,20 40,25 Z" 
        fill="#E3F2FD" stroke="#1565C0" stroke-width="1.5"/>
</g>''',
            'width': 50,
            'height': 35,
        },
    }
    
    def __init__(self, base_path: str = '/data/home/liamwljiang/svg_generation/resources/'):
        """
        初始化元素库
        
        Args:
            base_path: 元素库基础路径
        """
        self.base_path = base_path
        self.loaded_elements: Dict[str, str] = {}
        self._load_existing_elements()
    
    def _load_existing_elements(self):
        """从磁盘加载已有的元素"""
        
        if not os.path.exists(self.base_path):
            return
        
        for filename in os.listdir(self.base_path):
            if filename.endswith('.svg'):
                element_name = filename[:-4]
                filepath = os.path.join(self.base_path, filename)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        self.loaded_elements[element_name] = f.read()
                except Exception as e:
                    print(f"警告：无法加载元素 {element_name}: {e}")
    
    def get_element(self, element_id: str) -> Optional[str]:
        """获取单个元素的 SVG 代码"""
        
        # 优先返回已加载的元素
        if element_id in self.loaded_elements:
            return self.loaded_elements[element_id]
        
        # 否则从内置模板返回
        if element_id in self.ELEMENTS:
            return self.ELEMENTS[element_id]['svg']
        
        return None
    
    def get_element_by_category(self, category: str, count: int = 3) -> List[tuple]:
        """
        按类别获取元素
        
        Returns:
            [(element_id, svg), ...]
        """
        
        matching = [
            (eid, data) for eid, data in self.ELEMENTS.items()
            if data['category'] == category
        ]
        
        selected = random.sample(matching, min(count, len(matching)))
        return [(eid, data['svg']) for eid, data in selected]
    
    def get_random_elements(self, count: int = 5) -> List[tuple]:
        """获取随机元素集合"""
        
        all_elements = list(self.ELEMENTS.items())
        selected = random.sample(all_elements, min(count, len(all_elements)))
        return [(eid, data['svg']) for eid, data in selected]
    
    def generate_element_svg(self, element_id: str, x: float = 0, y: float = 0, 
                            scale: float = 1.0) -> Optional[str]:
        """
        生成单个元素 SVG（带位置和缩放）
        
        Args:
            element_id: 元素 ID
            x, y: 位置
            scale: 缩放因子
        """
        
        svg = self.get_element(element_id)
        if not svg:
            return None
        
        # 包装成 SVG 组
        width = self.ELEMENTS.get(element_id, {}).get('width', 50) * scale
        height = self.ELEMENTS.get(element_id, {}).get('height', 50) * scale
        
        wrapped = f'''<g transform="translate({x},{y}) scale({scale})" data-element-id="{element_id}">
{svg}
</g>'''
        return wrapped
    
    def list_all_elements(self) -> Dict[str, Dict]:
        """列出所有可用元素"""
        
        elements_info = {}
        
        for eid, data in self.ELEMENTS.items():
            elements_info[eid] = {
                'name': data['name'],
                'category': data['category'],
                'width': data['width'],
                'height': data['height'],
            }
        
        return elements_info
    
    def export_element_library_info(self, output_path: str):
        """导出元素库信息为 JSON"""
        
        info = {
            'total_elements': len(self.ELEMENTS),
            'categories': {},
            'elements': self.list_all_elements(),
        }
        
        # 按类别分组
        for eid, data in self.ELEMENTS.items():
            cat = data['category']
            if cat not in info['categories']:
                info['categories'][cat] = []
            info['categories'][cat].append(eid)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(info, f, indent=2, ensure_ascii=False)


def generate_diverse_elements(topic: str, count: int = 8) -> List[Dict]:
    """
    根据主题生成多样化的元素
    
    Args:
        topic: 主题（如 "AI运维"）
        count: 元素数量
    
    Returns:
        [{'id': '...', 'name': '...', 'svg': '...'}, ...]
    """
    
    lib = ElementLibrary()
    
    # 根据主题映射到合适的分类
    category_mapping = {
        '运维': 'icon',
        'AI': 'character',
        '系统': 'diagram',
        '流程': 'arrow',
        '数据': 'diagram',
    }
    
    selected_category = 'diagram'
    for keyword, cat in category_mapping.items():
        if keyword in topic:
            selected_category = cat
            break
    
    # 获取多样化元素
    elements = []
    
    # 添加分类匹配的元素
    matching = lib.get_element_by_category(selected_category, count // 2)
    for eid, svg in matching:
        elements.append({
            'id': eid,
            'name': lib.ELEMENTS[eid]['name'],
            'svg': svg,
            'category': lib.ELEMENTS[eid]['category'],
        })
    
    # 添加随机元素
    remaining = lib.get_random_elements(count - len(elements))
    for eid, svg in remaining:
        elements.append({
            'id': eid,
            'name': lib.ELEMENTS[eid]['name'],
            'svg': svg,
            'category': lib.ELEMENTS[eid]['category'],
        })
    
    return elements[:count]


if __name__ == '__main__':
    # 测试
    lib = ElementLibrary()
    
    print("=== 元素库信息 ===")
    info = lib.list_all_elements()
    print(f"总元素数: {len(info)}")
    print("\n分类:")
    for cat in set(d['category'] for d in info.values()):
        count = sum(1 for d in info.values() if d['category'] == cat)
        print(f"  {cat}: {count} 个")
    
    print("\n=== 生成多样化元素 ===")
    elements = generate_diverse_elements("AI运维", 6)
    for elem in elements:
        print(f"  {elem['id']}: {elem['name']}")
