# 快速开始指南

## 方式一：使用启动脚本（推荐）

### Windows用户

双击运行 `start.bat` 文件，脚本会自动：
1. 检查环境
2. 安装依赖
3. 启动后端和前端服务

### Mac/Linux用户

在终端中运行：
```bash
chmod +x start.sh
./start.sh
```

## 方式二：手动启动

### 1. 启动后端

打开终端/命令提示符：

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### 2. 启动前端

打开新的终端/命令提示符：

```bash
cd frontend
npm install
npm run dev
```

## 访问应用

- 前端界面: http://localhost:3000
- 后端API: http://localhost:8000
- API文档: http://localhost:8000/docs

## 第一次使用

1. 打开 http://localhost:3000
2. 点击"+ 新建灵感"
3. 填写你的第一条灵感：
   - 标题：例如"主角设定"
   - 内容：描述你的灵感
   - 类型：选择"人设"
   - 点击"AI生成标签"自动生成标签
4. 点击"保存"

## 常见问题

### 端口被占用

如果8000或3000端口被占用，可以修改：

**后端端口**：
```bash
uvicorn app.main:app --reload --port 8001
```

**前端端口**：
修改 `frontend/vite.config.js` 中的 `server.port`

### 依赖安装失败

**Python依赖**：
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Node依赖**：
```bash
npm cache clean --force
npm install
```

### 数据库问题

如果遇到数据库错误，删除 `backend/inspirations.db` 文件，重启后端会自动创建新数据库。

## 下一步

- 查看完整的 [README.md](README.md) 了解更多功能
- 访问 http://localhost:8000/docs 查看API文档
- 开始记录你的创作灵感！
