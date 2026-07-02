#!/usr/bin/env python3
"""
SVG 校验器：检测文字与图形重叠、色彩对比度、间距一致性等。
"""

import re
import json
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass, asdict
from enum import Enum


class ValidationLevel(Enum):
    """校验级别"""
    ERROR = "error"
    WARNING = "warning"
    INFO = "info"


@dataclass
class ValidationIssue:
    """校验问题"""
    level: str  # error/warning/info
    category: str  # overlap/contrast/spacing/font/layout
    message: str
    element_id: Optional[str] = None
    suggestion: Optional[str] = None
    
    def to_dict(self):
        return asdict(self)


class SVGValidator:
    """SVG 校验器"""
    
    def __init__(self, svg_content: str):
        self.svg_content = svg_content
        self.issues: List[ValidationIssue] = []
        self.elements = self._parse_svg_elements()
    
    def _parse_svg_elements(self) -> Dict[str, dict]:
        """解析 SVG 中的元素"""
        
        elements = {
            'texts': [],
            'rects': [],
            'circles': [],
            'paths': [],
            'groups': [],
        }
        
        # 提取 text 元素
        text_pattern = r'<text[^>]*?x="([^"]*)"[^>]*?y="([^"]*)"[^>]*?font-size="([^"]*)"[^>]*?>([^<]+)</text>'
        for match in re.finditer(text_pattern, self.svg_content):
            x, y, font_size, content = match.groups()
            elements['texts'].append({
                'x': float(x) if x else 0,
                'y': float(y) if y else 0,
                'font_size': float(font_size) if font_size else 12,
                'content': content.strip()[:20],  # 截断
                'raw': match.group(0),
            })
        
        # 提取 rect 元素
        rect_pattern = r'<rect[^>]*?x="([^"]*)"[^>]*?y="([^"]*)"[^>]*?width="([^"]*)"[^>]*?height="([^"]*)"'
        for match in re.finditer(rect_pattern, self.svg_content):
            x, y, w, h = match.groups()
            elements['rects'].append({
                'x': float(x) if x else 0,
                'y': float(y) if y else 0,
                'width': float(w) if w else 100,
                'height': float(h) if h else 100,
                'raw': match.group(0),
            })
        
        # 提取 circle 元素
        circle_pattern = r'<circle[^>]*?cx="([^"]*)"[^>]*?cy="([^"]*)"[^>]*?r="([^"]*)"'
        for match in re.finditer(circle_pattern, self.svg_content):
            cx, cy, r = match.groups()
            elements['circles'].append({
                'cx': float(cx) if cx else 0,
                'cy': float(cy) if cy else 0,
                'r': float(r) if r else 10,
                'raw': match.group(0),
            })
        
        return elements
    
    def validate(self) -> Dict[str, any]:
        """执行完整校验"""
        
        self.issues = []
        
        # 运行各项校验
        self._check_text_overlaps()
        self._check_text_sizes()
        self._check_spacing()
        self._check_color_contrast()
        self._check_element_count()
        
        # 生成报告
        return self._generate_report()
    
    def _check_text_overlaps(self):
        """检测文字重叠"""
        
        texts = self.elements['texts']
        
        for i, text1 in enumerate(texts):
            for text2 in texts[i+1:]:
                # 简单的边界框碰撞检测
                x_distance = abs(text1['x'] - text2['x'])
                y_distance = abs(text1['y'] - text2['y'])
                
                # 假设文字宽度约为字符数 * 字体大小 * 0.6
                approx_width1 = len(text1['content']) * text1['font_size'] * 0.6
                approx_height1 = text1['font_size'] * 1.2
                
                approx_width2 = len(text2['content']) * text2['font_size'] * 0.6
                approx_height2 = text2['font_size'] * 1.2
                
                # 检测碰撞
                if (x_distance < (approx_width1 + approx_width2) / 2 and 
                    y_distance < (approx_height1 + approx_height2) / 2):
                    
                    self.issues.append(ValidationIssue(
                        level=ValidationLevel.WARNING.value,
                        category='overlap',
                        message=f'文字可能重叠: "{text1["content"]}" 与 "{text2["content"]}"',
                        suggestion='调整字体大小或位置以避免重叠'
                    ))
        
        # 检测文字与图形重叠
        for text in texts:
            # 检测与矩形重叠
            for rect in self.elements['rects']:
                if (text['x'] >= rect['x'] and text['x'] <= rect['x'] + rect['width'] and
                    text['y'] >= rect['y'] and text['y'] <= rect['y'] + rect['height']):
                    
                    self.issues.append(ValidationIssue(
                        level=ValidationLevel.INFO.value,
                        category='overlap',
                        message=f'文字 "{text["content"]}" 在矩形内',
                        suggestion='确保有足够的内边距'
                    ))
    
    def _check_text_sizes(self):
        """检测字体大小一致性"""
        
        texts = self.elements['texts']
        if not texts:
            return
        
        font_sizes = [t['font_size'] for t in texts]
        
        # 超过 3 种不同的字体大小
        unique_sizes = set(font_sizes)
        if len(unique_sizes) > 3:
            self.issues.append(ValidationIssue(
                level=ValidationLevel.WARNING.value,
                category='font',
                message=f'字体大小过多: {sorted(unique_sizes)}',
                suggestion='统一字体大小，建议不超过 3 种'
            ))
        
        # 最小字体过小
        min_size = min(font_sizes)
        if min_size < 8:
            self.issues.append(ValidationIssue(
                level=ValidationLevel.WARNING.value,
                category='font',
                message=f'字体过小: {min_size}px',
                suggestion='最小字体不应小于 8px'
            ))
    
    def _check_spacing(self):
        """检测元素间距"""
        
        texts = self.elements['texts']
        rects = self.elements['rects']
        
        if len(rects) < 2:
            return
        
        # 检测矩形间距
        spacings = []
        for i, rect1 in enumerate(rects):
            for rect2 in rects[i+1:]:
                # 水平间距
                h_space = min(
                    abs(rect1['x'] + rect1['width'] - rect2['x']),
                    abs(rect2['x'] + rect2['width'] - rect1['x'])
                )
                # 垂直间距
                v_space = min(
                    abs(rect1['y'] + rect1['height'] - rect2['y']),
                    abs(rect2['y'] + rect2['height'] - rect1['y'])
                )
                
                if h_space > 0 and h_space < 10:
                    spacings.append(('horizontal', h_space))
                if v_space > 0 and v_space < 10:
                    spacings.append(('vertical', v_space))
        
        # 间距差异过大
        if spacings:
            h_spacings = [s[1] for s in spacings if s[0] == 'horizontal']
            if h_spacings:
                min_space = min(h_spacings)
                max_space = max(h_spacings)
                if max_space > min_space * 2:
                    self.issues.append(ValidationIssue(
                        level=ValidationLevel.WARNING.value,
                        category='spacing',
                        message=f'水平间距不均匀: {min_space}px ~ {max_space}px',
                        suggestion='调整元素位置使间距均匀'
                    ))
    
    def _check_color_contrast(self):
        """检测色彩对比度（简化版）"""
        
        # 检测文本色和背景色对比
        color_pattern = r'fill="([^"]*)"'
        
        text_fills = re.findall(r'<text[^>]*?fill="([^"]*)"', self.svg_content)
        background_fills = re.findall(r'<rect[^>]*?fill="([^"]*)"', self.svg_content)
        
        # 简单启发式：白色背景 + 浅灰色文字对比度差
        if any(fill in ['white', '#FFFFFF', '#FFF'] for fill in background_fills):
            if any(fill in ['#CCCCCC', '#D0D0D0', '#E0E0E0'] for fill in text_fills):
                self.issues.append(ValidationIssue(
                    level=ValidationLevel.WARNING.value,
                    category='contrast',
                    message='文本与背景对比度可能不足',
                    suggestion='使用深色文本或改变背景色以提高可读性'
                ))
    
    def _check_element_count(self):
        """检测元素数量"""
        
        total = sum(len(v) for k, v in self.elements.items() if k != 'rects')
        
        if total > 50:
            self.issues.append(ValidationIssue(
                level=ValidationLevel.INFO.value,
                category='layout',
                message=f'元素数量较多: {total} 个',
                suggestion='考虑合并或简化部分元素以提高性能'
            ))
        elif total < 3:
            self.issues.append(ValidationIssue(
                level=ValidationLevel.INFO.value,
                category='layout',
                message=f'元素数量较少: {total} 个',
                suggestion='可以添加更多装饰元素或信息'
            ))
    
    def _generate_report(self) -> Dict:
        """生成校验报告"""
        
        errors = [i for i in self.issues if i.level == ValidationLevel.ERROR.value]
        warnings = [i for i in self.issues if i.level == ValidationLevel.WARNING.value]
        infos = [i for i in self.issues if i.level == ValidationLevel.INFO.value]
        
        report = {
            'total_issues': len(self.issues),
            'errors': len(errors),
            'warnings': len(warnings),
            'infos': len(infos),
            'passed': len(self.issues) == 0,
            'element_stats': {
                'texts': len(self.elements['texts']),
                'rects': len(self.elements['rects']),
                'circles': len(self.elements['circles']),
                'paths': len(self.elements['paths']),
            },
            'issues': [i.to_dict() for i in self.issues],
        }
        
        return report
    
    def get_suggestions(self) -> List[str]:
        """获取优化建议列表"""
        
        suggestions = []
        for issue in self.issues:
            if issue.suggestion and issue.suggestion not in suggestions:
                suggestions.append(issue.suggestion)
        
        return suggestions


def validate_svg(svg_content: str) -> Dict:
    """便捷函数：一键校验 SVG"""
    
    validator = SVGValidator(svg_content)
    return validator.validate()


if __name__ == '__main__':
    # 测试
    test_svg = '''<svg viewBox="0 0 200 100">
  <rect x="10" y="10" width="60" height="60" fill="white" stroke="blue"/>
  <text x="15" y="40" font-size="12" fill="#CCCCCC">文字1</text>
  <text x="20" y="45" font-size="12" fill="black">文字2</text>
  <rect x="100" y="10" width="60" height="60" fill="white" stroke="blue"/>
  <text x="105" y="40" font-size="14" fill="black">文字3</text>
</svg>'''
    
    report = validate_svg(test_svg)
    print("=== 校验报告 ===")
    print(json.dumps(report, indent=2, ensure_ascii=False))
