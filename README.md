# 技术栈全书

一套基于 MkDocs 与 Material for MkDocs 的分卷技术教材。覆盖计算机系统、网络、存储、虚拟化、数据库、分布式中间件、软件架构与系统设计、容器与编排、前端工程、后端工程、人工智能系统、混沌工程、可靠性治理、软件测试、DevOps、编程语言、信息安全与密码学、API 设计与集成架构、企业应用与业务系统、UI/UX 与交互设计，以及可观测性与运维工程。

**当前规模**：24 卷、96 编、480 章；每卷独立成书，按「扉页—目录—知识地图—章」组织。每章配 4 张 Mermaid 图（主链路、状态机、时序图、权衡图），卷首页、总目、首页与阅读路径另有结构图。

> 这不是「一个 Web 应用的全栈链路」。每类技术栈都有自己的第一性原理、机制拆解、工程权衡、故障边界、实验和术语体系。

## 快速开始

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

打开 `http://127.0.0.1:8000`。构建静态站点：

```bash
mkdocs build --strict
```

产物位于 `site/`。

## 项目结构

```
fullstack-knowledge-blog/
├── mkdocs.yml
├── requirements.txt
├── scripts/
│   └── generate_articles.py   # 生成 24 卷 / 480 章并重写 nav 与站点页面
└── docs/
    ├── index.md               # 首页
    ├── catalog.md             # 书库总目
    ├── learning-path.md       # 多角色阅读路径
    ├── about.md               # 关于本书系
    ├── guide/                 # 编写规范与章节模板
    ├── assets/
    │   ├── css/extra.css
    │   └── javascripts/mermaid.min.js   # 本地 Mermaid 11 运行时
    └── books/
        ├── systems/           # 第 I 卷  计算机系统基础
        ├── network/           # 第 II 卷 计算机网络
        ├── storage/           # 第 III 卷 存储系统
        ├── virtualization/    # 第 IV 卷 虚拟化与云基础设施
        ├── database/          # 第 V 卷 数据库系统
        ├── middleware/        # 第 VI 卷 分布式中间件
        ├── containers/        # 第 VII 卷 容器与编排
        ├── frontend/          # 第 VIII 卷 前端工程
        ├── backend/           # 第 IX 卷 后端工程
        ├── reliability/       # 第 X 卷 可靠性、安全与平台治理
        ├── ai/                # 第 XI 卷 人工智能系统
        ├── chaos/             # 第 XII 卷 混沌工程
        ├── architecture/      # 第 XIII 卷 软件架构与系统设计
        ├── engineering/       # 第 XIV 卷 软件工程与研发方法论
        ├── data/              # 第 XV 卷 数据工程与数据平台
        ├── language/          # 第 XVI 卷 编程语言与编译技术
        ├── testing/           # 第 XVII 卷 软件测试与质量工程
        ├── devops/            # 第 XVIII 卷 DevOps 与研发效能
        ├── security/          # 第 XIX 卷 信息安全与密码学
        ├── api/               # 第 XX 卷 API 设计与集成架构
        ├── enterprise/        # 第 XXI 卷 企业应用与业务系统
        ├── ux/                # 第 XXII 卷 UI/UX 与交互设计
        ├── observability/     # 第 XXIII 卷 可观测性与运维工程
        └── agents/            # 第 XXIV 卷 AI Agent 与智能应用工程
```

每个卷目录包含：

- `index.md`：卷扉页、目录、知识地图、实验环境、术语预览
- `ch01.md` … `ch20.md`：按四编组织的二十章

## 章节结构

章节有两种形态，由 `scripts/content/` 是否收录该章决定。

**已重写卷（教学形态）**：每一章的内容单独撰写，按下面的顺序讲完一个具体问题：

1. 章内导航
2. 先看一个具体问题（真实现象，不是定义）
3. 四个概念先说清
4. 为什么需要它
5. 它是怎么工作的（本章自己的机制链路图 + 分步解释）
6. 跑一遍看结果（可执行命令 + 逐条解读）
7. 三个必须写进设计文档的权衡
8. 三个常见误解
9. 十分钟实验
10. 自测（折叠答案）
11. 小结与下一章衔接

**待迁移卷（模板形态）**：仍按旧模板生成（心智模型、五视角拆解、参数表、状态图与时序图）。内容与章节标题的贴合度较低，正在逐卷替换为教学形态。

`mkdocs.yml` 通过 `pymdownx.superfences` 的 `custom_fences` 把 `mermaid` 代码块交给 Material 渲染；生成脚本会在重写导航时自动补上这段配置。节点标签由 `mlabel()` / `_mtext()` 清洗，不硬编码颜色，深浅色外观由主题接管。

Material 默认从 `unpkg.com` 动态加载 Mermaid，本项目改为把 Mermaid 11 的 UMD 构建放在 `docs/assets/javascripts/mermaid.min.js`，并通过 `extra_javascript` 提前加载：全局 `mermaid` 存在时主题不再请求 CDN，离线也能渲染。升级运行时只需替换该文件；若删除它，站点会退回 CDN 加载方式。

## 批量生成

```bash
python3 scripts/generate_articles.py
mkdocs build --strict
```

脚本会：

- 清理旧版 `frontend/`、`backend/`、`database/`、`deployment/`、`engineering/` 目录；
- 重建 `docs/books/` 下全部卷与章；
- 生成首页、书库总目、阅读路径、关于页、编写规范、章节模板；
- 重写 `mkdocs.yml` 的站点标题与嵌套导航，并保证 Mermaid 的 `custom_fences` 配置存在；
- 为每章生成四张 Mermaid 图，为卷首页、总目、首页与阅读路径生成结构图；
- 追加书系专用 CSS 与 Mermaid 图样式；
- 更新本 README。

数据结构在脚本的 `BOOKS` 中：每卷包含 `scope`、`model`、`pipeline`、`lenses`、`params`、`examples`、`pitfalls`、`labs`、`terms`、`tools`、`prereq`、`outcomes` 与四编章节表。新增章节只需往对应 `parts` 追加标题，重跑脚本即可。

## 扩展方法

| 想做的事 | 改动位置 |
| --- | --- |
| 新增一章 | 对应卷 `parts` 的章节列表 |
| 调整每编章节数 | `flat_chapters` 与 `render_nav` 的编号逻辑 |
| 新增一卷 | `BOOKS` 追加 `V(...)` 元数据 |
| 改章节结构 | `CHAPTER` 模板 |
| 改卷首页 | `BOOK_INDEX` 模板 |
| 改站点页面 | `HOME` / `CATALOG` / `LEARNING_PATH` / `ABOUT` / `GUIDE` |
| 改章内图表 | `diagram_pipeline` / `diagram_state` / `diagram_sequence` / `diagram_tradeoff` |
| 改卷首页、总目图表 | `diagram_book_map` / `diagram_parts` / `diagram_catalog` |
| 改标签清洗规则 | `mlabel` |
| 改导航 | `render_nav` |
| 改样式 | `docs/assets/css/extra.css` 或脚本中的 CSS 追加块 |

## 构建检查清单

- [ ] `mkdocs build --strict` 无警告
- [ ] 24 卷、96 编、480 章均出现在导航
- [ ] 卷首页目录与章号一致
- [ ] 每章上一章/下一章链接正确
- [ ] 跨卷相对路径可解析
- [ ] `mkdocs.yml` 含 `mermaid` 的 `custom_fences`，构建产物中 `pre class="mermaid"` 数量与图表数一致
- [ ] 抽查每类 Mermaid 图（flowchart / stateDiagram-v2 / sequenceDiagram）在浏览器里能渲染
- [ ] 旧版单篇栏目已清理
- [ ] 生成脚本重复运行结果一致
