# 火影忍者女性角色图库 - 一键部署包

## 🎯 你的专属部署信息

**GitHub用户名：** weidunpeng
**网站地址：** https://weidunpeng.github.io/naruto-female-gallery/

## 📁 包含文件

这个包包含所有需要的文件：
1. `index.html` - 主网站文件（已从 simple_gallery.html 重命名）
2. `README.md` - 项目说明文档
3. `favicon.ico` - 网站图标（可选）
4. `CNAME` - 自定义域名配置（可选）

## 🚀 一键部署步骤

### 步骤1：创建GitHub仓库
1. 登录 GitHub (https://github.com)
2. 点击右上角 "+" → "New repository"
3. 填写仓库信息：
   - Repository name: `naruto-female-gallery`
   - Description: `火影忍者女性角色精美图片图库`
   - 选择 Public
   - **不要**勾选 "Add a README file"（我们有自己的）
4. 点击 "Create repository"

### 步骤2：上传所有文件
创建仓库后，你会看到一个空仓库页面。选择以下任一方法上传：

#### 方法A：网页拖拽上传（推荐）
1. 在仓库页面，点击 "Add file" → "Upload files"
2. 将 `deploy_package` 文件夹中的所有文件拖到上传区域
3. 填写提交信息：`初始提交：火影忍者女性角色图库`
4. 点击 "Commit changes"

#### 方法B：使用Git命令行
```bash
# 克隆空仓库
git clone https://github.com/weidunpeng/naruto-female-gallery.git
cd naruto-female-gallery

# 复制所有文件
cp -r ../deploy_package/* .

# 添加并提交
git add .
git commit -m "初始提交：火影忍者女性角色图库"
git push origin main
```

### 步骤3：启用GitHub Pages
1. 进入仓库设置：Settings → Pages
2. 在 "Source" 部分：
   - 选择 "Deploy from a branch"
   - 分支选择 "main"
   - 文件夹选择 "/ (root)"
3. 点击 "Save"
4. 等待约1分钟

### 步骤4：访问你的网站
- 网址：https://weidunpeng.github.io/naruto-female-gallery/
- GitHub会在Pages设置页面显示绿色成功消息

## 🔧 文件说明

### 1. index.html
- 主网站文件
- 包含10个火影女性角色
- 响应式设计，支持手机/电脑
- 自动显示当前URL
- 可复制分享链接

### 2. README.md
- 项目介绍
- 部署说明
- 使用指南
- 许可证信息

### 3. 可选文件
- `CNAME`：如果你有自定义域名，可以添加
- `favicon.ico`：网站图标

## 🌐 访问测试

部署完成后，测试以下链接：

1. **主页面**：https://weidunpeng.github.io/naruto-female-gallery/
2. **直接访问index**：https://weidunpeng.github.io/naruto-female-gallery/index.html

## 🛠️ 自定义修改

### 修改网站内容
编辑 `index.html` 文件：
- 第150-200行：修改角色数据
- 第20-100行：修改样式颜色
- 第250-300行：修改JavaScript功能

### 添加更多角色
在 `index.html` 中找到 `characters` 数组，添加新对象：
```javascript
{
    name: "新角色名",
    japanese: "日文名",
    desc: "角色描述",
    tags: ["标签1", "标签2"]
}
```

### 更换图片
目前使用彩色占位符，你可以：
1. 找到在线图片URL
2. 替换 `card-img` 部分的背景颜色为 `background-image: url('图片链接')`
3. 或添加真实的 `<img>` 标签

## 📱 移动端优化

网站已支持：
- ✅ 手机屏幕适配
- ✅ 触摸操作友好
- ✅ 快速加载
- ✅ 离线访问（可保存为PWA）

## 🔍 SEO优化建议

1. 在GitHub仓库描述中添加关键词
2. 分享到社交媒体时使用 #火影忍者 #Naruto 标签
3. 邀请朋友访问增加流量

## 🚨 故障排除

### 问题：显示404错误
- 等待2-3分钟让GitHub部署完成
- 检查文件名是否为 `index.html`（全小写）
- 确认文件在仓库根目录

### 问题：样式不显示
- 清除浏览器缓存：Ctrl+F5
- 检查控制台错误：F12 → Console
- 确保CSS代码完整

### 问题：GitHub Pages未启用
- 确认仓库为Public
- 检查Settings → Pages配置
- 查看Actions标签是否有部署错误

## 📞 获取帮助

如果遇到问题：
1. 检查本指南
2. 查看GitHub文档：https://docs.github.com/pages
3. 提交Issue到仓库
4. 联系维护者

## 🎉 完成！

你的网站将在以下地址永久可用：
**https://weidunpeng.github.io/naruto-female-gallery/**

分享这个链接给朋友，展示你的火影忍者图库！

---
**部署时间**：2026-04-17 11:01 GMT+8
**维护者**：OpenClaw助手
**状态**：等待部署 🚀