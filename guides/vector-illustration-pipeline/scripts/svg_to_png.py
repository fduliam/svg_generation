#!/usr/bin/env python3
"""
SVG 转 PNG 转换器：高质量 SVG → PNG 导出，支持自定义分辨率和质量。
"""

import os
import subprocess
import json
from typing import Tuple, Optional
from pathlib import Path


class SVGToPNGConverter:
    """SVG 到 PNG 的转换器"""
    
    # 转换参数
    DPI = 150  # 分辨率（点数/英寸），可选 96, 150, 200, 300
    MAX_WIDTH = 2000  # 最大宽度限制
    MAX_HEIGHT = 2000  # 最大高度限制
    QUALITY = 95  # PNG 质量（1-100）
    
    def __init__(self, svg_path: str, output_path: Optional[str] = None):
        """
        初始化转换器
        
        Args:
            svg_path: 输入 SVG 文件路径
            output_path: 输出 PNG 文件路径（如不指定，则自动生成）
        """
        self.svg_path = svg_path
        self.output_path = output_path or svg_path.replace('.svg', '.png')
        self.conversion_log = {
            'input': svg_path,
            'output': self.output_path,
            'status': 'pending',
            'error': None,
            'output_size': None,
            'conversion_time': None,
        }
    
    def convert(self) -> Tuple[bool, str]:
        """
        执行 SVG 转 PNG 转换
        
        Returns:
            (success, message)
        """
        
        # 检查输入文件
        if not os.path.exists(self.svg_path):
            error_msg = f"错误：SVG 文件不存在: {self.svg_path}"
            self.conversion_log['status'] = 'failed'
            self.conversion_log['error'] = error_msg
            return False, error_msg
        
        # 检查 rsvg-convert 工具
        if not self._check_rsvg_convert():
            error_msg = "错误：未找到 rsvg-convert 工具。请安装 librsvg"
            self.conversion_log['status'] = 'failed'
            self.conversion_log['error'] = error_msg
            return False, error_msg
        
        try:
            # 构建转换命令
            cmd = self._build_command()
            
            # 执行转换
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.returncode != 0:
                error_msg = f"转换失败: {result.stderr}"
                self.conversion_log['status'] = 'failed'
                self.conversion_log['error'] = error_msg
                return False, error_msg
            
            # 检查输出文件
            if not os.path.exists(self.output_path):
                error_msg = "转换完成但输出文件不存在"
                self.conversion_log['status'] = 'failed'
                self.conversion_log['error'] = error_msg
                return False, error_msg
            
            # 获取文件大小
            file_size = os.path.getsize(self.output_path)
            self.conversion_log['output_size'] = file_size
            self.conversion_log['status'] = 'success'
            
            success_msg = f"转换成功: {self.output_path} ({file_size} bytes)"
            return True, success_msg
        
        except subprocess.TimeoutExpired:
            error_msg = "转换超时（>30秒）"
            self.conversion_log['status'] = 'failed'
            self.conversion_log['error'] = error_msg
            return False, error_msg
        
        except Exception as e:
            error_msg = f"转换异常: {str(e)}"
            self.conversion_log['status'] = 'failed'
            self.conversion_log['error'] = error_msg
            return False, error_msg
    
    def _check_rsvg_convert(self) -> bool:
        """检查 rsvg-convert 工具是否可用"""
        
        try:
            result = subprocess.run(
                ['rsvg-convert', '--version'],
                capture_output=True,
                timeout=5
            )
            return result.returncode == 0
        except Exception:
            return False
    
    def _build_command(self) -> list:
        """构建 rsvg-convert 命令"""
        
        # 基础命令
        cmd = ['rsvg-convert']
        
        # 添加 DPI 参数
        cmd.extend(['--dpi-x', str(self.DPI), '--dpi-y', str(self.DPI)])
        
        # 添加最大尺寸限制
        cmd.extend(['--max-width', str(self.MAX_WIDTH), '--max-height', str(self.MAX_HEIGHT)])
        
        # 输入文件
        cmd.extend(['-i', self.svg_path])
        
        # 输出文件
        cmd.extend(['-o', self.output_path])
        
        return cmd
    
    def get_log(self) -> dict:
        """获取转换日志"""
        return self.conversion_log
    
    @staticmethod
    def batch_convert(svg_dir: str, output_dir: Optional[str] = None, 
                     dpi: int = 150) -> dict:
        """
        批量转换目录中的所有 SVG
        
        Args:
            svg_dir: 输入目录
            output_dir: 输出目录（如不指定则使用输入目录）
            dpi: 转换 DPI
        
        Returns:
            {
                'total': 10,
                'success': 9,
                'failed': 1,
                'results': [...]
            }
        """
        
        if not os.path.isdir(svg_dir):
            return {'error': f'目录不存在: {svg_dir}'}
        
        if output_dir is None:
            output_dir = svg_dir
        
        # 创建输出目录
        os.makedirs(output_dir, exist_ok=True)
        
        results = []
        svg_files = list(Path(svg_dir).glob('*.svg'))
        
        for svg_file in svg_files:
            output_file = os.path.join(output_dir, svg_file.stem + '.png')
            
            converter = SVGToPNGConverter(str(svg_file), output_file)
            converter.DPI = dpi
            success, message = converter.convert()
            
            results.append({
                'svg': str(svg_file),
                'png': output_file,
                'success': success,
                'message': message,
            })
        
        success_count = sum(1 for r in results if r['success'])
        
        return {
            'total': len(svg_files),
            'success': success_count,
            'failed': len(svg_files) - success_count,
            'results': results,
        }


def convert_svg_to_png(svg_path: str, output_path: Optional[str] = None,
                      dpi: int = 150) -> Tuple[bool, str]:
    """
    便捷函数：快速转换单个 SVG
    
    Args:
        svg_path: SVG 文件路径
        output_path: PNG 输出路径
        dpi: 分辨率
    
    Returns:
        (success, message)
    """
    
    converter = SVGToPNGConverter(svg_path, output_path)
    converter.DPI = dpi
    return converter.convert()


if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1:
        svg_file = sys.argv[1]
        dpi = int(sys.argv[2]) if len(sys.argv) > 2 else 150
        
        success, msg = convert_svg_to_png(svg_file, dpi=dpi)
        print(msg)
        sys.exit(0 if success else 1)
    else:
        # 测试：列出可用命令
        print("用法: python svg_to_png.py <svg_file> [dpi]")
        print("示例: python svg_to_png.py diagram.svg 200")
