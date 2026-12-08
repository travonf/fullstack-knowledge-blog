# 技术栈全书

一套基于 MkDocs 与 Material for MkDocs 的分卷技术教材。覆盖计算机系统、网络、存储、虚拟化、数据库、分布式中间件、软件架构与系统设计、容器与编排、前端工程、后端工程、人工智能系统、混沌工程与可靠性治理。

**当前规模**：18 卷、72 编、360 章；每卷独立成书，按「扉页—目录—知识地图—章」组织。每章配 4 张 Mermaid 图（主链路、状态机、时序图、权衡图），卷首页、总目、首页与阅读路径另有结构图。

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
│   └── generate_articles.py   # 生成 18 卷 / 360 章并重写 nav 与站点页面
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
        └── devops/            # 第 XVIII 卷 DevOps 与研发效能
```

每个卷目录包含：

- `index.md`：卷扉页、目录、知识地图、实验环境、术语预览
- `ch01.md` … `ch20.md`：按四编组织的二十章

## 章节结构

每章固定包含：

1. 章内导航
2. 本章要解决什么
3. 心智模型
4. 机制拆解（五个视角）
5. 关键参数与工程权衡
6. 可追踪的最小例子
7. 故障边界与反模式
8. 工程检查清单
9. 动手实验
10. 常见误区
11. 练习题与答案要点
12. 小结
13. 术语表
14. 延伸阅读与版本说明

每章另嵌入四张图，位置与正文严格对应：

| 图 | 类型 | 对应小节 |
| --- | --- | --- |
| 主链路图 | `flowchart LR` | 心智模型，粗线标出本章所在的一段 |
| 状态生命周期图 | `stateDiagram-v2` | 机制拆解，三种变体按章轮换 |
| 执行与失败时序图 | `sequenceDiagram` | 最小例子，覆盖超时、重放与恢复 |
| 权衡图 | `flowchart TD/LR` | 参数权衡，分层／代价转移／排障顺序／五视角四选一 |

`mkdocs.yml` 通过 `pymdownx.superfences` 的 `custom_fences` 把 `mermaid` 代码块交给 Material 渲染；生成脚本会在重写导航时自动补上这段配置。节点标签由 `mlabel()` 清洗，不硬编码颜色，深浅色外观由主题接管。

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
- [ ] 18 卷、72 编、360 章均出现在导航
- [ ] 卷首页目录与章号一致
- [ ] 每章上一章/下一章链接正确
- [ ] 跨卷相对路径可解析
- [ ] `mkdocs.yml` 含 `mermaid` 的 `custom_fences`，构建产物中 `pre class="mermaid"` 数量与图表数一致
- [ ] 抽查每类 Mermaid 图（flowchart / stateDiagram-v2 / sequenceDiagram）在浏览器里能渲染
- [ ] 旧版单篇栏目已清理
- [ ] 生成脚本重复运行结果一致
