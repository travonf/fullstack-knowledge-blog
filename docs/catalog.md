---
title: 书库总目
description: 技术栈全书 24 卷、96 编、480 章的完整目录与依赖关系
date: 2026-12-07
tags:
  - 站内
  - 总目
---

# 书库总目

这里不是「一个 Web 应用的全栈链路」，而是把现代计算系统拆成 24 条互相支撑的技术栈。每卷独立成书，按「编—章—节」组织；卷与卷之间通过依赖图连接。

## 24 卷总览

| 卷 | 技术栈 | 回答的核心问题 | 入口 |
| --- | --- | --- | --- |
| 第 I 卷 | 计算机系统基础 | 从晶体管抽象到进程与内核 | [进入](books/systems/index.md) |
| 第 II 卷 | 计算机网络 | 从比特流到全球路由 | [进入](books/network/index.md) |
| 第 III 卷 | 存储系统 | 从介质到持久数据 | [进入](books/storage/index.md) |
| 第 IV 卷 | 虚拟化与云基础设施 | 从一台物理机到资源池 | [进入](books/virtualization/index.md) |
| 第 V 卷 | 数据库系统 | 从关系模型到分布式事务 | [进入](books/database/index.md) |
| 第 VI 卷 | 分布式中间件 | 从一次调用到全局协调 | [进入](books/middleware/index.md) |
| 第 VII 卷 | 容器与编排 | 从进程隔离到声明式平台 | [进入](books/containers/index.md) |
| 第 VIII 卷 | 前端工程 | 从文档模型到应用平台 | [进入](books/frontend/index.md) |
| 第 IX 卷 | 后端工程 | 从网络字节到领域不变量 | [进入](books/backend/index.md) |
| 第 X 卷 | 可靠性、安全与平台治理 | 从能运行到敢交付 | [进入](books/reliability/index.md) |
| 第 XI 卷 | 人工智能系统 | 从数据表示到模型服务 | [进入](books/ai/index.md) |
| 第 XII 卷 | 混沌工程 | 从稳态假设到受控故障实验 | [进入](books/chaos/index.md) |
| 第 XIII 卷 | 软件架构与系统设计 | 从需求约束到可演进的系统边界 | [进入](books/architecture/index.md) |
| 第 XIV 卷 | 软件工程与研发方法论 | 从需求到交付，从个人手艺到团队协作 | [进入](books/engineering/index.md) |
| 第 XV 卷 | 数据工程与数据平台 | 从业务数据到数据资产，从离线计算到实时计算 | [进入](books/data/index.md) |
| 第 XVI 卷 | 编程语言与编译技术 | 从语言语法到运行时，从源代码到机器指令 | [进入](books/language/index.md) |
| 第 XVII 卷 | 软件测试与质量工程 | 从代码正确性到系统质量保障 | [进入](books/testing/index.md) |
| 第 XVIII 卷 | DevOps 与研发效能 | 从代码提交到自动化交付，从持续集成到持续运营 | [进入](books/devops/index.md) |
| 第 XIX 卷 | 信息安全与密码学 | 从身份认证到零信任，从密码算法到安全体系 | [进入](books/security/index.md) |
| 第 XX 卷 | API 设计与集成架构 | 从系统接口到企业级系统集成 | [进入](books/api/index.md) |
| 第 XXI 卷 | 企业应用与业务系统 | 从技术能力到真正解决业务问题 | [进入](books/enterprise/index.md) |
| 第 XXII 卷 | UI/UX 与交互设计 | 从用户需求到交互体验，从视觉设计到设计系统 | [进入](books/ux/index.md) |
| 第 XXIII 卷 | 可观测性与运维工程 | 从系统运行状态到全链路故障定位 | [进入](books/observability/index.md) |
| 第 XXIV 卷 | AI Agent 与智能应用工程 | 从模型调用到具备自主执行能力的智能系统 | [进入](books/agents/index.md) |

## 技术栈依赖图

```mermaid
flowchart TD
    SYS["计算机系统基础"] --> NET["计算机网络"]
    SYS --> STO["存储系统"]
    SYS --> VIR["虚拟化与云基础设施"]
    NET --> FE["前端工程"]
    FE --> BE["后端工程"]
    STO --> DB["数据库系统"]
    DB --> MW["分布式中间件"]
    VIR --> CT["容器与编排"]
    STO --> AI["人工智能系统"]
    DB --> AI
    CT --> AI
    NET -.-> AI
    AI --> BE
    AI -.-> MW
    NET -.-> MW
    STO -.-> DB
    AD["软件架构与系统设计"]
    NET --> AD
    DB --> AD
    AD --> FE
    AD --> BE
    CE["混沌工程"]
    VIR --> CE
    CT --> CE
    NET --> CE
    DB --> CE
    CE --> GOV
    GOV["可靠性 · 安全 · 平台治理"]
    SEC["信息安全与密码学"]
    SYS -.-> SEC
    NET -.-> SEC
    CT -.-> SEC
    SEC --> GOV
    SEC -.-> FE
    SEC -.-> BE
    SEC -.-> AD
    GOV -.-> SYS
    GOV -.-> NET
    GOV -.-> STO
    GOV -.-> VIR
    GOV -.-> DB
    GOV -.-> MW
    GOV -.-> CT
    GOV -.-> AI
    GOV -.-> AD
    GOV -.-> FE
    GOV -.-> BE
    AD --> API
    BE --> API
    MW --> API
    API["API 设计与集成架构"]
    API --> GOV
    GOV -.-> API
    SEC -.-> API
    ENT["企业应用与业务系统"]
    DB --> ENT
    BE --> ENT
    AD --> ENT
    API --> ENT
    SEC -.-> ENT
    ENT --> GOV
    GOV -.-> ENT
    UX["UI/UX 与交互设计"]
    FE -.-> UX
    ENT -.-> UX
    SEC -.-> UX
    UX --> GOV
    GOV -.-> UX
    OBS["可观测性与运维工程"]
    BE -.-> OBS
    CT -.-> OBS
    MW -.-> OBS
    ENT -.-> OBS
    UX -.-> OBS
    OBS --> GOV
    GOV -.-> OBS
    AGT["AI Agent 与智能应用工程"]
    INTELL -.-> AGT
    BE -.-> AGT
    API -.-> AGT
    OBS -.-> AGT
    UX -.-> AGT
    SEC -.-> AGT
    AGT --> GOV
    GOV -.-> AGT
```

这张图表示的不是学习先后顺序，而是「上层机制依赖下层提供什么保证」；虚线表示横切所有卷的治理约束。人工智能卷同时依赖存储与数据库提供数据、依赖容器提供算力调度、依赖网络提供服务入口，因此被画在下层机制与治理层之间。混沌工程卷则站在网络、虚机、数据库与容器之上，用受控故障反向检验这些层承诺的隔离、超时与恢复语义，实验结论再回流到可靠性治理。软件架构卷不落在某一层，而是决定边界画在哪里：它从网络与数据库的实际能力出发，向上约束前端与后端的模块划分、依赖方向与发布单元，因此被画成连接下层能力与上层交付的结构节点。例如数据库依赖存储系统的持久性，中间件依赖网络的超时与部分失败语义，容器依赖操作系统与虚拟化的资源边界，可靠性治理则横切所有卷。第 XIX 卷《信息安全与密码学》不落在某一层，而是横切所有卷：它从密码学提供的保密、完整与身份三类证据出发，向上约束认证授权、通信加密、Web 与 API 边界，最后收束到零信任下「每次访问都要重新证明」的判断链。第 XX 卷《API 设计与集成架构》同样不落在某一层，而是连接上层交付与下层能力：它把一次跨系统调用变成可被双方验证的契约，向下依赖网络的超时语义、后端的不变量、中间件的投递保证与架构划出的边界，向上决定网关、事件通道、企业集成与版本演化如何不把变更成本转嫁给消费方。第 XXI 卷《企业应用与业务系统》站在最靠近业务的一侧：它向下依赖数据库的事务、中间件的投递、架构划出的边界、API 卷的契约与信息安全的授权，向上要回答「技术能力怎样变成一笔可核对的业务结果」，因此被画成收束下层能力、又被治理横切约束的顶层节点。第 XXII 卷《UI/UX 与交互设计》也不落在某一层，而是贴着最靠近人的一侧：它向下依赖前端的渲染管线、API 卷的响应契约、数据库卷的状态与企业应用卷的业务规则，向上要回答「一个真实的人能不能把事办成、办错了能不能挽回」，因此被画成承接应用与业务、又同时被安全与治理横切约束的节点。第 XXIII 卷《可观测性与运维工程》同样不落在某一层，而是横切所有运行中的系统：它向下依赖前端的埋点、后端与中间件的上下文传播、容器的资源视图与业务系统的状态，向上把指标、日志与追踪换成「用户是否受损」的判定，再交给事件响应与复盘形成闭环，因此被画成既接收各层证据、又被治理约束的观测节点。第 XXIV 卷《AI Agent 与智能应用工程》站在最靠近「让系统自己动手」的一侧：它向下依赖人工智能卷的模型能力、数据库与向量检索提供的依据、API 卷的契约与幂等约定、可观测性卷的轨迹证据、信息安全的授权边界，向上要回答「一句自然语言怎样变成一次可追责的动作、又该在哪一步停下来等人确认」，因此被画成承接下层能力、同时被安全与治理横切约束的执行节点。

## 按编查阅

### 第 I 卷 · 计算机系统基础
- 第一编 · 程序如何变成机器动作：第 01–05 章 → [卷首页](books/systems/index.md)
- 第二编 · 资源、并发与 I/O：第 06–10 章 → [卷首页](books/systems/index.md)
- 第三编 · 性能与可观测性：第 11–15 章 → [卷首页](books/systems/index.md)
- 第四编 · 体系结构进阶：第 16–20 章 → [卷首页](books/systems/index.md)

### 第 II 卷 · 计算机网络
- 第一编 · 分层、寻址与链路：第 01–05 章 → [卷首页](books/network/index.md)
- 第二编 · 传输与可靠性：第 06–10 章 → [卷首页](books/network/index.md)
- 第三编 · 应用协议与路由：第 11–15 章 → [卷首页](books/network/index.md)
- 第四编 · 工程、安全与排障：第 16–20 章 → [卷首页](books/network/index.md)

### 第 III 卷 · 存储系统
- 第一编 · 介质、接口与寻址：第 01–05 章 → [卷首页](books/storage/index.md)
- 第二编 · 本地文件系统：第 06–10 章 → [卷首页](books/storage/index.md)
- 第三编 · 阵列与分布式存储：第 11–15 章 → [卷首页](books/storage/index.md)
- 第四编 · 数据保护与评测：第 16–20 章 → [卷首页](books/storage/index.md)

### 第 IV 卷 · 虚拟化与云基础设施
- 第一编 · 虚拟化的基本原理：第 01–05 章 → [卷首页](books/virtualization/index.md)
- 第二编 · Hypervisor 与虚拟机：第 06–10 章 → [卷首页](books/virtualization/index.md)
- 第三编 · 云基础设施：第 11–15 章 → [卷首页](books/virtualization/index.md)
- 第四编 · 运行与治理：第 16–20 章 → [卷首页](books/virtualization/index.md)

### 第 V 卷 · 数据库系统
- 第一编 · 数据模型与布局：第 01–05 章 → [卷首页](books/database/index.md)
- 第二编 · 查询引擎：第 06–10 章 → [卷首页](books/database/index.md)
- 第三编 · 存储引擎：第 11–15 章 → [卷首页](books/database/index.md)
- 第四编 · 事务与分布式：第 16–20 章 → [卷首页](books/database/index.md)

### 第 VI 卷 · 分布式中间件
- 第一编 · 服务通信：第 01–05 章 → [卷首页](books/middleware/index.md)
- 第二编 · 消息与事件：第 06–10 章 → [卷首页](books/middleware/index.md)
- 第三编 · 协调与治理：第 11–15 章 → [卷首页](books/middleware/index.md)
- 第四编 · 数据与网格：第 16–20 章 → [卷首页](books/middleware/index.md)

### 第 VII 卷 · 容器与编排
- 第一编 · 隔离机制：第 01–05 章 → [卷首页](books/containers/index.md)
- 第二编 · 镜像与构建：第 06–10 章 → [卷首页](books/containers/index.md)
- 第三编 · Kubernetes 核心：第 11–15 章 → [卷首页](books/containers/index.md)
- 第四编 · 平台工程：第 16–20 章 → [卷首页](books/containers/index.md)

### 第 VIII 卷 · 前端工程
- 第一编 · 浏览器平台基础：第 01–05 章 → [卷首页](books/frontend/index.md)
- 第二编 · 语言与运行时：第 06–10 章 → [卷首页](books/frontend/index.md)
- 第三编 · 应用架构：第 11–15 章 → [卷首页](books/frontend/index.md)
- 第四编 · 质量与体验：第 16–20 章 → [卷首页](books/frontend/index.md)

### 第 IX 卷 · 后端工程
- 第一编 · 服务运行时基础：第 01–05 章 → [卷首页](books/backend/index.md)
- 第二编 · 数据与集成：第 06–10 章 → [卷首页](books/backend/index.md)
- 第三编 · 领域与架构：第 11–15 章 → [卷首页](books/backend/index.md)
- 第四编 · 质量与演化：第 16–20 章 → [卷首页](books/backend/index.md)

### 第 X 卷 · 可靠性、安全与平台治理
- 第一编 · 可观测性：第 01–05 章 → [卷首页](books/reliability/index.md)
- 第二编 · 安全工程：第 06–10 章 → [卷首页](books/reliability/index.md)
- 第三编 · 交付与变更：第 11–15 章 → [卷首页](books/reliability/index.md)
- 第四编 · 韧性与治理：第 16–20 章 → [卷首页](books/reliability/index.md)

### 第 XI 卷 · 人工智能系统
- 第一编 · 表示与学习基础：第 01–05 章 → [卷首页](books/ai/index.md)
- 第二编 · 模型结构与训练：第 06–10 章 → [卷首页](books/ai/index.md)
- 第三编 · 训练系统与数据：第 11–15 章 → [卷首页](books/ai/index.md)
- 第四编 · 推理、评测与治理：第 16–20 章 → [卷首页](books/ai/index.md)

### 第 XII 卷 · 混沌工程
- 第一编 · 稳态、假设与故障模型：第 01–05 章 → [卷首页](books/chaos/index.md)
- 第二编 · 实验设计与注入机制：第 06–10 章 → [卷首页](books/chaos/index.md)
- 第三编 · 平台、编排与安全护栏：第 11–15 章 → [卷首页](books/chaos/index.md)
- 第四编 · 组织实践与韧性治理：第 16–20 章 → [卷首页](books/chaos/index.md)

### 第 XIII 卷 · 软件架构与系统设计
- 第一编 · 需求、约束与架构判断：第 01–05 章 → [卷首页](books/architecture/index.md)
- 第二编 · 分层结构与领域建模：第 06–10 章 → [卷首页](books/architecture/index.md)
- 第三编 · 分布式架构与服务拆分：第 11–15 章 → [卷首页](books/architecture/index.md)
- 第四编 · 容量、评估与架构治理：第 16–20 章 → [卷首页](books/architecture/index.md)

### 第 XIV 卷 · 软件工程与研发方法论
- 第一编 · 过程模型与生命周期：第 01–05 章 → [卷首页](books/engineering/index.md)
- 第二编 · 敏捷、需求与产品：第 06–10 章 → [卷首页](books/engineering/index.md)
- 第三编 · 建模、设计与代码：第 11–15 章 → [卷首页](books/engineering/index.md)
- 第四编 · 质量、债务与研发管理：第 16–20 章 → [卷首页](books/engineering/index.md)

### 第 XV 卷 · 数据工程与数据平台
- 第一编 · 数据链路与采集入湖：第 01–05 章 → [卷首页](books/data/index.md)
- 第二编 · 仓库、湖与湖仓一体：第 06–10 章 → [卷首页](books/data/index.md)
- 第三编 · 计算引擎与批流处理：第 11–15 章 → [卷首页](books/data/index.md)
- 第四编 · 治理、质量与实时分析：第 16–20 章 → [卷首页](books/data/index.md)

### 第 XVI 卷 · 编程语言与编译技术
- 第一编 · 语言的形式与语义：第 01–05 章 → [卷首页](books/language/index.md)
- 第二编 · 从源码到中间表示：第 06–10 章 → [卷首页](books/language/index.md)
- 第三编 · 运行时：GC、JIT 与内存模型：第 11–15 章 → [卷首页](books/language/index.md)
- 第四编 · 语言实现与工程选型：第 16–20 章 → [卷首页](books/language/index.md)

### 第 XVII 卷 · 软件测试与质量工程
- 第一编 · 测试的分层与依据：第 01–05 章 → [卷首页](books/testing/index.md)
- 第二编 · 测试替身与契约：第 06–10 章 → [卷首页](books/testing/index.md)
- 第三编 · 覆盖、性能与安全测试：第 11–15 章 → [卷首页](books/testing/index.md)
- 第四编 · 质量门禁与缺陷治理：第 16–20 章 → [卷首页](books/testing/index.md)

### 第 XVIII 卷 · DevOps 与研发效能
- 第一编 · 版本控制与协作流：第 01–05 章 → [卷首页](books/devops/index.md)
- 第二编 · 持续集成与流水线：第 06–10 章 → [卷首页](books/devops/index.md)
- 第三编 · 基础设施即代码与 GitOps：第 11–15 章 → [卷首页](books/devops/index.md)
- 第四编 · 制品、发布与效能度量：第 16–20 章 → [卷首页](books/devops/index.md)

### 第 XIX 卷 · 信息安全与密码学
- 第一编 · 密码学基础：保密、完整与身份：第 01–05 章 → [卷首页](books/security/index.md)
- 第二编 · 身份认证与授权：第 06–10 章 → [卷首页](books/security/index.md)
- 第三编 · 通信、Web 与 API 安全：第 11–15 章 → [卷首页](books/security/index.md)
- 第四编 · 零信任与安全架构：第 16–20 章 → [卷首页](books/security/index.md)

### 第 XX 卷 · API 设计与集成架构
- 第一编 · 接口风格：资源、过程与查询：第 01–05 章 → [卷首页](books/api/index.md)
- 第二编 · 契约描述与入口分层：第 06–10 章 → [卷首页](books/api/index.md)
- 第三编 · 事件与企业集成：第 11–15 章 → [卷首页](books/api/index.md)
- 第四编 · 生命周期与兼容性：第 16–20 章 → [卷首页](books/api/index.md)

### 第 XXI 卷 · 企业应用与业务系统
- 第一编 · 业务系统家族：记录、计划与执行：第 01–05 章 → [卷首页](books/enterprise/index.md)
- 第二编 · 流程、建模与低代码：第 06–10 章 → [卷首页](books/enterprise/index.md)
- 第三编 · 多租户与交易主干：第 11–15 章 → [卷首页](books/enterprise/index.md)
- 第四编 · 企业应用集成与演化：第 16–20 章 → [卷首页](books/enterprise/index.md)

### 第 XXII 卷 · UI/UX 与交互设计
- 第一编 · 理解用户与组织信息：第 01–05 章 → [卷首页](books/ux/index.md)
- 第二编 · 交互与视觉语言：第 06–10 章 → [卷首页](books/ux/index.md)
- 第三编 · 设计系统与适配：第 11–15 章 → [卷首页](books/ux/index.md)
- 第四编 · 原型、评估与演进：第 16–20 章 → [卷首页](books/ux/index.md)

### 第 XXIII 卷 · 可观测性与运维工程
- 第一编 · 三类遥测信号与统一语义：第 01–05 章 → [卷首页](books/observability/index.md)
- 第二编 · 采集管道与指标后端：第 06–10 章 → [卷首页](books/observability/index.md)
- 第三编 · 日志检索、链路与剖析：第 11–15 章 → [卷首页](books/observability/index.md)
- 第四编 · 服务目标与故障治理：第 16–20 章 → [卷首页](books/observability/index.md)

### 第 XXIV 卷 · AI Agent 与智能应用工程
- 第一编 · 上下文与模型接口：第 01–05 章 → [卷首页](books/agents/index.md)
- 第二编 · 检索增强与工具执行：第 06–10 章 → [卷首页](books/agents/index.md)
- 第三编 · 运行时、协作与记忆：第 11–15 章 → [卷首页](books/agents/index.md)
- 第四编 · 评估、协议与治理：第 16–20 章 → [卷首页](books/agents/index.md)

## 按读者角色选择路线

| 角色 | 建议顺序 | 重点 |
| --- | --- | --- |
| 运维 / SRE | 系统 → 网络 → 存储 → 虚拟化 → 容器 → 可观测性 → 可靠性 | 资源边界、遥测信号、全链路定位与恢复 |
| 可观测性工程师 | 系统 → 网络 → 后端 → 可观测性 → 混沌工程 → 可靠性 | 三类信号、上下文传播、基数成本、SLO 与事件响应 |
| AI Agent 应用工程师 | 系统 → 网络 → 后端 → 人工智能 → API 与集成 → AI Agent → 可观测性 → 信息安全 → 可靠性 | 上下文预算、检索依据、工具幂等、循环终止、轨迹评估与权限边界 |
| 平台工程师 | 系统 → 网络 → 虚拟化 → 容器 → 中间件 → 可靠性 | 控制面、声明式状态、多租户与发布 |
| 后端工程师 | 系统 → 网络 → 后端 → 数据库 → 中间件 → 可靠性 | 不变量、事务、集成失败与服务演化 |
| 前端工程师 | 网络 → 前端 → 后端 → 容器 → 可靠性 | 渲染管线、产物交付、水合与体验指标 |
| 数据工程师 | 存储 → 系统 → 数据库 → 中间件 → 容器 | 数据布局、日志、复制、回放与一致性 |
| 安全工程师 | 系统 → 网络 → 信息安全 → 可靠性 → 容器 → 中间件 | 信任边界、密码学证据、身份与授权、零信任与最小权限 |
| 集成 / API 工程师 | 网络 → 后端 → 软件架构 → 中间件 → API 与集成 → 测试 → 可靠性 | 契约描述、网关策略、事件投递、版本与兼容性 |
| 企业应用 / 业务分析师 | 数据库 → 后端 → 软件架构 → API 与集成 → 企业应用 → 测试 → 可靠性 | 主数据、流程状态、多租户隔离、计费对账与权限组织 |
| UI/UX / 交互设计师 | 前端 → 软件架构 → API 与集成 → UI/UX → 企业应用 → 测试 → 可靠性 | 用户研究、信息架构、交互状态、设计系统、响应式与无障碍、可用性评估 |
| AI / 机器学习工程师 | 系统 → 存储 → 数据库 → 容器 → 人工智能 → 可靠性 | 数据管线、显存与算力、训练状态、推理服务与漂移治理 |
| 韧性 / 混沌工程 | 系统 → 网络 → 容器 → 混沌工程 → 可靠性 | 稳态假设、爆炸半径、停止条件、演练与回归基线 |
| 架构师 / 技术负责人 | 系统 → 网络 → 后端 → 数据库 → 中间件 → 软件架构 → 可靠性 | 质量属性、边界划分、服务拆分、容量与决策记录 |

更细的卷间跳转见 [阅读路径](learning-path.md)。

## 阅读约定

- 每卷的 `本书首页` 是扉页、目录和知识地图。
- 每章页首标出卷、编、章号以及上一章/下一章。
- 章节标题中的「机制」不等于操作手册；示例只用于建立可推理的因果链。
- 所有章节由同一生成脚本维护，编号和链接不会随手写页面漂移。

- [关于本书系](about.md)
- [章节编写规范](guide/index.md)
