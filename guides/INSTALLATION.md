# 矢量插图生成流水线 - 安装指南

## 预装检查

运行以下命令确保环境就绪：

```bash
# 1. 检查 librsvg（SVG 转 PNG）
rsvg-convert --version
# 输出应为: rsvg-convert version 2.x.x

# 2. 检查 Python
python3 --version
# 输出应为: Python 3.7+

# 3. 检查 Skill 目录
ls ~/.codebuddy/skills/
# 应存在此目录
```

如果任何工具缺失，安装对应环境：

```bash
# Ubuntu/Debian
sudo apt-get install librsvg2-bin python3

# macOS
brew install librsvg python3

# Windows (需 WSL 或 Chocolatey)
choco install rsvg-convert python
```

## 安装 Skill

### 方法 1：自动安装（推荐）

```bash
# 创建符号链接到 CodeBuddy 的 skills 目录
ln -s /data/home/liamwljiang/svg_generation/guides/vector-illustration-pipeline \
      ~/.codebuddy/skills/vector-illustration-pipeline

# 验证安装
ls ~/.codebuddy/skills/vector-illustration-pipeline/SKILL.md
```

### 方法 2：手动复制

```bash
# 复制 skill 文件
cp -r /data/home/liamwljiang/svg_generation/guides/vector-illustration-pipeline \
      ~/.codebuddy/skills/

# 验证
ls ~/.codebuddy/skills/vector-illustration-pipeline/
```

### 方法 3：项目级 Skill（单项目内）

```bash
# 在项目根目录创建
mkdir -p .codebuddy/skills/
cp -r /data/home/liamwljiang/svg_generation/guides/vector-illustration-pipeline \
      .codebuddy/skills/
```

## 验证安装

### 在 CodeBuddy Code 中

1. 启动 CodeBuddy Code
2. 在命令行输入：`/skills`
3. 列表中应出现 `vector-illustration-pipeline`

### 测试运行

```bash
# 在 CodeBuddy Code 中执行
/vector-illustration-pipeline "测试内容"
```

或使用直接的 Python 调用：

```bash
cd ~/.codebuddy/skills/vector-illustration-pipeline/scripts/
python3 pipeline_orchestrator.py
```

## 目录权限

确保脚本有执行权限：

```bash
chmod +x ~/.codebuddy/skills/vector-illustration-pipeline/scripts/*.py
```

## 依赖检查脚本

创建 `check_deps.sh`：

```bash
#!/bin/bash
echo "=== 依赖检查 ==="

echo -n "1. librsvg ... "
if command -v rsvg-convert &> /dev/null; then
    echo "✓"
else
    echo "✗ 需要安装"
    exit 1
fi

echo -n "2. Python 3 ... "
if command -v python3 &> /dev/null; then
    echo "✓"
else
    echo "✗ 需要安装"
    exit 1
fi

echo -n "3. CodeBuddy Skill 目录 ... "
if [ -d ~/.codebuddy/skills/ ]; then
    echo "✓"
else
    echo "✗ 不存在"
    mkdir -p ~/.codebuddy/skills/
    echo "  已创建"
fi

echo -n "4. Skill 安装 ... "
if [ -f ~/.codebuddy/skills/vector-illustration-pipeline/SKILL.md ]; then
    echo "✓"
else
    echo "✗ 未安装，请运行安装步骤"
    exit 1
fi

echo ""
echo "✅ 所有检查通过！"
```

运行检查：

```bash
bash check_deps.sh
```

## 卸载

### 符号链接方式

```bash
rm ~/.codebuddy/skills/vector-illustration-pipeline
```

### 复制方式

```bash
rm -r ~/.codebuddy/skills/vector-illustration-pipeline
```

## 故障排查

### 问题 1：Command not found

```
错误: /vector-illustration-pipeline: command not found
```

**解决**：
1. 检查 Skill 是否正确安装
2. 重启 CodeBuddy Code
3. 运行 `/skills` 确认列表中有该 skill

### 问题 2：rsvg-convert 不存在

```
错误: 未找到 rsvg-convert 工具
```

**解决**：
```bash
# Ubuntu/Debian
sudo apt-get install librsvg2-bin

# 验证
which rsvg-convert
```

### 问题 3：Python 模块导入错误

```
错误: No module named 'xxx'
```

**解决**：所有脚本仅使用标准库。如出现此错误：
1. 检查 Python 版本（需 3.7+）
2. 检查脚本路径

### 问题 4：权限拒绝

```
错误: Permission denied: 'xxx.py'
```

**解决**：
```bash
chmod +x /data/home/liamwljiang/svg_generation/guides/vector-illustration-pipeline/scripts/*.py
```

## 升级

替换文件夹内容：

```bash
# 备份旧版本
cp -r ~/.codebuddy/skills/vector-illustration-pipeline \
      ~/.codebuddy/skills/vector-illustration-pipeline.bak

# 复制新版本
cp -r /data/home/liamwljiang/svg_generation/guides/vector-illustration-pipeline/* \
      ~/.codebuddy/skills/vector-illustration-pipeline/
```

## 常见安装问题

| 问题 | 原因 | 解决方案 |
|------|------|--------|
| Skill 不出现在列表 | 安装路径错误 | 检查 `~/.codebuddy/skills/` 目录 |
| `rsvg-convert` 报错 | librsvg 版本过旧 | 升级：`sudo apt-get install --upgrade librsvg2-bin` |
| Python 导入错误 | 文件权限问题 | `chmod -R +rx scripts/` |
| 输出文件权限不足 | 目录权限 | `chmod -R 755 projects/` |

---

**最后更新**：2026-06-30  
**当前版本**：1.0
