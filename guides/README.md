# 矢量插图生成系统 - 指南中心

这里是矢量插图生成流水线 Skill 的完整部署和使用指南。

## 📚 文档导航

### 快速开始（按此顺序）

1. **[INSTALLATION.md](./INSTALLATION.md)** ⭐ 开始这里
   - 环境检查
   - 安装步骤（符号链接/复制）
   - 验证安装

2. **[SETUP_CHECKLIST.md](./SETUP_CHECKLIST.md)** ✅
   - 部署前检查清单
   - 功能测试
   - 故障排查

### 详细文档

3. **[PIPELINE_SUMMARY.md](./PIPELINE_SUMMARY.md)** 📊
   - 完整架构概览
   - 核心功能说明
   - 技术栈详解
   - 集成指南

4. **[vector-illustration-pipeline/SKILL.md](./vector-illustration-pipeline/SKILL.md)** 🎨
   - Skill 元数据
   - 用户完整文档
   - 场景示例

5. **[vector-illustration-pipeline/README.md](./vector-illustration-pipeline/README.md)** 📖
   - 使用指南
   - 常见问题
   - 配置参数

## 🗂️ 目录结构

```
/data/home/liamwljiang/svg_generation/guides/
├── README.md                                 ← 本文件
├── INSTALLATION.md                           # 安装指南
├── SETUP_CHECKLIST.md                        # 部署检查清单
├── PIPELINE_SUMMARY.md                       # 架构总结
└── vector-illustration-pipeline/             # Skill 主目录
    ├── SKILL.md                              # Skill 元数据
    ├── README.md                             # 使用指南
    ├── scripts/                              # Python 核心代码
    │   ├── svg_generator.py                  # 框架生成
    │   ├── element_library.py                # 元素库管理
    │   ├── validator.py                      # SVG 校验
    │   ├── svg_to_png.py                     # 格式转换
    │   └── pipeline_orchestrator.py          # 流水线编排
    └── templates/                            # 框架模板（预留）
```

## 🎯 五分钟快速入门

### 1. 检查依赖
```bash
rsvg-convert --version  # ✓ librsvg
python3 --version       # ✓ Python 3.7+
```

### 2. 安装 Skill
```bash
# 推荐：符号链接
ln -s /data/home/liamwljiang/svg_generation/guides/vector-illustration-pipeline \
      ~/.codebuddy/skills/vector-illustration-pipeline

# 验证
ls ~/.codebuddy/skills/vector-illustration-pipeline/SKILL.md
```

### 3. 启动 CodeBuddy Code
```bash
/skills
# 列表中应出现 "vector-illustration-pipeline"
```

### 4. 使用
```bash
/vector-illustration-pipeline "你的书稿内容"
```

### 5. 查看输出
```bash
ls /data/home/liamwljiang/svg_generation/projects/
# 将看到生成的项目目录，包含 final.png
```

## 📊 系统架构

```
输入书稿
    ↓
[阶段1] 创建项目
    ↓
[阶段2] 生成元素库 (12-20 美观元素)
    ↓
[阶段3] 构建框架 (Linear/Radial/Hierarchical)
    ↓
[阶段4] 应用元素
    ↓
[阶段5] 转换 → 校验 → 优化 (迭代 ≤3)
    ↓
输出成品 (SVG + PNG)
```

## 🚀 核心能力

| 能力 | 说明 |
|------|------|
| 📝 内容分析 | 自动检测框架类型和关键词 |
| 🎨 元素库 | 内置 12+ 美观矢量元素 |
| 📐 框架生成 | 支持线性、发散、分层、混合等框架 |
| ✨ 装饰应用 | 自动应用元素到框架 |
| 🔍 质量校验 | 检测重叠、字体、间距、色彩等 |
| 📦 格式转换 | SVG → PNG（150dpi） |
| 📊 自动优化 | 迭代调整直至完美 |

## 💾 输出结构

每个项目生成：

```
project_name/
├── config.json              # 项目配置
├── manuscript.md            # 原始书稿
├── elements/                # 美观元素库（12+个）
├── framework.svg            # 框架图
├── final.svg               # 最终成品矢量图
├── final.png               # PNG 导出（150dpi）
├── elements.json           # 元素清单
├── validation.json         # 质量报告
└── logs/
    └── pipeline.json       # 执行日志
```

## 📋 文件统计

- **文档**：4 个 Markdown 文件 (~1000 行)
- **代码**：5 个 Python 脚本 (~1600 行)
- **无外部依赖**：仅使用 Python 标准库

## ✅ 检查清单

快速验证系统就绪：

```bash
# ✓ 依赖
which rsvg-convert && python3 --version

# ✓ 文件
ls /data/home/liamwljiang/svg_generation/guides/vector-illustration-pipeline/SKILL.md

# ✓ 安装
ls ~/.codebuddy/skills/vector-illustration-pipeline/SKILL.md 2>/dev/null && echo "已安装" || echo "未安装"

# ✓ 发现
# 在 CodeBuddy Code 中输入 /skills 确认列出
```

## 🔧 常见配置

### 改变分辨率

编辑 `scripts/svg_to_png.py`：
```python
DPI = 150  # 改为 200 或 300 获得更高质量
```

### 自定义配色

编辑 `scripts/element_library.py`：
```python
COLORS = {
    'primary': '#1565C0',    # 改为你的主色
    'success': '#43A047',
    # ...
}
```

### 添加新元素

编辑 `scripts/element_library.py` 的 `ELEMENTS` 字典

## 🎓 典型使用场景

### 场景 1：技术白皮书

```bash
/vector-illustration-pipeline @/path/to/architecture.md
# 自动生成系统架构图
```

### 场景 2：产品手册

```bash
/vector-illustration-pipeline """
# 产品流程

用户注册 → 登录 → 使用 → 反馈
"""
```

### 场景 3：演讲幻灯片

```bash
/vector-illustration-pipeline "三个核心价值: 速度 效率 安全"
# 自动生成发散图
```

## 🆘 获取帮助

### 常见问题

- **Skill 不出现**：检查 `INSTALLATION.md` 的安装步骤
- **转换失败**：运行 `SETUP_CHECKLIST.md` 的故障排查
- **输出不满意**：查看 `validation.json` 了解具体问题

### 文档快速导航

| 问题 | 查看文档 |
|------|---------|
| 安装问题 | INSTALLATION.md |
| 功能测试 | SETUP_CHECKLIST.md |
| 架构原理 | PIPELINE_SUMMARY.md |
| 使用方法 | vector-illustration-pipeline/SKILL.md |
| 常见问题 | vector-illustration-pipeline/README.md |

## 📞 反馈和支持

- 查看完整文档：`vector-illustration-pipeline/SKILL.md`
- 元素库位置：`/data/home/liamwljiang/svg_generation/resources/`
- 项目输出：`/data/home/liamwljiang/svg_generation/projects/`

---

## 🎉 现在开始

1. 打开 [INSTALLATION.md](./INSTALLATION.md)
2. 按照步骤安装
3. 运行 [SETUP_CHECKLIST.md](./SETUP_CHECKLIST.md) 验证
4. 开始生成矢量图！

---

**版本**：1.0  
**状态**：✅ 已就绪部署  
**最后更新**：2026-06-30
