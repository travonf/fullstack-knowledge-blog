---
title: 书库总目
description: 技术栈全书 18 卷、72 编、360 章的完整目录与依赖关系
date: 2026-12-07
tags:
  - 站内
  - 总目
---

# 书库总目

这里不是「一个 Web 应用的全栈链路」，而是把现代计算系统拆成 18 条互相支撑的技术栈。每卷独立成书，按「编—章—节」组织；卷与卷之间通过依赖图连接。

## 18 卷总览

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
```

这张图表示的不是学习先后顺序，而是「上层机制依赖下层提供什么保证」；虚线表示横切所有卷的治理约束。人工智能卷同时依赖存储与数据库提供数据、依赖容器提供算力调度、依赖网络提供服务入口，因此被画在下层机制与治理层之间。混沌工程卷则站在网络、虚机、数据库与容器之上，用受控故障反向检验这些层承诺的隔离、超时与恢复语义，实验结论再回流到可靠性治理。软件架构卷不落在某一层，而是决定边界画在哪里：它从网络与数据库的实际能力出发，向上约束前端与后端的模块划分、依赖方向与发布单元，因此被画成连接下层能力与上层交付的结构节点。例如数据库依赖存储系统的持久性，中间件依赖网络的超时与部分失败语义，容器依赖操作系统与虚拟化的资源边界，可靠性治理则横切所有卷。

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

## 按读者角色选择路线

| 角色 | 建议顺序 | 重点 |
| --- | --- | --- |
| 运维 / SRE | 系统 → 网络 → 存储 → 虚拟化 → 容器 → 可靠性 | 资源边界、故障域、观测与恢复 |
| 平台工程师 | 系统 → 网络 → 虚拟化 → 容器 → 中间件 → 可靠性 | 控制面、声明式状态、多租户与发布 |
| 后端工程师 | 系统 → 网络 → 后端 → 数据库 → 中间件 → 可靠性 | 不变量、事务、集成失败与服务演化 |
| 前端工程师 | 网络 → 前端 → 后端 → 容器 → 可靠性 | 渲染管线、产物交付、水合与体验指标 |
| 数据工程师 | 存储 → 系统 → 数据库 → 中间件 → 容器 | 数据布局、日志、复制、回放与一致性 |
| 安全工程师 | 系统 → 网络 → 可靠性 → 容器 → 中间件 | 信任边界、身份、供应链与最小权限 |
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
