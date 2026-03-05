# Claude API 配置指南

## 获取API密钥

1. 访问 [Anthropic Console](https://console.anthropic.com/)
2. 注册或登录账号
3. 进入 API Keys 页面
4. 创建新的API密钥
5. 复制生成的密钥

## 配置步骤

### 1. 安装依赖

```bash
cd backend
pip install -r requirements.txt
```

这会安装 `anthropic` Python SDK。

### 2. 配置API密钥

编辑 `backend/.env` 文件，将 `your_api_key_here` 替换为你的实际API密钥：

```env
ANTHROPIC_API_KEY=sk-ant-api03-xxxxxxxxxxxxx
```

### 3. 重启后端

```bash
cd backend
python run.py
```

## 功能说明

### 智能模式（配置API后）

当配置了有效的Claude API密钥后，AI扩写功能会：

- 使用Claude 3.5 Sonnet模型
- 生成完整、详细的扩写内容
- 内容更加智能、有创意
- 可以直接使用，无需手动填充

**示例输入：**
```
标题：穿越，搞笑
内容：现代乖乖女穿越到古代甜宠文中
类型：情节
```

**AI生成输出：**
完整的故事大纲，包括详细的情节发展、人物关系、冲突设置等，约1000字。

### 模板模式（未配置API）

如果没有配置API密钥，系统会自动使用模板模式：

- 提供结构化的扩写框架
- 每个部分有填写提示
- 需要用户手动填充内容
- 适合作为创作指导

## 费用说明

- Claude API按使用量计费
- 每次扩写约消耗1000-2000 tokens
- 具体费用请查看 [Anthropic定价](https://www.anthropic.com/pricing)
- 建议设置使用限额

## 安全建议

1. **不要提交API密钥到Git**
   - `.env` 文件已在 `.gitignore` 中
   - 不要在代码中硬编码密钥

2. **定期轮换密钥**
   - 定期更换API密钥
   - 如果密钥泄露，立即撤销

3. **设置使用限额**
   - 在Anthropic Console设置月度限额
   - 避免意外超支

## 故障排查

### 问题1：API调用失败

**症状**：扩写功能返回模板而不是完整内容

**解决方案**：
1. 检查 `.env` 文件中的API密钥是否正确
2. 确认API密钥有效且未过期
3. 检查网络连接
4. 查看后端日志中的错误信息

### 问题2：响应速度慢

**原因**：Claude API需要时间生成内容（通常5-15秒）

**解决方案**：
- 这是正常现象
- 前端已有"扩写中"的提示
- 可以考虑添加进度条

### 问题3：生成内容不理想

**解决方案**：
1. 提供更详细的原始灵感
2. 选择正确的灵感类型
3. 可以多次生成，选择最好的结果
4. 在生成的基础上手动修改

## 高级配置

### 调整生成参数

编辑 `backend/app/ai_helper.py` 中的 `expand_content_with_ai` 方法：

```python
message = client.messages.create(
    model="claude-3-5-sonnet-20241022",  # 模型版本
    max_tokens=2000,                      # 最大token数（影响长度）
    temperature=0.7,                      # 创造性（0-1，越高越有创意）
    ...
)
```

### 自定义提示词

修改 `type_prompts` 字典中的提示词，定制不同类型的扩写风格。

## 无API密钥使用

如果不想使用Claude API，系统会自动使用模板模式：

1. 不需要配置API密钥
2. 完全免费
3. 提供结构化框架
4. 需要手动填充内容

这种模式适合：
- 预算有限的用户
- 希望完全自主创作的用户
- 只需要创作指导的用户
