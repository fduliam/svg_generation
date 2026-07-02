# 矢量插图生成流水线 - 部署检查清单

## ✅ 依赖检查

- [ ] `rsvg-convert` 已安装
  ```bash
  which rsvg-convert  # 应输出 /usr/bin/rsvg-convert
  rsvg-convert --version
  ```

- [ ] Python 3.7+ 已安装
  ```bash
  python3 --version
  ```

- [ ] CodeBuddy Code 已就绪
  ```bash
  ls ~/.codebuddy/
  ```

## ✅ 文件检查

- [ ] SKILL.md 存在
  ```bash
  ls /data/home/liamwljiang/svg_generation/guides/vector-illustration-pipeline/SKILL.md
  ```

- [ ] 所有 Python 脚本存在
  ```bash
  ls /data/home/liamwljiang/svg_generation/guides/vector-illustration-pipeline/scripts/*.py
  # 应列出 5 个文件
  ```

- [ ] 文档完整
  ```bash
  ls /data/home/liamwljiang/svg_generation/guides/
  # INSTALLATION.md PIPELINE_SUMMARY.md vector-illustration-pipeline/
  ```

## ✅ 安装检查

### 方式 A：符号链接（推荐）

```bash
# 创建链接
ln -s /data/home/liamwljiang/svg_generation/guides/vector-illustration-pipeline \
      ~/.codebuddy/skills/vector-illustration-pipeline

# 验证
[ -L ~/.codebuddy/skills/vector-illustration-pipeline ] && echo "✓ 链接正确" || echo "✗ 链接失败"
[ -f ~/.codebuddy/skills/vector-illustration-pipeline/SKILL.md ] && echo "✓ 文件可访问" || echo "✗ 文件无法访问"
```

### 方式 B：复制

```bash
# 复制
cp -r /data/home/liamwljiang/svg_generation/guides/vector-illustration-pipeline \
      ~/.codebuddy/skills/

# 验证
[ -d ~/.codebuddy/skills/vector-illustration-pipeline ] && echo "✓ 复制成功" || echo "✗ 复制失败"
```

## ✅ 权限检查

```bash
# 检查脚本权限
ls -la /data/home/liamwljiang/svg_generation/guides/vector-illustration-pipeline/scripts/

# 应显示：
# -rw-r--r-- ... svg_generator.py
# -rw-r--r-- ... element_library.py
# ... (其他文件)

# 如需执行权限
chmod +x /data/home/liamwljiang/svg_generation/guides/vector-illustration-pipeline/scripts/*.py
```

## ✅ 功能测试

### 测试 1：Skill 发现

在 CodeBuddy Code 中执行：
```
/skills
```

检查清单：
- [ ] 输出包含 "vector-illustration-pipeline"
- [ ] 描述显示为 "矢量插图生成完整流水线..."

### 测试 2：手动运行

```bash
cd ~/.codebuddy/skills/vector-illustration-pipeline/scripts/

# 测试元素库
python3 element_library.py
# 应输出：
# === 元素库信息 ===
# 总元素数: 12
# ...

# 测试流水线
python3 pipeline_orchestrator.py
# 应创建项目目录并生成文件
```

### 测试 3：项目输出

检查是否生成以下文件：
```bash
ls -la /data/home/liamwljiang/svg_generation/projects/test_ai_ops/
# 应包含：
# - config.json
# - manuscript.md
# - elements/ (目录)
# - framework.svg
# - final.svg
# - final.png
# - validation.json
# - logs/
```

## ✅ 集成检查

### CodeBuddy Code 集成

- [ ] Skill 在命令列表中可见
- [ ] 支持 `/vector-illustration-pipeline "content"` 语法
- [ ] 支持文件引用 `@/path/to/file.md`
- [ ] 执行无错误信息

### 文件系统集成

- [ ] 项目输出到 `/data/home/liamwljiang/svg_generation/projects/`
- [ ] 元素库集成到 `/data/home/liamwljiang/svg_generation/resources/`
- [ ] 日志记录完整

## ✅ 文档检查

- [ ] SKILL.md 清晰完整
- [ ] README.md 包含使用示例
- [ ] INSTALLATION.md 提供安装步骤
- [ ] PIPELINE_SUMMARY.md 详述架构

## ✅ 性能检查

运行以下测试确保性能：

```bash
# 小规模测试（3 个节点）
time python3 pipeline_orchestrator.py
# 应在 2-5 秒内完成

# 检查内存
ps aux | grep pipeline_orchestrator.py
# 内存占用应 < 50 MB
```

## ✅ 输出质量检查

生成文件后，验证：

```bash
# 1. SVG 格式正确
file /data/home/liamwljiang/svg_generation/projects/*/final.svg
# 应为: SVG Scalable Vector Graphics image

# 2. PNG 生成正确
file /data/home/liamwljiang/svg_generation/projects/*/final.png
# 应为: PNG image data

# 3. 校验报告
cat /data/home/liamwljiang/svg_generation/projects/*/validation.json | python3 -m json.tool
# 应包含有效的 JSON

# 4. 文件大小合理
du -h /data/home/liamwljiang/svg_generation/projects/*/final.*
# 应在合理范围内（SVG: 100-500KB, PNG: 200-800KB）
```

## ✅ 故障排查检查

### 如果 Skill 不出现

```bash
# 1. 检查安装
ls ~/.codebuddy/skills/vector-illustration-pipeline/SKILL.md

# 2. 检查 SKILL.md 格式
head -10 ~/.codebuddy/skills/vector-illustration-pipeline/SKILL.md
# 应以 --- 开头（YAML frontmatter）

# 3. 重启 CodeBuddy Code
# 从任务管理器/系统菜单重启
```

### 如果转换失败

```bash
# 检查 rsvg-convert
rsvg-convert --help

# 手动测试转换
rsvg-convert -f png /path/to/test.svg -o /tmp/test.png

# 检查错误日志
cat /data/home/liamwljiang/svg_generation/projects/*/logs/pipeline.json
```

### 如果校验失败

```bash
# 检查 SVG 有效性
xmllint --noout /data/home/liamwljiang/svg_generation/projects/*/final.svg

# 查看校验报告详情
python3 -m json.tool /data/home/liamwljiang/svg_generation/projects/*/validation.json
```

## ✅ 最终确认

完成以下检查：

- [ ] 所有依赖已安装
- [ ] 文件位置正确
- [ ] 安装方式有效
- [ ] Skill 可被发现
- [ ] 手动测试成功
- [ ] 输出文件正确
- [ ] 文档完整清晰
- [ ] 性能满足要求

## 🎉 部署完成

当所有检查项都通过后，系统已就绪。可以开始使用：

```bash
# 在 CodeBuddy Code 中
/vector-illustration-pipeline "你的书稿内容"
```

---

**检查清单版本**：1.0  
**最后更新**：2026-06-30
