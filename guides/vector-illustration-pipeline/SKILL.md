---
name: vector-illustration-pipeline
description: |
  矢量插图生成完整流水线：从书稿内容输入 → 生成美观矢量元素 → 应用到框架图 → 转换&校验 → 迭代优化。
  适用场景：为技术文档、白皮书、产品介绍生成专业矢量图。
context: fork
agent: general-purpose
---

# 矢量插图生成流水线（Vector Illustration Pipeline）

一键从书稿内容生成专业、美观的矢量图。流水线包含 5 个阶段，自动化管理元素库、框架设计和质量校验。

## 核心设计原则

**整体性优先**：每张生成的矢量图是一个紧凑的整体，而非多个子图/子模块的拼凑。具体要求：

1. **一张图只表达一个核心概念**：不拆分成上下/左右多个独立区域，不在一张图里塞入多个子图表
2. **节点数量严格控制**：主流程节点 3~6 个，不超过 7 个；不添加底部补充区域、侧栏附注等额外模块
3. **层次扁平**：只有一层主结构（如一条流程线、一个环形、一棵树），不叠加第二层结构
4. **元素数量精简**：生成 3~6 个核心矢量元素，每个元素对应主流程的一个节点，不要生成大量辅助/装饰元素
5. **留白充足**：图的整体尺寸适中（viewBox 宽度 800~1000），给元素间留足呼吸空间，避免密密麻麻
6. **没有"子卡片"**：不要在主流程下方再加额外的信息卡片、补充说明区域、特征列表等

## 快速开始

```bash
# 触发流水线（需要书稿内容）
/vector-illustration-pipeline "你的书稿内容"

# 或传入文件路径
/vector-illustration-pipeline @/path/to/manuscript.md
```

---

## 流水线架构

```
输入书稿
    ↓
[阶段1] 创建项目目录
    ↓
[阶段2] 生成矢量元素库
    ↓
[阶段3] 选择&构建框架图
    ↓
[阶段4] 应用美观元素
    ↓
[阶段5] 转换&校验&优化
    ↓
输出成品（SVG + PNG）
```

### 各阶段详解

#### 阶段 1：创建项目子目录
- **输入**：书稿内容标题
- **输出**：`/data/home/liamwljiang/svg_generation/projects/<project_name>/`
- **目录结构**：
  ```
  <project_name>/
  ├── config.json           # 项目配置 & 元数据
  ├── manuscript.md         # 原始书稿
  ├── elements/             # 生成的美观矢量元素
  │   ├── element_1.svg
  │   ├── element_2.svg
  │   └── ...
  ├── framework.svg         # 框架图（简单版）
  ├── final.svg            # 最终成品（应用了美观元素）
  ├── final.png            # PNG 导出
  ├── validation.json      # 校验报告
  └── logs/                # 处理日志
  ```

#### 阶段 2：生成矢量元素
- **输入**：书稿内容分析
- **输出**：**3~6 个**核心矢量元素，每个对应主流程的一个节点
- **数量控制**：
  - 严格限制在 3~6 个，与主流程节点一一对应
  - 不生成"辅助""装饰""箭头"等额外元素
  - 每个元素要精致，宁少勿多

**设计原则**：
- 配色一致性（主色：蓝 #1565C0、绿 #43A047、橙 #EF6C00）
- 圆角统一（4-8px）
- 字体：微软雅黑/思源
- 每个元素自身是一个完整的小图标，不要太复杂

#### 阶段 3：选择&构建框架图
- **框架类型**：自动检测书稿内容，选择最合适的框架
  - 流程框架：Sequential/Linear layout（用于故事线、阶段流程）
  - 发散框架：Radial/Hub layout（用于多维度、多分支）
  - 嵌套框架：Hierarchical layout（用于分层系统）
  - 混合框架：Hybrid layout（用于复杂场景）

- **输出**：`framework.svg`，包含基础几何形状（矩形、圆、连线）和文字
- **整体性约束**：
  - 框架只有**一层主结构**，不添加底部补充区域或侧边栏
  - 主流程节点 3~6 个，用箭头/连线串联
  - viewBox 宽度控制在 800~1000，高度 300~500，保持紧凑
  - 每个节点只放一个图标 + 标题 + 简短描述（2~3 行），不嵌套子图

#### 阶段 4：应用美观元素
- **替换规则**：
  - 基础矩形 → 元素卡片
  - 圆形图标 → 特色图标
  - 单调连线 → 美观箭头/曲线
  - 文字标签 → 添加背景色/装饰

- **输出**：`final.svg`，展现完整设计

#### 阶段 5：转换&校验&优化
- **SVG → PNG**：使用 `rsvg-convert`，分辨率 150dpi
- **校验检查**：
  - ✅ 文字与图形是否重叠
  - ✅ 颜色对比度是否满足 WCAG AA
  - ✅ 元素间距是否均匀
  - ✅ 字体大小是否一致
  
- **迭代优化**：
  - 检测到问题 → 自动调整参数
  - 重新生成 → 反复校验直至通过
  - 最多循环 3 次（防止无限循环）

---

## 使用场景 & 示例

### 场景 1：技术架构图
**输入书稿**：
```
我们的 AI 运维系统包含 4 个主要模块：
1. 告警检测和分级
2. 智能诊断引擎
3. 自动化执行层
4. 人机交互界面

各模块通过消息队列协同工作。
```

**生成结果**（一张紧凑的整体图）：
- 4 个节点卡片横向排列，箭头串联
- 每个节点一个精致图标 + 标题
- 无额外的底部区域或侧栏

### 场景 2：业务流程
**输入书稿**：
```
用户提交请求 → 系统预处理 → 算法计算 → 结果返回 → 反馈记录
```

**生成结果**（一条清晰的流程线）：
- 5 个阶段节点 + 顺序箭头连接
- 每个节点一个图标，整体一行排列
- 简洁紧凑，无多余装饰

### 场景 3：多维度分析
**输入书稿**：
```
性能优化包括三个维度：
- 计算密集型优化
- I/O 优化
- 内存优化
```

**生成结果**（一个发散图）：
- 中心"性能优化"节点 + 三条分支到三个子节点
- 整张图只有 4 个节点，干净利落

---

## 文件位置

| 文件 | 说明 |
|------|------|
| `/data/home/liamwljiang/svg_generation/guides/vector-illustration-pipeline/` | 技能主目录 |
| `scripts/svg_generator.py` | 核心生成引擎 |
| `scripts/element_library.py` | 元素库管理 |
| `scripts/validator.py` | SVG 校验器 |
| `scripts/svg_to_png.py` | SVG 转 PNG 转换器 |
| `templates/` | 框架图模板 |
| `/data/home/liamwljiang/svg_generation/projects/` | 输出项目目录 |
| `/data/home/liamwljiang/svg_generation/resources/` | 通用元素库（可复用） |

---

## 高级用法

### 自定义元素库
编辑 `scripts/element_library.py` 的 `ELEMENT_TEMPLATES` 字典，新增元素定义：

```python
"custom_badge": {
    "svg": """<g>...</g>""",
    "width": 60,
    "height": 40,
    "anchor": "center"
}
```

### 指定框架类型
在书稿顶部添加注释指令：

```markdown
<!-- framework: radial -->
<!-- colors: blue,green,orange -->

内容...
```

### 调整转换参数
编辑 `scripts/svg_to_png.py` 的参数：
```python
DPI = 150          # 分辨率（150-300）
MAX_WIDTH = 2000   # 最大宽度
QUALITY = 95       # PNG 质量
```

---

## 输出示例

### 项目结构树
```
projects/ai-ops-architecture/
├── config.json
│   {
│     "title": "AI 运维助手架构",
│     "manuscript": "...",
│     "framework": "linear",
│     "elements_count": 4,
│     "iterations": 2,
│     "status": "completed"
│   }
├── elements/
│   ├── alert_detection.svg
│   ├── diagnosis_engine.svg
│   ├── auto_execution.svg
│   └── user_interface.svg
├── framework.svg
├── final.svg
├── final.png          # ← 最终输出
├── validation.json
│   {
│     "overlaps": 0,
│     "color_contrast": "PASS",
│     "spacing": "PASS",
│     "iterations_needed": 2
│   }
└── logs/
    ├── generation.log
    ├── validation_1.log
    ├── validation_2.log
    └── optimization.log
```

---

## 常见问题

**Q：生成的图片文字被遮挡了？**
A：自动迭代会调整字体大小和位置。如果超过 3 次迭代仍未解决，检查 `validation.json` 中的冲突报告。

**Q：能否保留自己的设计元素？**
A：在 `elements/` 目录中手动放置 SVG 文件即可，流水线会自动识别和应用。

**Q：图片质量不够清晰？**
A：修改 `svg_to_png.py` 中的 `DPI` 参数，改为 200 或 300。

**Q：能否支持其他格式（PDF、EPS）？**
A：可编辑 `svg_to_png.py` 添加 `rsvg-convert` 输出格式参数。

---

## 工作流概览（Quick Reference）

1. **输入** → 书稿内容（文本或 MD 文件）
2. **分析** → 提取关键词、逻辑结构，归纳为 3~6 个核心概念
3. **规划** → 选择最优框架类型（流程/发散/层级）
4. **生成元素** → 根据核心概念生成 3~6 个精致矢量元素（一一对应）
5. **构建框架** → 用一层主结构布局所有节点，保持整体感
6. **应用元素** → 将矢量元素嵌入对应节点
7. **转换 → PNG**
8. **校验** → 检测重叠、色彩、间距
9. **优化** → 自动调整参数，迭代直至完美
10. **输出** → 生成 SVG 和 PNG 两个版本

**关键约束**：最终输出是一张紧凑的整体图，不是多个子图的拼凑

---

## 技术栈

- **SVG 生成**：lxml + Jinja2 模板
- **图像转换**：librsvg (rsvg-convert)
- **文本分析**：jieba (中文分词) + 正则表达式
- **色彩管理**：PIL/Pillow
- **验证框架**：自定义 XML 解析器
- **日志**：Python logging

---

## 许可&相关资源

- 所有生成的元素自动存档至 `/data/home/liamwljiang/svg_generation/resources/`，可在多个项目间复用
- 元素库持续积累，后续项目可直接引用已有设计

---

**最后更新**：2026-06-30  
**版本**：1.0  
**作者**：Vector Illustration Pipeline
