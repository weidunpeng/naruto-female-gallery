# 火影忍者女性角色图库

![火影忍者](https://img.shields.io/badge/动漫-火影忍者-orange)
![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-在线-blue)
![状态](https://img.shields.io/badge/状态-待部署-yellow)

**专属部署版 for weidunpeng**

## 🌐 网站信息

- **GitHub用户**: weidunpeng
- **仓库名称**: naruto-female-gallery
- **网站地址**: https://weidunpeng.github.io/naruto-female-gallery/
- **部署状态**: 等待上传

## 🎯 项目简介

这是一个展示火影忍者女性角色精美图片的单页网站，专为GitHub用户 `weidunpeng` 定制部署。

### 包含角色
1. **春野樱** (Haruno Sakura) - 第七班医疗忍者
2. **日向雏田** (Hyūga Hinata) - 日向一族大小姐
3. **纲手** (Tsunade) - 第五代火影
4. **照美冥** (Mei Terumi) - 第五代水影
5. **手鞠** (Temari) - 砂隐村忍者
6. **天天** (Tenten) - 忍具专家
7. **山中井野** (Yamanaka Ino) - 山中一族
8. **香燐** (Karin) - 漩涡一族
9. **小南** (Konan) - 晓组织成员
10. **御手洗红豆** (Mitarashi Anko) - 特别上忍

## 🚀 快速部署

### 步骤1：创建GitHub仓库
1. 登录 GitHub (https://github.com)
2. 点击右上角 "+" → "New repository"
3. 填写信息：
   - Repository name: `naruto-female-gallery`
   - Description: `火影忍者女性角色精美图片图库`
   - 选择 Public
   - **不要**勾选 "Add a README file"
4. 点击 "Create repository"

### 步骤2：上传文件
创建仓库后，上传以下文件：
1. `index.html` - 主网站文件（已重命名）
2. `README.md` - 本说明文件

**上传方法**：
- 在仓库页面点击 "Add file" → "Upload files"
- 拖拽文件到上传区域
- 填写提交信息：`初始提交：火影忍者女性角色图库`
- 点击 "Commit changes"

### 步骤3：启用GitHub Pages
1. 进入仓库设置：Settings → Pages
2. 在 "Source" 部分：
   - 选择 "Deploy from a branch"
   - 分支选择 "main"
   - 文件夹选择 "/ (root)"
3. 点击 "Save"
4. 等待约1分钟部署完成

### 步骤4：访问网站
- 网址：https://weidunpeng.github.io/naruto-female-gallery/
- 首次访问可能需要等待几分钟

## 📁 文件结构

```
naruto-female-gallery/
├── index.html              # 主网站文件（已重命名）
├── README.md              # 项目说明
└── .gitignore            # Git忽略文件（可选）
```

## ✨ 功能特性

- 🎨 **精美设计**：深色主题，渐变色彩
- 📱 **响应式**：适配手机、平板、电脑
- 🔍 **角色展示**：10个主要女性角色
- 📋 **信息完整**：中文名、日文名、描述、标签
- 🚀 **快速加载**：单文件，无需外部依赖
- 🔗 **专属URL**：https://weidunpeng.github.io/naruto-female-gallery/

## 🛠️ 技术栈

- **HTML5** - 页面结构
- **CSS3** - 样式设计（Flexbox、Grid、CSS变量）
- **JavaScript** - 动态交互
- **GitHub Pages** - 免费托管

## 🔧 自定义修改

### 修改角色信息
编辑 `index.html` 中的 `characters` 数组（约第250行）：
```javascript
const characters = [
    {
        name: "角色名",
        japanese: "日文名",
        description: "角色描述",
        tags: ["标签1", "标签2"]
    },
    // ... 其他角色
];
```

### 修改网站样式
编辑 `index.html` 中的 `<style>` 部分（第10-150行）：
- 修改 `:root` 中的颜色变量
- 调整字体、间距、动画效果

### 添加更多功能
可以在 `</script>` 标签前添加新的JavaScript功能。

## 📱 移动端支持

网站已优化移动端体验：
- 触摸友好的按钮和卡片
- 自适应布局
- 快速加载
- 离线访问支持

## 🔍 SEO优化

网站已包含：
- 语义化HTML标签
- 响应式meta标签
- 描述性标题和内容
- 社交媒体分享优化

## 🚨 故障排除

### 问题：显示404错误
1. 等待2-3分钟让GitHub部署完成
2. 检查文件名是否为 `index.html`（全小写）
3. 确认文件在仓库根目录
4. 清除浏览器缓存后重试

### 问题：样式不显示
1. 检查CSS代码是否完整
2. 查看浏览器控制台错误（F12 → Console）
3. 确保网络连接正常

### 问题：GitHub Pages未启用
1. 确认仓库为Public
2. 检查Settings → Pages配置
3. 查看Actions标签是否有部署错误

## 📄 许可证

### 代码部分
MIT License - 可以自由使用、修改、分发

### 内容部分
- 火影忍者版权归岸本齐史/集英社所有
- 网站内容仅供学习和欣赏使用
- 禁止商业用途

## 🤝 贡献

欢迎提交改进：
1. Fork 本仓库
2. 创建特性分支
3. 提交更改
4. 推送分支
5. 创建Pull Request

## 📞 支持

如有问题：
1. 查看本README文件
2. 检查GitHub Pages文档
3. 提交Issue到本仓库
4. 联系维护者

## 🎉 完成部署后

你的网站将永久可用：
**https://weidunpeng.github.io/naruto-female-gallery/**

分享给朋友，展示你的火影忍者图库！

---

**部署信息**：
- 用户名：weidunpeng
- 仓库：naruto-female-gallery
- 生成时间：2026-04-17 11:01 GMT+8
- 状态：✅ 文件已准备就绪
- 下一步：上传到GitHub并启用Pages

**提示**：将此 `index.html` 文件上传到GitHub仓库根目录即可。