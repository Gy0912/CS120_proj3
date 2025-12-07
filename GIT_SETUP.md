# GitHub仓库上传指南

## 步骤1：在GitHub上创建新仓库

1. 登录GitHub
2. 点击右上角的 "+" → "New repository"
3. 填写仓库名称（例如：`project3-aethernet`）
4. 选择 Public 或 Private
5. **不要**勾选"Initialize this repository with a README"（因为本地已有代码）
6. 点击"Create repository"

## 步骤2：在本地初始化Git并上传

打开命令提示符或PowerShell，执行以下命令：

```bash
# 进入项目目录
cd D:\lab_files\CS120\project3-main

# 初始化Git仓库
git init

# 添加所有文件（.gitignore会排除不需要的文件）
git add .

# 提交代码
git commit -m "Initial commit: Aethernet project with Windows support"

# 添加远程仓库（将YOUR_USERNAME和YOUR_REPO_NAME替换为实际值）
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# 或者使用SSH（如果您配置了SSH密钥）
# git remote add origin git@github.com:YOUR_USERNAME/YOUR_REPO_NAME.git

# 推送代码到GitHub
git branch -M main
git push -u origin main
```

## 完整命令序列（复制粘贴版）

```bash
cd D:\lab_files\CS120\project3-main
git init
git add .
git commit -m "Initial commit: Aethernet project with Windows support"
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

**记得替换**：
- `YOUR_USERNAME`：您的GitHub用户名
- `YOUR_REPO_NAME`：您创建的仓库名称

## 如果遇到问题

### 问题1：需要配置Git用户信息

如果第一次使用Git，需要先配置：

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### 问题2：需要身份验证

如果推送时要求输入密码：
- 使用Personal Access Token（推荐）
- 或配置SSH密钥

### 问题3：远程仓库已存在

如果已经添加了远程仓库，先删除再添加：

```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
```

## 后续更新代码

```bash
git add .
git commit -m "描述您的更改"
git push
```

