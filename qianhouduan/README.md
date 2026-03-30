# 前后端分离的留言板网页

这是一个完整的前后端分离的留言板应用，包含 Python Flask 后端和 HTML/CSS/JavaScript 前端。

## 🚀 快速开始

| 方式 | 描述 | 文档 |
|-----|------|------|
| 💻 **本地运行** | 在你的电脑上运行 | 见下文 |
| 🌐 **局域网分享** | 同WiFi下的其他设备访问 | 双击 `start_server.bat` |
| ☁️ **云部署**（推荐） | 24/7 永久在线，完全免费 | [DEPLOY.md](DEPLOY.md) |

**想让别人随时访问？** → **[查看云部署指南 →](DEPLOY.md)**

## 项目结构

```
qianhouduan/
├── backend/
│   ├── app.py              # Flask 应用主文件
│   ├── requirements.txt    # Python 依赖
│   └── messages.db        # SQLite 数据库（运行后自动生成）
├── frontend/
│   └── index.html         # 前端页面
└── README.md              # 项目说明
```

## 功能特性

✨ **核心功能**
- ✅ 发布留言（需要名字、邮箱和内容）
- ✅ 查看所有留言
- ✅ 删除留言
- ✅ 实时更新留言列表
- ✅ 相对时间显示（刚刚、1小时前等）

🎨 **界面特性**
- 现代化渐变设计
- 响应式布局（支持手机/平板/电脑）
- 平滑的动画和过渡效果
- 友好的用户提示

🔧 **技术栈**
- **后端**: Python Flask + SQLite
- **前端**: HTML5 + CSS3 + JavaScript (Fetch API)
- **通信**: RESTful API + JSON

## 安装和运行

### 1. 后端安装

首先确保已安装 Python 3.7+，然后执行以下命令：

```bash
# 进入后端目录
cd backend

# 创建虚拟环境（可选但推荐）
python -m venv venv

# 激活虚拟环境（Windows）
venv\Scripts\activate

# 或激活虚拟环境（Mac/Linux）
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 2. 启动后端服务

```bash
# 在后端目录中运行
python app.py
```

你应该看到类似的输出：
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

**保持此终端运行**，它会在后台监听请求。

### 3. 打开前端页面

在浏览器中打开：
```
file:///e:/研究生/qianhouduan/frontend/index.html
```

或者直接在项目文件夹中双击 `frontend/index.html` 文件。

## 使用方法

1. **发布留言**
   - 在左侧表单中填写名字、邮箱和内容
   - 点击"发送留言"按钮
   - 右侧列表会自动更新显示新留言

2. **查看留言**
   - 右侧显示所有留言，按时间倒序排列
   - 每条留言显示作者、邮箱、内容和发布时间

3. **删除留言**
   - 点击留言下方的"删除"按钮
   - 确认删除即可

## API 文档

### 基础 URL
```
http://127.0.0.1:5000/api
```

### 端点列表

#### 1. 获取所有留言
```
GET /messages
```
**响应示例：**
```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "name": "张三",
      "email": "zhangsan@example.com",
      "content": "这是一条留言",
      "created_at": "2024-01-15 10:30:00"
    }
  ]
}
```

#### 2. 添加留言
```
POST /messages
Content-Type: application/json

{
  "name": "李四",
  "email": "lisi@example.com",
  "content": "这是新的留言"
}
```
**响应示例：**
```json
{
  "success": true,
  "message": "留言添加成功",
  "id": 2
}
```

#### 3. 删除留言
```
DELETE /messages/{id}
```
**响应示例：**
```json
{
  "success": true,
  "message": "留言删除成功"
}
```

#### 4. 健康检查
```
GET /health
```
**响应示例：**
```json
{
  "status": "ok"
}
```

## 常见问题

### Q: 前端无法连接到后端？
A: 确保：
1. 后端服务正在运行（检查终端是否有错误）
2. 后端地址是否正确：`http://127.0.0.1:5000`
3. 检查浏览器控制台（F12）查看具体错误信息

### Q: 如何修改后端端口？
A: 编辑 `app.py` 的最后一行：
```python
app.run(debug=True, host='127.0.0.1', port=5000)  # 修改 5000 为你想要的端口
```
然后在前端 `index.html` 中对应修改 `API_URL`。

### Q: 数据会被保存吗？
A: 是的。所有留言都被保存在 `backend/messages.db` SQLite 数据库中。即使重启服务，数据也会保留。

### Q: 如何重置数据库？
A: 删除 `backend/messages.db` 文件，然后重启后端服务。新的空数据库会自动创建。

### Q: 如何应用到生产环境（让别人访问）？
A: 查看详细的 [**云部署指南**](DEPLOY.md)，使用 Render.com 可让你的应用 24/7 在线，完全免费！

或者快速选项：
- **同网络用户**：双击 `start_server.bat`，告诉他们你的 IP 地址
- **任何地方的人**：使用 ngrok （见 [DEPLOY.md](DEPLOY.md)）
- **专业方案**：部署到云服务器获得永久域名

- 🔐 添加用户认证系统
- 🖼️ 支持图片上传
- 💬 添加留言回复功能
- 🔍 添加搜索和分页
- 📧 集成邮件通知
- 🛡️ 添加内容审核功能
- 📱 创建移动应用版本

## ☁️ 云部署（推荐）

想让你的留言板 **24/7 永久在线**吗？

👉 **[点击查看完整的云部署指南（Render.com）→](DEPLOY.md)**

- ✅ 完全免费
- ✅ 永不需要自己管理服务器
- ✅ 自动 SSL 证书
- ✅ 一键部署更新

**部署检查清单：** [CHECKLIST.md](CHECKLIST.md)

## 许可证

MIT License（可自由使用、修改和分发）

---

**下一步：**
1. 🎯 [部署到云端](DEPLOY.md)
2. 📋 [部署前检查清单](CHECKLIST.md)
3. 🎉 分享你的网站地址给朋友！

祝你使用愉快！有问题欢迎反馈。
