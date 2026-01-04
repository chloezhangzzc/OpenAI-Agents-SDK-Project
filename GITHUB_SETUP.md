# 上传到 GitHub 的步骤

## 方法一：使用命令行（推荐）

### 1. 初始化 Git 仓库

```bash
cd /Users/zxzhang/projects/agents/2_openai/openai_agents_project
git init
```

### 2. 添加所有文件

```bash
git add .
```

### 3. 创建初始提交

```bash
git commit -m "Initial commit: OpenAI Agents Project - Multi-agent system for research and sales automation"
```

### 4. 在 GitHub 上创建新仓库

1. 访问 https://github.com/new
2. 填写仓库信息：
   - Repository name: `openai-agents-project` (或你喜欢的名字)
   - Description: `A comprehensive multi-agent system built with OpenAI Agents SDK`
   - 选择 Public 或 Private
   - **不要**勾选 "Initialize this repository with a README"（因为我们已经有了）
3. 点击 "Create repository"

### 5. 连接远程仓库并推送

GitHub 会显示命令，类似这样：

```bash
git remote add origin https://github.com/YOUR_USERNAME/openai-agents-project.git
git branch -M main
git push -u origin main
```

将 `YOUR_USERNAME` 替换为你的 GitHub 用户名。

## 方法二：使用 GitHub CLI（如果已安装）

```bash
# 初始化仓库
git init
git add .
git commit -m "Initial commit"

# 创建 GitHub 仓库并推送
gh repo create openai-agents-project --public --source=. --remote=origin --push
```

## 方法三：使用 GitHub Desktop

1. 打开 GitHub Desktop
2. File -> Add Local Repository
3. 选择 `openai_agents_project` 文件夹
4. 点击 "Publish repository"
5. 填写仓库名称和描述
6. 点击 "Publish repository"

## 验证上传

上传完成后，访问你的 GitHub 仓库页面，应该能看到所有文件。

## 后续更新

当你修改代码后，使用以下命令更新：

```bash
git add .
git commit -m "描述你的更改"
git push
```

