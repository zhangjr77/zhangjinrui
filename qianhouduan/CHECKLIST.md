# ✅ 云部署检查清单

## 部署前检查

- [ ] `Procfile` 文件已创建
- [ ] `runtime.txt` 文件已创建  
- [ ] `requirements.txt` 包含所有依赖
- [ ] `backend/app.py` 使用 `os.environ.get('PORT', 5000)` 读取端口
- [ ] `.gitignore` 文件已创建（防止上传虚拟环境和数据库）
- [ ] 所有代码测试无误（本地能正常运行）

## GitHub 操作

- [ ] 创建 GitHub 账号
- [ ] 创建新仓库（名称：messageboard）
- [ ] 配置 git 用户名和邮箱：
  ```powershell
  git config --global user.name "Your Name"
  git config --global user.email "your.email@example.com"
  ```
- [ ] 初始化本地仓库并推送代码
- [ ] 确认代码已上传到 GitHub（https://github.com/YOUR_USERNAME/messageboard）

## Render 部署

- [ ] 注册 Render 账号
- [ ] 授权 Render 访问 GitHub
- [ ] 创建 Web Service
- [ ] 配置启动命令：`cd backend && gunicorn app:app`
- [ ] 选择免费实例类型
- [ ] 启用自动部署
- [ ] 等待部署完成（通常需要 2-5 分钟）

## 部署后验证

- [ ] 访问生成的 URL（https://messageboard-abc123.onrender.com）
- [ ] 页面正常加载
- [ ] 可以发布新留言
- [ ] 留言能正常显示
- [ ] 所有留言数据正常保存

## 常见部署问题处理

### 部署失败

1. 检查 Render Dashboard 中的 "Logs" 标签
2. 常见错误：
   - ❌ 缺少 `Procfile` → ✅ 创建文件
   - ❌ 启动命令错误 → ✅ 检查 Start Command
   - ❌ 依赖缺失 → ✅ 更新 `requirements.txt`
3. 修复后推送到 GitHub，Render 会自动重新部署

### 应用暂停

- 免费版 15 天无访问会自动暂停
- 解决：点击 "Wake Up" 按钮在 Dashboard 中

### 访问慢

- 首次访问会比较慢（冷启动）
- 之后会变快

## 更新代码

```powershell
git add .
git commit -m "描述你做了什么改变"
git push origin main
```
→ Render 自动部署新版本（通常 30 秒内）

## 下一步

- 🎯 邀请朋友使用你的留言板
- 📝 分享你的 URL
- ✨ 继续添加新功能

---

**问题？** 查看 [DEPLOY.md](DEPLOY.md) 获取详细指南或参考 Render 官方文档
