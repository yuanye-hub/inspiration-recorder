# 上传到GitHub指南

## 准备工作

### 1. 确保敏感信息已排除
✅ `.gitignore` 文件已配置
✅ `.env` 文件不会被上传（包含API密钥）
✅ 数据库文件不会被上传

### 2. 初始化Git仓库

```bash
# 在项目根目录执行
cd c:\Users\Administrator\Desktop\Claude_Test\book

# 初始化Git仓库
git init

# 添加所有文件
git add .

# 创建第一次提交
git commit -m "Initial commit: 灵感记录系统 v1.0"
```

### 3. 创建GitHub仓库

1. 访问 https://github.com/new
2. 仓库名称：`inspiration-recorder` 或你喜欢的名字
3. 描述：AI驱动的创意灵感记录系统
4. 选择 **Public** 或 **Private**
5. **不要**勾选 "Initialize with README"（我们已经有了）
6. 点击 "Create repository"

### 4. 连接并推送到GitHub

```bash
# 添加远程仓库（替换为你的GitHub用户名）
git remote add origin https://github.com/你的用户名/inspiration-recorder.git

# 推送代码
git branch -M main
git push -u origin main
```

## 在其他电脑上使用

### 方法1: 克隆仓库

```bash
# 克隆项目
git clone https://github.com/你的用户名/inspiration-recorder.git

# 进入项目目录
cd inspiration-recorder

# 配置环境变量
cd backend
cp .env.example .env
# 编辑 .env 文件，填入你的API密钥

# 返回项目根目录
cd ..
```

### 方法2: 下载ZIP

1. 在GitHub仓库页面点击 "Code" → "Download ZIP"
2. 解压到目标目录
3. 按照上面的步骤配置 `.env` 文件

### 启动项目

#### Windows:
```bash
start.bat
```

#### Linux/Mac:
```bash
chmod +x start.sh
./start.sh
```

#### 手动启动:

**后端:**
```bash
cd backend
pip install -r requirements.txt
python run.py
```

**前端:**
```bash
cd frontend
npm install
npm run dev
```

## 重要提醒

### ⚠️ 安全注意事项

1. **永远不要上传 `.env` 文件**
   - 包含API密钥等敏感信息
   - 已在 `.gitignore` 中排除

2. **每台电脑都需要配置自己的 `.env`**
   - 复制 `.env.example` 为 `.env`
   - 填入你的API密钥

3. **数据库文件不会同步**
   - `inspirations.db` 已在 `.gitignore` 中排除
   - 每台电脑有独立的数据库

### 📝 配置API密钥

在新电脑上首次运行前：

```bash
cd backend
cp .env.example .env
```

然后编辑 `.env` 文件，填入：

```env
# Google Gemini API (免费)
GEMINI_API_KEY=你的Gemini密钥

# 或者 Claude API (备用)
ANTHROPIC_API_KEY=你的Claude密钥
```

**获取Gemini API密钥:**
https://aistudio.google.com/app/apikey

## 常见问题

### Q: 如何更新代码？
```bash
git pull origin main
```

### Q: 如何提交新的修改？
```bash
git add .
git commit -m "描述你的修改"
git push origin main
```

### Q: 数据会同步吗？
不会。数据库文件 `inspirations.db` 不会上传到GitHub。如需同步数据，可以：
- 手动复制数据库文件
- 使用云存储服务
- 未来版本会添加云同步功能

### Q: 忘记配置.env会怎样？
系统会自动使用模板模式（不需要API），但AI扩写功能不可用。

## 项目文件说明

### 会上传的文件：
- ✅ 所有源代码
- ✅ 配置文件模板 (`.env.example`)
- ✅ 依赖列表 (`requirements.txt`, `package.json`)
- ✅ 文档文件

### 不会上传的文件：
- ❌ `.env` (API密钥)
- ❌ `inspirations.db` (数据库)
- ❌ `node_modules/` (Node依赖)
- ❌ `__pycache__/` (Python缓存)
- ❌ `dist/`, `build/` (构建产物)

## 下一步

上传完成后，你可以：
1. 在GitHub上查看代码
2. 在其他电脑上克隆项目
3. 与他人分享项目链接
4. 继续开发新功能

## 快速命令参考

```bash
# 初始化并上传
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/用户名/仓库名.git
git push -u origin main

# 在新电脑上使用
git clone https://github.com/用户名/仓库名.git
cd 仓库名
cd backend && cp .env.example .env
# 编辑 .env 填入API密钥
cd .. && ./start.sh  # 或 start.bat (Windows)
```
