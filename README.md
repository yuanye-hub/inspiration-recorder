# 灵感记录 AI 助手

一个用于记录和管理创作灵感的智能系统，支持背景、人设、金句等多种类型的灵感记录。

## 功能特性

- 📝 多类型灵感记录（背景、人设、金句、情节等）
- 🔍 智能搜索和筛选
- 🏷️ 自动标签分类
- 💾 本地SQLite数据库存储
- 🌐 Web界面操作
- 📱 未来支持移动端同步

## 技术栈

- **后端**: Python 3.9+ + FastAPI
- **前端**: React 18 + Vite
- **数据库**: SQLite
- **AI功能**: 基于关键词的智能搜索和分类

## 项目结构

```
book/
├── backend/              # FastAPI后端
│   ├── app/
│   │   ├── main.py      # 主应用入口
│   │   ├── models.py    # 数据模型
│   │   ├── database.py  # 数据库配置
│   │   ├── crud.py      # 数据库操作
│   │   └── api/         # API路由
│   ├── requirements.txt
│   └── .env
├── frontend/            # React前端
│   ├── src/
│   ├── package.json
│   └── vite.config.js
└── README.md
```

## 快速开始

### 环境要求

- Python 3.9+
- Node.js 16+
- npm 或 yarn

### 后端启动

1. 进入后端目录并安装依赖：

```bash
cd backend
pip install -r requirements.txt
```

2. 启动后端服务：

```bash
uvicorn app.main:app --reload
```

后端将在 http://localhost:8000 运行

### 前端启动

1. 进入前端目录并安装依赖：

```bash
cd frontend
npm install
```

2. 启动前端开发服务器：

```bash
npm run dev
```

前端将在 http://localhost:3000 运行

### 访问应用

打开浏览器访问 http://localhost:3000 即可使用灵感记录助手。

## 使用指南

### 创建灵感

1. 点击右上角"+ 新建灵感"按钮
2. 填写标题和内容
3. 选择灵感类型（背景设定、人设、金句等）
4. 可以手动输入标签，或点击"AI生成标签"自动生成
5. 点击"保存"

### 搜索和筛选

- 使用搜索框输入关键词，系统会在标题、内容和标签中搜索
- 使用类型下拉菜单筛选特定类型的灵感
- 搜索和筛选可以组合使用

### 编辑和删除

- 点击灵感卡片上的✏️图标编辑
- 点击🗑️图标删除（需要确认）

### AI功能

- **智能搜索**: 支持模糊搜索，在标题、内容、标签中查找
- **自动标签**: 基于内容自动提取关键词生成标签
- **类型建议**: 根据内容智能推荐灵感类型
- **AI智能扩写** ✨ **NEW**：使用Claude AI生成完整的扩写内容
  - 🤖 **智能模式**（配置API后）：Claude AI生成完整、详细的扩写内容，可直接使用
  - 📝 **模板模式**（未配置API）：提供结构化框架，需手动填充
  - 支持类型：人设、背景、情节、场景、金句、对话等
  - 生成内容：800-1500字的详细扩写

#### 配置Claude API（可选）

1. 获取API密钥：访问 [Anthropic Console](https://console.anthropic.com/)
2. 编辑 `backend/.env` 文件，填入API密钥
3. 重启后端即可使用智能扩写

详细配置说明请查看 [CLAUDE_API_SETUP.md](CLAUDE_API_SETUP.md)

## API文档

启动后端后访问: http://localhost:8000/docs

### 主要API端点

- `GET /api/inspirations/` - 获取灵感列表
- `POST /api/inspirations/` - 创建新灵感
- `GET /api/inspirations/{id}` - 获取单个灵感
- `PUT /api/inspirations/{id}` - 更新灵感
- `DELETE /api/inspirations/{id}` - 删除灵感
- `GET /api/types/` - 获取所有类型
- `POST /api/ai/generate-tags/` - AI生成标签
- `POST /api/ai/suggest-type/` - AI建议类型
- `POST /api/ai/expand-content/` - AI扩写内容
- `GET /api/types/` - 获取所有类型
- `POST /api/ai/generate-tags/` - AI生成标签
- `POST /api/ai/suggest-type/` - AI建议类型

## 数据存储

所有数据存储在 `backend/inspirations.db` SQLite数据库文件中。

## 未来计划

- 📱 开发移动端应用（React Native）
- ☁️ 云端同步功能
- 🤖 更强大的AI功能（使用Claude API）
- 📊 数据统计和可视化
- 🔐 用户认证和多用户支持
- 📤 导出功能（Markdown、PDF等）

## 技术细节

### 后端架构

- FastAPI提供RESTful API
- SQLAlchemy ORM管理数据库
- Pydantic进行数据验证
- 支持CORS跨域请求

### 前端架构

- React 18 + Hooks
- Vite构建工具
- Axios处理HTTP请求
- 响应式设计，支持移动端浏览

### AI功能实现

当前版本使用基于规则的简单AI功能：
- 关键词提取：中文分词和词频统计
- 类型建议：基于预定义关键词库匹配
- 标签生成：结合关键词提取和类型匹配

## 贡献

欢迎提交Issue和Pull Request！

## 许可证

MIT License
