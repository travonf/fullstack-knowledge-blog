---
title: 首页
description: 技术栈全书：计算机系统、网络、存储、虚拟化、数据库、中间件、软件架构、容器、前端、后端、人工智能、混沌工程、可靠性治理、信息安全、API 设计与集成架构、企业应用与业务系统、UI/UX 与交互设计、可观测性与运维工程、AI Agent 与智能应用工程的分卷教材
date: 2026-12-07
tags:
  - 站内
  - 总览
---

<div class="lz-hero" markdown="1">
# 技术栈全书

## 不是「全栈速成」，而是 24 条技术栈的系统拆解

从机器指令、网络包、磁盘块、虚拟机、查询计划，一路写到组件状态、服务不变量、架构边界、容器编排、模型训练与推理服务，再用受控故障实验反向验证这些承诺，最后落到线上治理。每卷独立成书，按编和章组织。

<span class="lz-meta">24 卷 · 96 编 · 480 章 · 按书编写</span>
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
    subgraph INTEG [接口与集成]
        API["API 设计与集成架构"]
    end
    subgraph ENTAPP [业务应用]
        ENT["企业应用与业务系统"]
    end
    subgraph UXDES [体验与交互]
        UX["UI/UX 与交互设计"]
    end
    subgraph OBSRV [可观测与运维]
        OBS["可观测性与运维工程"]
    end
    subgraph AGENT [智能体与编排]
        AGT["AI Agent 与智能应用工程"]
    end
    SEC["信息安全与密码学"]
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
    BASE -.-> SEC
    PLAT -.-> SEC
    DATA -.-> SEC
    APP -.-> SEC
    AD --> API
    BE --> API
    MW --> API
    API --> GOV
    GOV -.-> API
    SEC -.-> API
    SEC -.-> GOV
    BE --> ENT
    DB --> ENT
    API --> ENT
    ENT --> GOV
    GOV -.-> ENT
    SEC -.-> ENT
    FE -.-> UX
    ENT -.-> UX
    UX --> GOV
    GOV -.-> UX
    SEC -.-> UX
    BE -.-> OBS
    CT -.-> OBS
    MW -.-> OBS
    ENT -.-> OBS
    UX -.-> OBS
    OBS --> GOV
    GOV -.-> OBS
    SEC -.-> OBS
    INTELL -.-> AGT
    BE -.-> AGT
    API -.-> AGT
    OBS -.-> AGT
    UX -.-> AGT
    AGT --> GOV
    GOV -.-> AGT
    SEC -.-> AGT
```

24 卷分十二组：底层机制提供资源与语义，平台组把资源池化，数据组处理状态与集成，智能组把数据、算力与反馈闭环组织成模型系统，应用组先由架构决策确定边界、再交给前后端实现，韧性与实验组用受控故障反向验证前面各层的承诺；安全组把保密、完整、身份与授权作为横切约束，向下依赖密码学原语、向上约束每次访问的判定；集成组把接口风格、描述文件、网关、事件通道与企业集成组织成跨系统协作层，专门处理「两份代码如何长期对得上」；业务应用组把 ERP、CRM、SCM、MES、工作流、低代码、多租户与计费订单支付组织成直接承载业务结果的一层，专门处理「技术能力怎样被业务规则、组织权限与资金流约束住」；体验与交互组把用户研究、信息架构、交互状态、视觉规范、设计系统、响应式与无障碍、原型评估组织成最靠近人的一层，专门处理「一个真实的人能不能把事办成、办错能不能挽回」；可观测与运维组把指标、日志、追踪、采集管道、检索后端、持续剖析、服务目标与事件响应组织成横切所有运行层的一层，专门处理「系统正在发生什么、凭什么这么说」；智能体与编排组把上下文工程、检索增强、工具调用、运行时与协作、记忆、评估观测以及 MCP、A2A 与工作流组织成「把模型输出变成可追责动作」的一层，专门处理「自主执行到哪一步必须停下来等人确认」；治理卷横切全部。全书各卷均已改写为教学形态：从具体问题开场，讲清四个概念、机制步骤、可运行例子、权衡、误解、实验与自测，答案折叠可自证。

## 24 卷入口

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
<a class="lz-card" href="books/security/index.md">
  <h3>第 XIX 卷 · 信息安全与密码学</h3>
  <p>从身份认证到零信任，从密码算法到安全体系。密码学原语与密钥、身份认证与授权协议、通信与边界安全、Web 与 API 防护、零信任架构、检测响应与安全治理。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/api/index.md">
  <h3>第 XX 卷 · API 设计与集成架构</h3>
  <p>从系统接口到企业级系统集成。接口风格与描述、契约文档与工具链、网关与前端专用后端、事件与消息集成、企业服务总线与集成平台、生命周期与版本、服务契约与兼容性治理。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/enterprise/index.md">
  <h3>第 XXI 卷 · 企业应用与业务系统</h3>
  <p>从技术能力到真正解决业务问题。主数据、业务流程、组织权限、租户隔离、计量计费、订单履约与跨系统对账组成的业务承载层。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/ux/index.md">
  <h3>第 XXII 卷 · UI/UX 与交互设计</h3>
  <p>从用户需求到交互体验，从视觉设计到设计系统。用户任务、信息结构、交互状态、视觉语言、组件系统与可验证体验组成的体验承载层。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/observability/index.md">
  <h3>第 XXIII 卷 · 可观测性与运维工程</h3>
  <p>从系统运行状态到全链路故障定位。遥测信号、上下文传播、采集管道、存储检索、可视化、性能剖析、服务目标与事件响应组成的运行证据层。</p>
  <span class="lz-count">4 编 · 20 章</span>
</a>
<a class="lz-card" href="books/agents/index.md">
  <h3>第 XXIV 卷 · AI Agent 与智能应用工程</h3>
  <p>从模型调用到具备自主执行能力的智能系统。上下文构造、检索增强、工具调用、运行时循环、记忆、协作、评估观测与协议接口组成的智能应用工程层。</p>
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
