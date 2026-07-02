# 矢量插图生成流水线（Vector Illustration Pipeline）

一键从书稿内容生成专业、美观的矢量图。包含 5 个自动化阶段和质量校验机制。

## 快速开始

### 安装

1. **查看 Skill 信息**（若已安装）：
   ```bash
   /skills
   # 在列表中找到 "vector-illustration-pipeline"
   ```

2. **检查依赖**：
   ```bash
   which rsvg-convert  # 应输出 /usr/bin/rsvg-convert
   python3 -c "import json; print('OK')"  # 检查 Python
   ```

### 使用

```bash
# 触发流水线（输入书稿内容）
/vector-illustration-pipeline "你的书稿内容"

# 或传入文件
/vector-illustration-pipeline @/path/to/manuscript.md
```

## 工作流

```
输入书稿
    ↓
[阶段1] 创建项目目录
    ↓
[阶段2] 生成美观矢量元素 (12-20 个)
    ↓
[阶段3] 构建框架图 (Linear/Radial/Hierarchical)
    ↓
[阶段4] 应用美观元素到框架
    ↓
[阶段5] 转换为 PNG & 校验 & 优化 (迭代 max 3 次)
    ↓
输出成品 (SVG + PNG)
```

## 项目结构

执行后生成的项目目录：

```
/data/home/liamwljiang/svg_generation/projects/<project_name>/
├── config.json              # 项目配置
├── manuscript.md            # 原始书稿备份
├── elements/                # 生成的矢量元素库
│   ├── bell_alert.svg
│   ├── robot_face.svg
│   ├── knowledge_graph.svg
│   └── ... (12+ 更多)
├── framework.svg            # 简单框架图
├── final.svg               # 最终成品（应用了元素）
├── final.png               # PNG 导出
├── validation.json         # 校验报告
├── elements.json           # 元素索引
├── logs/
│   └── pipeline.json       # 执行日志
└── iterations/             # 优化迭代记录
```

## 示例

### 示例 1：技术架构图

**输入**：
```markdown
# AI 运维系统架构

系统由四个核心模块组成：

1. 告警处理
   负责接收和分类告警事件

2. 智能诊断
   分析根因并生成诊断报告

3. 自动处置
   触发自动化修复流程

4. 人机交互
   提供可视化界面和 API
```

**生成结果**：
- 4 个模块卡片 + 连接线
- 每个模块应用不同的矢量元素
- 自动选择线性框架
- 生成 `final.png`，可直接用于文档

### 示例 2：流程图

**输入**：
```markdown
数据处理流程：
1. 数据采集
2. 数据清洗
3. 特征工程
4. 模型训练
5. 结果输出
```

**生成结果**：
- 5 个阶段节点 + 顺序箭头
- 应用流程框架
- 支持高分辨率导出

## 配置参数

编辑相应脚本修改参数：

### `scripts/svg_to_png.py`
```python
DPI = 150          # 分辨率（96, 150, 200, 300）
MAX_WIDTH = 2000   # 最大宽度
MAX_HEIGHT = 2000  # 最大高度
QUALITY = 95       # PNG 质量
```

### `scripts/svg_generator.py`
```python
NODE_WIDTH = 140
NODE_HEIGHT = 80
NODE_SPACING = 60
```

### `scripts/validator.py`
- 校验规则可自定义
- 添加新规则继承 `ValidationIssue`

## 输出文件

| 文件 | 说明 |
|------|------|
| `final.svg` | 矢量图（可无限缩放） |
| `final.png` | 位图（150dpi，适合演示/文档） |
| `validation.json` | 质量校验报告 |
| `elements.json` | 使用的元素清单 |
| `config.json` | 项目元数据 |

## 常见问题

### Q: 生成的图片与预期不符？
A: 
1. 检查 `validation.json` 中的校验结果
2. 修改 `scripts/svg_generator.py` 中的布局参数
3. 更新 `scripts/element_library.py` 中的元素选择逻辑

### Q: 文字与图形重叠？
A: 流水线会自动迭代调整。如仍有问题：
1. 查看 `validation.json` 的具体冲突报告
2. 手动编辑 `final.svg` 中的坐标
3. 重新运行转换：`python scripts/svg_to_png.py final.svg`

### Q: 支持多种输出格式吗？
A: 目前支持 SVG 和 PNG。可扩展支持 PDF、EPS 等：
```bash
# 手动转换到 PDF
rsvg-convert -f pdf final.svg -o final.pdf
```

### Q: 能否自定义配色方案？
A: 编辑 `scripts/element_library.py`：
```python
COLORS = {
    'primary': '#1565C0',      # 修改主色
    'success': '#43A047',      # 修改成功色
    'warning': '#EF6C00',      # 修改警告色
}
```

### Q: 生成的元素能复用吗？
A: 是的。所有元素自动存档至：
```
/data/home/liamwljiang/svg_generation/resources/
```
可在其他项目中直接引用。

## 技术栈

- **语言**：Python 3.7+
- **SVG 生成**：lxml + 字符串模板
- **转换工具**：librsvg (rsvg-convert)
- **校验**：正则表达式 + 启发式算法
- **依赖**：无额外 Python 包（仅使用标准库）

## 性能指标

| 指标 | 值 |
|------|-----|
| 平均执行时间 | 2-5 秒 |
| 内存占用 | <50 MB |
| 生成元素数 | 12-20 个 |
| 最多迭代次数 | 3 次 |
| 支持最大复杂度 | 50+ 节点 |

## 许可和贡献

- 所有生成的元素自动存档
- 欢迎提交新的元素设计
- 改进建议请提交反馈

## 相关资源

- **元素库**：`/data/home/liamwljiang/svg_generation/resources/`
- **项目输出**：`/data/home/liamwljiang/svg_generation/projects/`
- **部分 SVG**：`/data/home/liamwljiang/svg_generation/data/svg/`

---

**最后更新**：2026-06-30  
**版本**：1.0  
**状态**：稳定版
