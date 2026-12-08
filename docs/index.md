---
title: 首页
description: 技术栈全书：计算机系统、网络、存储、虚拟化、数据库、中间件、软件架构、容器、前端、后端、人工智能、混沌工程与可靠性治理的分卷教材
date: 2026-12-07
tags:
  - 站内
  - 总览
---

<div class="lz-hero" markdown="1">
# 技术栈全书

## 不是「全栈速成」，而是 18 条技术栈的系统拆解

从机器指令、网络包、磁盘块、虚拟机、查询计划，一路写到组件状态、服务不变量、架构边界、容器编排、模型训练与推理服务，再用受控故障实验反向验证这些承诺，最后落到线上治理。每卷独立成书，按编和章组织。

<span class="lz-meta">18 卷 · 72 编 · 360 章 · 按书编写</span>
</div>

## 这套书解决什么问题

之前那版把「全栈」理解成从浏览器到数据库的一条 Web 请求链，范围太窄。现在的结构按**技术栈本身**划分：每一卷有自己的第一性原理、分层模型、核心机制、工程权衡、故障边界、实验方法和术语体系。

| 维度 | 旧版 | 现在 |
| --- | --- | --- |
| 组织单位 | 单篇入门短文 | 卷 → 编 → 章 → 节 |
| 覆盖范围 | Web 请求链 | 计算、网络、存储、虚拟化、数据、中间件、架构、容器、前后端、人工智能、混沌工程、治理 |
| 内容深度 | 类比 + 最小例子 | 心智模型 + 机制拆解 + 参数权衡 + 故障模式 + 实验 |
| 阅读方式 | 线性列表 | 每卷独立目录，卷间有依赖图和多角色路线 |

## 技术栈全景

```mermaid
flowchart TD
    subgraph BASE [底层机制]
        SYS["计算机系统基础"]
        NET["计算机网络"]
        STO["存储系统"]
    end
    subgraph PLAT [平台与运行]
        VIR["虚拟化与云基础设施"]
        CT["容器与编排"]
    end
    subgraph DATA [数据与集成]
        DB["数据库系统"]
        MW["分布式中间件"]
    end
    subgraph APP [应用与交付]
        AD["软件架构与系统设计"]
        FE["前端工程"]
        BE["后端工程"]
    end
    subgraph INTELL [智能系统]
        AI["人工智能系统"]
    end
    subgraph VERIFY [韧性与实验]
        CE["混沌工程"]
    end
    GOV["可靠性 · 安全 · 平台治理"]
    BASE --> PLAT
    BASE --> DATA
    PLAT --> APP
    DATA --> APP
    BASE --> INTELL
    PLAT --> INTELL
    DATA --> INTELL
    INTELL --> APP
    AD --> FE
    AD --> BE
    PLAT --> VERIFY
    DATA --> VERIFY
    APP --> VERIFY
    VERIFY --> GOV
    GOV -.-> BASE
    GOV -.-> PLAT
    GOV -.-> DATA
    GOV -.-> INTELL
    GOV -.-> VERIFY
    GOV -.-> APP
```

18 卷分六组：底层机制提供资源与语义，平台组把资源池化，数据组处理状态与集成，智能组把数据、算力与反馈闭环组织成模型系统，应用组先由架构决策确定边界、再交给前后端实现，韧性与实验组用受控故障反向验证前面各层的承诺；治理卷横切全部。每一章都配有主链路、状态、时序与权衡图，用来把「机制在哪一段」画出来。

## 18 卷入口

<div class="lz-grid">
<a class="lz-card" href="books/systems/index.md">
  <h3>第 I 卷 · 计算机系统基础</h3>
  <p>从晶体管抽象到进程与内核。硬件、编译、进程、内存、文件与 I/O 组成的单机计算底座。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/network/index.md">
  <h3>第 II 卷 · 计算机网络</h3>
  <p>从比特流到全球路由。链路、网络、传输、应用与自治系统之间的协议协作。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/storage/index.md">
  <h3>第 III 卷 · 存储系统</h3>
  <p>从介质到持久数据。介质、块层、文件系统、阵列、分布式存储与数据保护。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/virtualization/index.md">
  <h3>第 IV 卷 · 虚拟化与云基础设施</h3>
  <p>从一台物理机到资源池。Hypervisor、虚拟机、设备直通、资源池、镜像与多租户。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/database/index.md">
  <h3>第 V 卷 · 数据库系统</h3>
  <p>从关系模型到分布式事务。关系模型、查询优化、索引、事务、日志、复制与分区。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/middleware/index.md">
  <h3>第 VI 卷 · 分布式中间件</h3>
  <p>从一次调用到全局协调。服务通信、异步消息、协调、数据访问与流量治理。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/containers/index.md">
  <h3>第 VII 卷 · 容器与编排</h3>
  <p>从进程隔离到声明式平台。Linux 隔离机制、OCI 镜像、容器运行时、Kubernetes 与平台工程。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/frontend/index.md">
  <h3>第 VIII 卷 · 前端工程</h3>
  <p>从文档模型到应用平台。浏览器架构、语言运行时、组件模型、构建工具链与体验工程。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/backend/index.md">
  <h3>第 IX 卷 · 后端工程</h3>
  <p>从网络字节到领域不变量。运行时、网络服务、数据访问、领域逻辑、集成与质量保障。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/reliability/index.md">
  <h3>第 X 卷 · 可靠性、安全与平台治理</h3>
  <p>从能运行到敢交付。指标日志追踪、身份与密钥、CI/CD、韧性工程、SRE 与治理。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/ai/index.md">
  <h3>第 XI 卷 · 人工智能系统</h3>
  <p>从数据表示到模型服务。表示学习、模型结构、训练系统、推理服务、RAG 与 Agent、评测与安全治理。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/chaos/index.md">
  <h3>第 XII 卷 · 混沌工程</h3>
  <p>从稳态假设到受控故障实验。可观测性、故障注入、实验平台、安全护栏与韧性治理。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/architecture/index.md">
  <h3>第 XIII 卷 · 软件架构与系统设计</h3>
  <p>从需求约束到可演进的系统边界。质量属性、模块边界、领域建模、分布式拆分、容量规划与架构治理。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/engineering/index.md">
  <h3>第 XIV 卷 · 软件工程与研发方法论</h3>
  <p>从需求到交付，从个人手艺到团队协作。生命周期、过程模型、需求与产品、敏捷与看板、建模与设计、代码质量与研发治理。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/data/index.md">
  <h3>第 XV 卷 · 数据工程与数据平台</h3>
  <p>从业务数据到数据资产，从离线计算到实时计算。采集与入湖、存储分层、批流计算、质量与口径、血缘与治理、OLAP 查询加速。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/language/index.md">
  <h3>第 XVI 卷 · 编程语言与编译技术</h3>
  <p>从语言语法到运行时，从源代码到机器指令。语言形式与语义、类型系统、编译前端、中间表示与优化、运行时与内存管理、主流语言实现。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/testing/index.md">
  <h3>第 XVII 卷 · 软件测试与质量工程</h3>
  <p>从代码正确性到系统质量保障。测试分层与用例设计、测试替身与契约、自动化与流水线、性能与安全测试、质量门禁与缺陷治理。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/devops/index.md">
  <h3>第 XVIII 卷 · DevOps 与研发效能</h3>
  <p>从代码提交到自动化交付，从持续集成到持续运营。版本管理与协作流、持续集成与流水线、基础设施即代码、GitOps 与部署、制品晋级与发布策略、效能度量。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
</div>

## 怎么开始

- 想看完整目录：[书库总目](catalog.md)
- 想按角色选路线：[阅读路径](learning-path.md)
- 想理解编写方式：[关于本书系](about.md)
- 想新增一章：[章节编写规范](guide/index.md)

!!! tip "推荐起点"
    如果没有明确目标，从 [第 I 卷 · 计算机系统基础](books/systems/index.md) 开始。它提供后续各卷反复使用的分层、状态、边界与故障域语言；想直奔智能系统，也可以按 [智能应用轨](learning-path.md) 跳读。

## 全书统一章法

每一章都包含：章内导航、心智模型、机制拆解、参数权衡、最小例子、故障边界、工程检查清单、动手实验、常见误区、练习与答案、小结、术语表、延伸阅读。章节之间用上一章/下一章连接，卷与卷之间用并行阅读链接交叉引用。
