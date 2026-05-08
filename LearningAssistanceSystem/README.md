# 智能助教问答系统

一个基于Flask和Coze API的智能助教问答网页应用，提供美观的聊天界面和智能问答功能。

## 功能特点

- 🎨 现代化美观的UI设计
- 💬 实时聊天界面
- 🤖 集成Coze AI智能问答
- 📱 响应式设计，支持移动端
- ⚡ 实时加载动画
- 🔄 自动滚动到最新消息

## 安装和运行

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行应用

```bash
python app.py
```

### 3. 访问应用

打开浏览器访问：`http://localhost:5000`

## 项目结构

```
├── app.py              # Flask主应用文件
├── templates/          # HTML模板目录
│   └── index.html     # 主页面模板
├── requirements.txt    # Python依赖包
└── README.md          # 项目说明文档
```

## 技术栈

- **后端**: Flask (Python)
- **前端**: HTML5, CSS3, JavaScript
- **AI服务**: Coze API
- **UI框架**: 自定义CSS + Font Awesome图标

## 配置说明

在 `app.py` 中可以修改以下配置：

- `BOT_ID`: Coze机器人ID
- `API_COZE_TOKEN`: Coze API令牌
- `USER_ID`: 用户ID

## 使用说明

1. 在输入框中输入您的问题
2. 点击发送按钮或按回车键发送
3. 等待AI助教的回答
4. 可以继续提问进行对话

## 注意事项

- 确保网络连接正常
- API令牌需要有效
- 建议在生产环境中使用环境变量存储敏感信息

## 许可证

MIT License 