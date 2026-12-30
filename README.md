<div align="center">

<img src="./docs/img/logo.png" width="110" alt="站点 Logo" />

# CinnamoFan

**厦门大学马来西亚分校 · 计算机科学与技术**

[![网站](https://img.shields.io/badge/%E7%BD%91%E7%AB%99-%E5%9C%A8%E7%BA%BF%E8%AE%BF%E9%97%AE-2ea44f?style=flat-square)](https://ryan1702.github.io/cinnamofan/)
[![部署](https://github.com/Ryan1702/cinnamofan/actions/workflows/PublishMySite.yml/badge.svg)](https://github.com/Ryan1702/cinnamofan/actions/workflows/PublishMySite.yml)
[![MkDocs](https://img.shields.io/badge/MkDocs-Material-526CFE?style=flat-square)](https://squidfunk.github.io/mkdocs-material/)
[![许可](https://img.shields.io/badge/%E5%86%85%E5%AE%B9-CC%20BY%204.0-lightgrey?style=flat-square)](https://creativecommons.org/licenses/by/4.0/deed.zh)

肉桂凡卷 · 吴悠凡的个人学习站点 —— 算法大全模板 · 零基础 C++ 教学课件

### [👉 在线访问](https://ryan1702.github.io/cinnamofan/)

</div>

---

## 📖 这是什么

用 [MkDocs](https://www.mkdocs.org/) + [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) 搭建的静态站点，收录按六大板块系统整理并统一格式化的 95 篇算法竞赛模板，以及全新重制的 45 讲（共 1,939 页，含先导篇 `Pre-01`–`Pre-05` 与正课 `01`–`40`）C++17 算法教学课件（同时提供在线浏览 PDF 与下载 PPTX）。历史旧资料仍完整保留在仓库的 `archive/` 目录中，仅从网页下架。

推送到 `main` 分支后，GitHub Actions 会自动构建并发布到 `gh-pages` 分支，站点实时更新。

## 🗂 内容板块

| 板块 | 内容 | 入口 |
| :--- | :--- | :--- |
| **算法大全** | 95 篇 C++ 算法竞赛模板（基础算法 / 动态规划 / 数据结构 / 字符串 / 数学 / 图论），统一规范排版 | [进入](https://ryan1702.github.io/cinnamofan/algorithms/) |
| **教学资料** | 全套 45 讲（共 1,939 页）C++17 算法教学课件（含先导篇 `Pre-01`–`Pre-05` 与正课 `01`–`40`），支持网页在线浏览 PDF 与下载可编辑 PPTX | [进入](https://ryan1702.github.io/cinnamofan/teaching/) |
| **个人介绍** | 学习经历、专业技能、竞赛奖项、个人喜好 | [进入](https://ryan1702.github.io/cinnamofan/about/) |

## 🛠 技术栈

- **MkDocs 1.6** + **Material for MkDocs 9** —— 静态站点生成与主题
- **KaTeX** —— 数学公式渲染
- **GitHub Actions** —— 推送即自动构建部署
- **GitHub Pages** —— 托管在 `gh-pages` 分支
- 支持浅色 / 深色双模式、全文搜索、代码一键复制

## 📁 目录结构

```text
cinnamofan/
├── mkdocs.yml                  # 站点配置与导航
├── PPTX_DESIGN_SPEC.md         # 独立通用 PPTX 视觉与排版规范（仅存仓库，不发布至网页）
├── docs/                       # 网站发布内容
│   ├── index.md                # 首页
│   ├── about.md                # 个人介绍
│   ├── css/custom.css          # 自定义样式
│   ├── img/                    # 图片资源
│   ├── algorithms/             # 算法大全（95 篇模板，六大板块）
│   └── teaching/courseware/    # 新版 C++ 算法课程课件（45 讲 PDF + PPTX，共 1,939 页）
├── archive/                    # 已下架的历史旧文件（不参与建站）
│   ├── in-school/              # 原课内学习
│   ├── out-school/             # 原课外学习（C++ / 题解 / 旧索引）
│   └── teaching/               # 原教学资料（含旧 ppt/、PDF/LaTeX、考题等）
├── scripts/                    # 课程 PPTX 生成与 11 项自动化体检工具
├── .github/
│   ├── workflows/              # 自动部署工作流
│   └── social-preview.png      # 分享链接缩略图
├── overrides/
│   └── 404.html                # 自定义 404 页面模板
└── .gitignore
```

> `PPTX_DESIGN_SPEC.md`、`archive/` 与 `scripts/` 仅保存在 GitHub 仓库中，不参与建站发布，网页端只展示最新课件与算法模板。

## 🚀 本地预览

```bash
# 1. 安装依赖
pip install "mkdocs<2.0" mkdocs-material

# 2. 启动本地服务
mkdocs serve          # 打开 http://127.0.0.1:8000

# 3. 只构建不启动
mkdocs build
```

## ⚙️ 部署

```bash
git add .
git commit -m "更新内容"
git push origin main   # 推送后自动触发 Actions → gh-pages
```

部署状态见上方徽章，或查看 [Actions 记录](https://github.com/Ryan1702/cinnamofan/actions)。

## 📄 许可协议

| 范围 | 协议 |
| :--- | :--- |
| 文字内容、笔记、讲义 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh) —— 转载请注明出处 |
| 站点代码与配置 | [MIT](./LICENSE) |

---

<div align="center">

Made with ☕ by [Ryan1702](https://github.com/Ryan1702)

Powered by [MkDocs Material](https://squidfunk.github.io/mkdocs-material/)

</div>
