# 故障排查指南

## 问题1：后端启动失败

### 检查Python环境
```bash
python --version
# 应该显示 Python 3.9 或更高版本
```

### 手动启动后端测试
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

常见错误：
- `ModuleNotFoundError`: 依赖未安装，运行 `pip install -r requirements.txt`
- `Address already in use`: 8000端口被占用，改用其他端口：
  ```bash
  uvicorn app.main:app --reload --port 8001
  ```

## 问题2：前端启动失败

### 检查Node.js环境
```bash
node --version
npm --version
```

### 手动启动前端测试
```bash
cd frontend
npm install
npm run dev
```

常见错误：
- `ENOENT`: node_modules未安装，运行 `npm install`
- 端口占用: 修改 `vite.config.js` 中的端口号

## 问题3：前端无法连接后端

### 检查后端是否运行
访问: http://localhost:8000
应该看到: `{"message": "欢迎使用灵感记录 API", "docs": "/docs"}`

### 检查CORS配置
后端的 `app/main.py` 中已配置允许所有来源，如果还有问题，检查防火墙设置。

## 问题4：数据库错误

删除旧数据库重新创建：
```bash
cd backend
rm inspirations.db  # Windows用: del inspirations.db
# 重启后端会自动创建新数据库
```

## 最简单的测试方法

### 1. 只启动后端测试API
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```
然后访问: http://localhost:8000/docs
应该能看到API文档界面

### 2. 确认后端正常后再启动前端
```bash
cd frontend
npm install
npm run dev
```
然后访问: http://localhost:3000

## 需要帮助？

请提供以下信息：
1. 操作系统（Windows/Mac/Linux）
2. Python版本
3. Node.js版本
4. 完整的错误信息
5. 在哪一步出错了
