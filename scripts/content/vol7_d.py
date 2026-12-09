# -*- coding: utf-8 -*-
"""第 VII 卷《容器与编排》第 16—20 章的正文内容。

第四编讲平台工程：把 YAML 变成可交付、可伸缩、可回滚、可审计的产品。
"""

CHAPTERS = {
    "Helm 与 Kustomize": {
        "hook": "三个环境（dev/staging/prod）的 YAML 有 90% 相同，团队复制了三份，改一处要同步三次，漏一次就是线上事故。用 Helm 抽成模板加 values 后，问题变成「模板里的 `if` 嵌套了四层，没人看得懂最终渲染出什么」。**模板化的收益是复用，代价是可读性**，选型要看谁来维护。",
        "goals": [
            "说清 Helm（模板 + 包管理）与 Kustomize（无模板叠加）的思路差异",
            "判断什么场景该用哪个，以及能否混用",
            "避免模板化带来的「渲染结果不可见」问题",
        ],
        "terms": [
            ("Helm Chart", "参数化模板加默认 values，可打包、版本化、发布与回滚"),
            ("values 覆盖", "不同环境用不同 values 文件覆盖默认值，实现一份模板多环境部署"),
            ("Kustomize overlay", "不改原文件，用 patch 叠加出各环境的差异。渲染结果就是原始 YAML 加补丁"),
            ("渲染", "把模板与参数合成最终 YAML。它必须可预览、可 diff，否则等于黑盒"),
        ],
        "why": "两者的分歧在「差异放在哪里」：Helm 把差异放进 values，模板里用条件与循环表达；Kustomize 把差异放进 patch，基础 YAML 保持原样。Helm 适合分发（给别人装一套完整应用），Kustomize 适合自用（同一套配置演进多环境）。实践中最常见的是两者混用：用 Helm 装第三方组件，用 Kustomize 管理自己的服务与环境差异。关键不是选哪个，而是保证「渲染结果可审查」——不能 preview 的模板就是不可维护的模板。",
        "steps": [
            ("抽取基础", "把各环境共有的部分提成模板或 base 目录"),
            ("定义差异", "Helm 用 values 与条件；Kustomize 用 patch 与 overlay"),
            ("渲染预览", "本地渲染出最终 YAML，diff 出变更内容"),
            ("提交与发布", "把渲染结果或源模板提交，由 CI 验证渲染无错"),
            ("回滚", "按版本回退（Helm release 历史 / Git 提交回退）"),
        ],
        "example": (
            "两边的渲染与 diff",
            "```bash\n# Helm：渲染出最终 YAML 再审查\nhelm template app ./chart -f values-prod.yaml > /tmp/app.yaml\nhelm diff upgrade app ./chart -f values-prod.yaml   # 需要 helm-diff 插件\n\n# Kustomize：直接看 overlay 的结果\nkubectl kustomize overlays/prod > /tmp/app.yaml\ndiff -u <(kubectl kustomize overlays/staging) /tmp/app.yaml | head -30\n```",
            [
                "`helm template` 不接触集群，纯本地渲染。它是审查模板的唯一可靠方式——只看 chart 源码永远猜不出最终结果。",
                "`helm diff` 把「将发生的变更」提前展示出来，避免 `upgrade` 之后才发现副本数被清零这类事故。",
                "`kubectl kustomize` 输出纯 YAML，可以直接 diff 两个环境。没有模板语法，差异一眼可见。",
            ],
        ),
        "tradeoffs": [
            ("Helm", "可打包分发、版本化、参数化能力强，生态最广", "模板语法弱（Go template），复杂逻辑难写难读；渲染结果不直观"),
            ("Kustomize", "无模板、差异清晰、与 kubectl 集成好", "表达能力有限（不支持复杂条件），跨应用分发不便"),
            ("两者都不用，直接写 YAML", "最直观，无抽象层", "多环境重复严重，改一处要改多份，容易漂移"),
        ],
        "traps": [
            ("Helm 装了就等于部署对了", "它只保证渲染与提交，不保证集群状态收敛。要看 `helm status` 与实际对象"),
            ("values 覆盖是深合并所以随便写", "列表类型常被整体替换而非合并，覆盖副本数可能连带清掉其他字段"),
            ("Kustomize 不会改原文件所以安全", "patch 写错一样会删字段。必须看渲染结果，而不是假设"),
        ],
        "lab": [
            "用 Helm 渲染两个环境的 YAML，diff 出差异并解释每处。",
            "用 Kustomize overlay 改副本数与镜像，对比 base 与 overlay 的输出。",
            "在 values 里覆盖一个列表字段，观察是替换还是合并。",
        ],
        "quiz": [
            ("Helm 与 Kustomize 的核心差别是什么？", "Helm 用模板 + 参数生成 YAML；Kustomize 用 patch 叠加修改原始 YAML，不改基础文件。"),
            ("为什么必须能渲染预览？", "模板会隐藏最终结果。不能预览就无法审查变更，等于盲改生产环境。"),
            ("什么场景适合 Helm？", "需要打包分发给他人、或组件有大量可选参数（如第三方中间件）时。"),
        ],
        "takeaway": "配置管理解决「怎么写」。运行时的副本数该由谁决定？下一章讲自动伸缩。",
    },
    "HPA、VPA 与集群自动伸缩": {
        "hook": "配了 HPA（CPU 70% 扩容），大促时流量涨了 5 倍，副本从 4 个扩到 12 个，但延迟还是飙升。原因是扩容要 90 秒（拉镜像 + 启动 + 预热），而流量在 30 秒内就到顶了。**自动伸缩的问题不是「会不会扩」，而是「扩得够不够快」**。",
        "goals": [
            "说清 HPA、VPA、Cluster Autoscaler 三层各自的职责",
            "解释扩容延迟由哪些环节构成",
            "判断该用哪种指标驱动伸缩，以及它的失效场景",
        ],
        "terms": [
            ("HPA", "按指标（CPU、内存、自定义指标）调整副本数。它改的是控制器上的 replicas"),
            ("VPA", "调整单个 Pod 的 requests/limits。它通常需要重建 Pod，因此与 HPA 有冲突"),
            ("Cluster Autoscaler", "节点不够时增加节点、空闲时减少节点。它是 HPA 扩出来的 Pod 能落地的前提"),
            ("扩容延迟", "指标采集周期 + 决策 + 调度 + 拉镜像 + 启动预热。任何一段慢都会拖垮响应"),
        ],
        "why": "三层伸缩解决不同层次的资源问题：HPA 调副本（应用层）、VPA 调规格（Pod 层）、CA 调节点（集群层）。它们必须配合：HPA 扩出的 Pod 若没有节点可调度，就一直是 Pending。而伸缩的难点在时间：监控有采集延迟、决策有冷却窗口、启动有预热成本。对突发流量，靠 HPA 反应往往来不及，必须提前扩容（定时伸缩）或预留缓冲。",
        "steps": [
            ("采集指标", "metrics-server 或自定义指标适配器按周期收集 CPU、QPS 等"),
            ("计算期望副本", "按「当前值 / 目标值 × 当前副本」计算，受最大最小副本与冷却窗口约束"),
            ("调整副本数", "更新 Deployment/StatefulSet 的 replicas，触发创建 Pod"),
            ("调度与启动", "新 Pod 需要节点资源、镜像、初始化与预热，这段是主要延迟"),
            ("节点伸缩", "若无节点可调度，CA 触发扩容节点；缩容则要等 Pod 可被驱逐"),
        ],
        "example": (
            "看一次扩容的实际耗时",
            "```bash\n# HPA 的决策与当前指标\nkubectl get hpa app -w\nkubectl describe hpa app | tail -15\n\n# 新 Pod 从创建到 Ready 花了多久（看事件时间戳）\nkubectl describe pod app-xxx | sed -n '/Events/,$p'\n\n# 集群为什么扩不出节点\nkubectl -n kube-system logs deploy/cluster-autoscaler --tail=30\n```",
            [
                "`describe hpa` 里的 `Events` 会记录「按什么指标、从几个扩到几个」。如果一直显示 `below target` 但延迟很高，说明指标选错了（CPU 不高但线程池已满）。",
                "Pod 事件的时间戳能算出「调度 → 拉镜像 → 启动 → Ready」各段耗时。拉镜像常是大头，尤其镜像几百 MB 且节点没有缓存时。",
                "CA 日志会说「无法扩容：节点组已达上限」或「Pod 不满足调度约束」。前者是配额问题，后者是亲和/污点问题。",
            ],
        ),
        "tradeoffs": [
            ("HPA 按 CPU", "实现简单、指标易得", "CPU 不一定是瓶颈（I/O 密集或线程池受限时），扩了也没用"),
            ("HPA 按 QPS/队列长度", "贴近真实负载，扩容更及时", "需要自定义指标链路（Prometheus Adapter），采集与聚合有延迟"),
            ("VPA 自动调规格", "不用人工估 requests，资源利用率高", "会重建 Pod，造成中断；与 HPA 同时基于 CPU 会互相打架"),
        ],
        "traps": [
            ("配了 HPA 就能扛住突发", "扩容有分钟级延迟。突发流量必须靠预留容量、定时伸缩或快速排队降级"),
            ("HPA 和 VPA 一起用更好", "两者都改资源相关参数，会形成震荡。同一指标维度上只能用一种"),
            ("扩容了延迟就会降", "如果瓶颈是数据库或下游，扩副本只会把压力更大比例地传下去"),
        ],
        "lab": [
            "给一个服务配 HPA，压测观察从触发到 Ready 的完整耗时。",
            "把 HPA 指标从 CPU 换成 QPS，对比扩容时机。",
            "把最大副本数设得很高但不给节点，观察 Pod 卡在 Pending 与 CA 日志。",
        ],
        "quiz": [
            ("三层伸缩分别解决什么问题？", "HPA 调副本数量、VPA 调单 Pod 规格、CA 调节点数量。三者配合才能让扩容真正落地。"),
            ("扩容延迟主要来自哪里？", "指标采集与决策、调度、镜像拉取、应用启动与预热。镜像大小与预热逻辑常常是最大变量。"),
            ("为什么 HPA 按 CPU 有时无效？", "CPU 不是瓶颈时（如等待下游、线程池满、GC 停顿），增加副本无法提升吞吐，只会增加调用方数量。"),
        ],
        "takeaway": "伸缩解决容量，发布解决变更。下一章讲升级、探针与回滚。",
    },
    "升级、探针与回滚": {
        "hook": "一次滚动更新，新版本因为配置缺失启动后立刻崩溃，但因为没配就绪探针，流量还是被打进去了，错误率瞬间到 40%。**没有就绪探针，Kubernetes 只知道「进程起来了」，不知道「能不能服务」**。滚动更新的安全性完全依赖探针的准确性。",
        "goals": [
            "分清存活、就绪、启动三种探针的作用",
            "解释滚动更新的参数如何影响可用性",
            "设计一个能在 1 分钟内完成的回滚流程",
        ],
        "terms": [
            ("存活探针（liveness）", "失败则重启容器。用于「进程卡死但没退出」的场景，不能用来判断能否接流量"),
            ("就绪探针（readiness）", "失败则从 Endpoints 摘除。它决定是否接流量，是滚动更新不断流的关键"),
            ("启动探针（startup）", "启动慢的应用用它替代 liveness，避免还没启动完就被判死"),
            ("滚动参数", "`maxSurge`（最多超出多少）与 `maxUnavailable`（最多不可用多少）共同决定更新速度与风险"),
        ],
        "why": "滚动更新的本质是「边换边服务」：新副本就绪后加入，旧副本才下线。这个流程的正确性依赖三个前提：探针能真实反映可用性、`maxUnavailable` 留足余量、新版本能处理旧版本的请求（兼容性）。缺任何一条，更新就会变成事故。而回滚之所以经常失败，往往是因为数据库 schema 已经变了——代码能回滚，数据不能。",
        "steps": [
            ("创建新 ReplicaSet", "按新模板创建，初始副本数受 `maxSurge` 限制"),
            ("等待新 Pod 就绪", "启动探针通过、就绪探针通过后才加入 Endpoints"),
            ("摘除旧 Pod", "旧副本按 `maxUnavailable` 逐步终止，先发 SIGTERM 再等待优雅退出"),
            ("完成切换", "新 ReplicaSet 达到期望副本，旧 ReplicaSet 缩到 0 但保留历史"),
            ("回滚", "`kubectl rollout undo` 切回旧模板；若有数据库变更，需配套的前向兼容或数据回滚"),
        ],
        "example": (
            "探针与滚动参数的完整配置",
            "```yaml\nstrategy:\n  rollingUpdate: {maxSurge: 1, maxUnavailable: 0}   # 先起后停，不断流\n  minReadySeconds: 10                                # 就绪后再观察 10 秒\ncontainers:\n  - name: app\n    startupProbe:  {httpGet: {path: /healthz, port: 8080}, failureThreshold: 30, periodSeconds: 2}\n    readinessProbe: {httpGet: {path: /ready, port: 8080}, periodSeconds: 5}\n    livenessProbe:  {httpGet: {path: /live, port: 8080}, periodSeconds: 10, failureThreshold: 3}\n    lifecycle:\n      preStop: {exec: {command: [\"sh\", \"-c\", \"sleep 5\"]}}   # 等待 Endpoints 摘除生效\n```",
            [
                "`maxUnavailable: 0` 表示先起新的再停旧的，容量不下降。代价是更新期间多占一份资源，且需要节点有余量。",
                "`preStop` 的 sleep 是必要的：Endpoints 摘除与 iptables 规则更新有延迟，立刻退出会让部分请求打到已关闭的进程。",
                "`startupProbe` 给慢启动应用留出时间（30 × 2 = 60 秒）。没有它，liveness 会在启动阶段误杀容器，形成重启循环。",
            ],
        ),
        "tradeoffs": [
            ("`maxUnavailable: 0`（先起后停）", "更新期间容量不降，用户体验稳定", "需要额外资源；更新更慢；节点不足时会卡住"),
            ("`maxSurge: 0`（先停后起）", "不占额外资源，适合资源紧张", "更新期间容量下降，可能引发过载"),
            ("激进探针（间隔短、阈值低）", "故障发现快，摘除及时", "容易误判，网络抖动就重启，形成震荡"),
        ],
        "traps": [
            ("liveness 通过就能接流量", "liveness 只表示进程活着。能否服务要看 readiness，混用会导致「起来了但还没准备好」也接流量"),
            ("回滚一定安全", "代码回滚了，数据库 schema 与消息格式可能已经前向变更。必须做兼容设计（加列不删列、双写过渡）"),
            ("优雅退出只是形式", "不处理 SIGTERM 会直接断开连接，正在处理的请求全部失败。要配合 `preStop` 与超时设置"),
        ],
        "lab": [
            "去掉就绪探针做一次滚动更新，观察错误率变化。",
            "配置 `preStop` 与不配置各做一次发布，对比 5xx 数量。",
            "执行一次回滚，记录从决策到全部旧副本恢复的耗时。",
        ],
        "quiz": [
            ("三种探针分别解决什么问题？", "startup 给慢启动留时间、readiness 决定是否接流量、liveness 决定是否重启。"),
            ("为什么 `maxUnavailable: 0` 更安全？", "更新期间不会减少可用副本，容量不下降；代价是需要额外资源与更长的更新时间。"),
            ("回滚为什么可能失败？", "数据层可能已经发生不可逆变更（删列、改类型、发不兼容消息），代码回退后与新数据不兼容。"),
        ],
        "takeaway": "单个服务能安全发布了，多个团队共享集群时还要隔离。下一章讲多租户、quota 与策略。",
    },
    "多租户、配额与策略": {
        "hook": "一个团队的批处理任务把集群内存吃满，其他团队的服务开始被 OOMKill 与驱逐。事后发现没有任何配额限制——**共享集群里没有 quota，等于「谁先抢到算谁的」**。而加了 quota 之后，另一个问题出现：配额被闲置占着，别人用不了，整体利用率反而下降。",
        "goals": [
            "说清命名空间、ResourceQuota、LimitRange 三者的分工",
            "解释配额与利用率之间的矛盾如何平衡",
            "判断哪些隔离必须靠策略引擎而非配额",
        ],
        "terms": [
            ("命名空间（namespace）", "逻辑隔离单元：对象、RBAC、配额都按它划分。它不是网络或内核级隔离"),
            ("ResourceQuota", "限制命名空间内资源总量（CPU/内存 requests、Pod 数、PVC 容量）"),
            ("LimitRange", "为未显式声明资源的 Pod 提供默认值与上下限，避免「不写 requests 就无限用」"),
            ("准入策略（policy）", "在对象创建时校验或改写（如禁止 latest 标签、强制资源限制、限制特权容器）"),
        ],
        "why": "多租户的核心是「防止一个租户影响其他租户」，手段分三层：配额（资源总量）、默认值与上下限（防止漏配）、准入策略（禁止高危配置）。配额解决「抢资源」，但不解决「占着不用」——配额按申请量算，不按实际用量算，于是团队倾向于多申请。真正的利用率提升要靠监控实际用量、定期回收、以及按需扩容，而不是一味提高配额。",
        "steps": [
            ("划分命名空间", "按团队或环境划分，配合 RBAC 控制谁能操作"),
            ("设置配额", "按业务重要性与历史用量分配 CPU/内存/PVC 总量"),
            ("设置默认值", "LimitRange 给未声明的 Pod 补上 requests/limits，避免无限制"),
            ("施加准入策略", "禁止特权容器、禁止 latest、要求标签与资源声明"),
            ("监控与调整", "按实际用量与拒绝率调整配额，定期清理僵尸工作负载"),
        ],
        "example": (
            "一个租户的最小隔离配置",
            "```yaml\napiVersion: v1\nkind: ResourceQuota\nmetadata: {name: team-a, namespace: team-a}\nspec:\n  hard:\n    requests.cpu: \"20\"\n    requests.memory: 40Gi\n    limits.cpu: \"40\"\n    pods: \"80\"\n    persistentvolumeclaims: \"10\"\n---\napiVersion: v1\nkind: LimitRange\nmetadata: {name: defaults, namespace: team-a}\nspec:\n  limits:\n    - default: {cpu: 500m, memory: 512Mi}\n      defaultRequest: {cpu: 100m, memory: 128Mi}\n      type: Container\n```",
            [
                "`requests` 与 `limits` 两套配额都要设。只设 requests 时，Pod 可以把 limits 设得极高，运行时抢占其他租户。",
                "`pods` 与 `persistentvolumeclaims` 这类计数配额同样重要：数量失控会拖慢 etcd 与调度器。",
                "LimitRange 的 `defaultRequest` 让「忘了写 requests」的 Pod 也有合理预留，避免它们被调度到已满节点后被驱逐。",
            ],
        ),
        "tradeoffs": [
            ("严格配额", "租户之间互不影响，成本可预测", "配额闲置浪费；团队为保险多申请，整体利用率下降"),
            ("宽松配额 + 监控", "利用率高，团队体验好", "高峰期互相争抢，故障时难以界定责任"),
            ("软隔离（namespace + RBAC）", "简单，适合内部可信团队", "不防资源抢占与内核级影响；恶意或失误都可能影响全集群"),
        ],
        "traps": [
            ("有 namespace 就是多租户", "namespace 只是逻辑分区，不隔离内核与网络。真正的隔离要靠节点池、网络策略甚至独立集群"),
            ("配额按实际用量算", "按申请量（requests）算。申请了不用照样占额度，这是利用率低的常见原因"),
            ("准入策略只用于安全", "它也是防「配置事故」的手段：禁止无资源声明、禁止 latest、禁止无标签，能挡掉大量低级错误"),
        ],
        "lab": [
            "给一个命名空间设 CPU 配额，创建超出配额的 Deployment，读报错信息。",
            "不写 requests 创建 Pod，观察 LimitRange 是否补上默认值。",
            "用准入策略禁止 `:latest` 镜像，验证部署被拒。",
        ],
        "quiz": [
            ("ResourceQuota 与 LimitRange 的分工是什么？", "Quota 限制命名空间总量；LimitRange 给单个 Pod/容器提供默认值与上下限。"),
            ("为什么配额会导致利用率下降？", "配额按申请量计算，团队倾向多申请以防被限，实际用量远低于申请量，形成闲置。"),
            ("namespace 为什么不算强隔离？", "它共享内核与网络，没有资源抢占的硬边界（除非配额）、也没有网络层隔离（除非 NetworkPolicy）。"),
        ],
        "takeaway": "隔离、配额、策略都就位后，最后一个问题是：这些声明谁来保证与 Git 一致？下一章讲 GitOps。",
    },
    "GitOps 与持续交付闭环": {
        "hook": "线上一个 Deployment 的副本数被人手工改成了 1，三天后没人记得为什么。查 Git 里的清单还是 5。**集群状态与版本库漂移**是平台团队最常见的隐性故障源——它不会立刻出事，但会让「重建环境」变成不可能。GitOps 的解法是：让集群持续向 Git 收敛，任何手工改动都会被改回去。",
        "goals": [
            "说清 GitOps 的四个要素：声明式、版本化、自动拉取、持续调谐",
            "解释拉模式（pull-based）相比推模式的收益",
            "判断 GitOps 的边界：它能保证什么、不能保证什么",
        ],
        "terms": [
            ("声明式", "集群状态由 YAML 描述，而不是由一串命令产生。这是可 diff、可回滚的前提"),
            ("拉模式", "集群内的 agent 主动拉取 Git 并应用，而不是 CI 从外部推。它避免把集群凭据交给 CI"),
            ("漂移（drift）", "集群实际状态与 Git 声明不一致。GitOps 会检测并自动或提示修正"),
            ("持续调谐", "控制器周期性比对，任何偏差都被拉回声明状态。这与 Kubernetes 自身的调谐模型一致"),
        ],
        "why": "传统 CI/CD 是「流水线推镜像、推 YAML 到集群」，问题在于：集群凭据在 CI 里、发布过程不可审计、漂移无人发现。GitOps 把 Git 变成唯一事实来源，集群主动收敛。收益是可审计（每次变更是一次提交）、可回滚（revert 一个 commit）、可重建（从 Git 恢复整个环境）。边界是：它只管「集群里该有什么」，不管「镜像里代码对不对」，也不管数据迁移。",
        "steps": [
            ("声明写入 Git", "应用清单与环境覆盖都提交到仓库，按目录或分支区分环境"),
            ("CI 构建镜像", "构建、测试、扫描、签名，产出不可变镜像并更新清单中的摘要"),
            ("Agent 拉取", "集群内的 agent（Argo CD / Flux）定期拉取并比对差异"),
            ("应用与调谐", "按同步策略自动或手动应用；持续检测漂移并回拉"),
            ("观测与回滚", "同步状态可视化；回滚即 revert 提交，再由 agent 收敛"),
        ],
        "example": (
            "一次完整的闭环",
            "```bash\n# 1) 代码合并触发 CI，产出镜像摘要并回写清单\ngit commit -am \"app: bump to sha256:abc123\" && git push\n\n# 2) 查看同步状态与漂移\nargocd app get app-prod\nargocd app diff app-prod\n\n# 3) 有人手工改了副本数，观察漂移\nkubectl scale deploy/app --replicas=1\nargocd app get app-prod | grep -i outofsync\n\n# 4) 回滚：revert 提交，agent 自动收敛\ngit revert HEAD --no-edit && git push\n```",
            [
                "`argocd app diff` 显示「Git 声明」与「集群实际」的差异。它是排查「为什么线上和仓库不一样」的最快方式。",
                "手工 `scale` 之后状态变成 `OutOfSync`。若开启自动同步，几秒内会被改回 5 个副本——这是 GitOps 的核心行为。",
                "回滚用 `git revert` 而不是在集群里操作。这样审计链完整，且回滚本身也是一次可追溯的变更。",
            ],
        ),
        "tradeoffs": [
            ("自动同步", "漂移立刻被修正，环境始终与 Git 一致", "误提交会立刻生效；需要配合 PR 评审与分环境同步策略"),
            ("手动同步（审批后）", "变更可控，适合生产", "漂移不会被自动修复；需要有人负责点「同步」"),
            ("拉模式", "不用把集群凭据给 CI，安全性好；天然支持多集群", "需要集群内 agent 与网络出口；出问题时排查跨 Git 与集群两侧"),
        ],
        "traps": [
            ("GitOps 等于 CI/CD", "CI 负责构建与测试，GitOps 负责部署与收敛。两者是流水线的前后两段"),
            ("上了 GitOps 就不能手工操作", "能，但会被改回。紧急排障时应先禁用自动同步，再按流程补提交"),
            ("Git 里的 YAML 就是线上状态", "只有同步成功后才一致。必须监控同步状态，否则 Git 是「愿望」而不是「事实」"),
        ],
        "lab": [
            "手工改一个副本数，观察 agent 检测到漂移并修正的耗时。",
            "用 `git revert` 回滚一次发布，记录从提交到集群收敛的时间。",
            "关闭自动同步，制造漂移，确认状态一直停留在 `OutOfSync`。",
        ],
        "quiz": [
            ("GitOps 的四个要素是什么？", "声明式描述、版本化存储、自动拉取应用、持续调谐防漂移。"),
            ("拉模式相比推模式的优势是什么？", "集群凭据不离开集群，CI 无集群写权限；多集群时每个集群自己拉取，扩展性更好。"),
            ("GitOps 不能保证什么？", "镜像内容正确、数据迁移成功、业务逻辑无误。它只保证「集群状态与 Git 声明一致」。"),
        ],
        "takeaway": "容器这一卷的落点是一句判断：**平台的价值不在「能跑容器」，而在「让正确的状态持续成立」**——镜像可复现、资源可约束、变更可回滚、状态可收敛。",
    },
}
