# -*- coding: utf-8 -*-
"""第 VII 卷《容器与编排》第 11—15 章的正文内容。

第三编讲 Kubernetes 核心：它不是部署脚本，而是一组把期望状态变成现实的控制器。
"""

CHAPTERS = {
    "Pod、控制器与期望状态": {
        "hook": "有人手动删了一个 Pod 想「重启一下」，结果它立刻被重建；另一个人手动改了一个 Deployment 的镜像，滚动更新把 20 个副本全部重启。**Kubernetes 里没有「重启」这个动作**，只有「改变期望状态」和「控制器去追平它」。不理解调谐循环，你会一直在和系统对抗。",
        "goals": [
            "说清期望状态、实际状态与调谐循环的关系",
            "解释为什么删 Pod 会被重建、改 Pod 模板会触发滚动",
            "判断什么时候该改控制器、什么时候该直接操作 Pod",
        ],
        "terms": [
            ("期望状态（desired state）", "写在 API 对象里的目标：3 个副本、镜像 v2。它是唯一需要你维护的东西"),
            ("控制器（controller）", "持续比对期望与实际并采取动作的循环。它不关心「怎么变成这样」，只关心「现在差多少」"),
            ("Pod", "最小可调度单元，一个或多个共享网络与存储的容器。它是「一次运行」，不是「一个服务」"),
            ("协调（reconcile）", "控制器的核心动作：读实际状态、算差异、执行最小变更、更新状态"),
        ],
        "why": "声明式模型的价值在于「自愈」与「幂等」：你描述目标，系统反复尝试逼近。代价是它不接受命令式干预——手动删 Pod 会被重建、手动改副本数会被控制器改回。理解这一点，你才知道排障要看的是「控制器为什么没做到」，而不是「Pod 为什么不对」。很多「Kubernetes 很玄学」的感受，源头都是把人当成了执行者，而系统期望你只当声明者。",
        "steps": [
            ("提交对象", "`kubectl apply` 把 YAML 写入 API Server，存入 etcd"),
            ("控制器观察", "Deployment 控制器收到变更，创建或更新 ReplicaSet"),
            ("ReplicaSet 创建 Pod", "按模板创建 Pod 对象，此时 Pod 还没有被调度"),
            ("调度与运行", "调度器绑定节点，kubelet 拉镜像启动容器，状态回写"),
            ("持续调谐", "任何偏差（Pod 挂了、节点失联）都会触发新一轮协调，直到实际等于期望"),
        ],
        "example": (
            "观察一次调谐",
            "```bash\n# 改镜像触发滚动更新，盯住副本变化\nkubectl set image deploy/app app=app:v2\nkubectl get rs -w\nkubectl rollout status deploy/app\n\n# 删一个 Pod，看谁把它补回来\nkubectl delete pod app-7d9f8-abcde\nkubectl get pods -w\n\n# 看控制器的最近事件（定位「为什么没做到」）\nkubectl describe deploy/app | tail -20\n```",
            [
                "`kubectl get rs -w` 会看到新旧两个 ReplicaSet 的副本数一增一减，这就是滚动更新的实际形态：不是替换，而是并存后逐步换。",
                "删掉 Pod 后几秒内会出现新 Pod，名字不同。这说明它是被 ReplicaSet 重建的，而不是「重启」。",
                "`describe` 末尾的事件是排查入口。`FailedCreate`、`FailedScheduling`、`ImagePullBackOff` 都在这里出现，比看 Pod 日志更早。",
            ],
        ),
        "tradeoffs": [
            ("声明式（控制器管理）", "自愈、可回滚、状态可收敛，适合长期运行的服务", "不接受即时命令式操作；理解成本高，排障要看多层对象"),
            ("命令式（直接操作）", "直观、立即生效，适合调试与一次性任务", "无自愈、无记录、不可复现；手工操作在集群里几乎无法审计"),
            ("Pod 直接创建 vs 控制器创建", "裸 Pod 简单，适合临时排查", "节点故障后不会重建；无法滚动更新；生产不应使用"),
        ],
        "traps": [
            ("删 Pod 等于重启服务", "它是销毁重建。IP 会变、本地临时数据会丢、启动要重新预热"),
            ("改 Pod 的 YAML 能改行为", "Pod 的大部分字段不可变。要改就改控制器模板，让它滚动出新 Pod"),
            ("Kubernetes 会自动修复一切", "它只修复「控制器能观察到」的偏差。配置错误、依赖故障、逻辑 bug 它无能为力"),
        ],
        "lab": [
            "删掉一个由 Deployment 管理的 Pod，观察重建耗时与新 Pod 名字。",
            "把副本数从 3 改成 5，再手动改回 3，观察控制器是否把它改回 5。",
            "制造一次 `ImagePullBackOff`，从事件里读出完整原因。",
        ],
        "quiz": [
            ("为什么删 Pod 会被重建？", "ReplicaSet 控制器的期望副本数没变，发现实际少了就创建一个新的。"),
            ("声明式的核心好处是什么？", "系统持续逼近目标状态，具备自愈与幂等；你只需描述结果，不必编排每一步。"),
            ("排障时为什么要先看控制器而不是 Pod？", "Pod 是结果，控制器才是原因。副本不足、模板错误、调度失败都体现在控制器与事件上。"),
        ],
        "takeaway": "控制器要创建 Pod，但 Pod 去哪个节点？下一章讲调度器、亲和与污点。",
    },
    "调度器、亲和与污点": {
        "hook": "一次扩容，10 个新 Pod 有 4 个一直 `Pending`。事件里写着 `0/12 nodes are available: 4 Insufficient cpu, 8 node(s) had untolerated taint`。不是集群没资源，而是**资源碎片与污点把可选节点筛掉了**：剩下的节点各有 1 核空闲，而这 4 个 Pod 各要 2 核。",
        "goals": [
            "说清调度器的过滤与打分两个阶段",
            "解释 requests、亲和、污点与容忍各自的作用",
            "判断 Pending 是资源不足、约束冲突还是镜像问题",
        ],
        "terms": [
            ("requests 与 limits", "requests 决定调度（预留多少），limits 决定运行上限（能用多少）。两者不是一回事"),
            ("亲和与反亲和", "按标签约束 Pod 能去哪、不能和谁同节点/同可用区。反亲和常用于打散副本"),
            ("污点与容忍", "节点打污点表示「别来」，Pod 带容忍表示「我可以来」。它是节点侧的门禁"),
            ("资源碎片", "总量够但没有单个节点能满足最大需求的 Pod。它让「利用率 60%」的集群仍然调度失败"),
        ],
        "why": "调度是「在约束下找可行解」：先过滤掉不满足硬约束的节点（资源、污点、亲和），再对剩余节点打分（均衡度、镜像本地性、拓扑）。理解这两阶段，你才知道 Pending 的成因：过滤后为空说明有硬约束冲突，过滤后有候选但反复失败说明是绑定或运行时问题。而 requests 设置不当是最常见的隐性浪费——设太大调度不上，设太小节点被压垮。",
        "steps": [
            ("入队", "新 Pod 进入调度队列，等待调度周期"),
            ("过滤（Filter）", "排除资源不足、污点不容忍、亲和不满足、端口冲突的节点"),
            ("打分（Score）", "对剩余节点按均衡度、拓扑分布、镜像已存在等维度打分"),
            ("绑定（Bind）", "选最高分节点，写入绑定关系，kubelet 开始拉镜像"),
            ("失败处理", "无可用节点则保持 Pending 并记录事件；资源释放后重新入队"),
        ],
        "example": (
            "定位一次 Pending",
            "```bash\n# 看 Pod 为什么没被调度\nkubectl describe pod app-xxx | sed -n '/Events/,$p'\n\n# 看节点资源与已分配 requests\nkubectl describe node node-1 | sed -n '/Allocated resources/,/Events/p'\n\n# 看节点污点\nkubectl get nodes -o custom-columns=NAME:.metadata.name,TAINTS:.spec.taints\n\n# 看 Pod 的调度约束\nkubectl get pod app-xxx -o jsonpath='{.spec.affinity}{\"\\n\"}{.spec.tolerations}'\n```",
            [
                "事件里的 `Insufficient cpu` 是按 requests 算的，不是按实际使用率。节点 CPU 用 20% 也可能因为 requests 已满而调度不上。",
                "`Allocated resources` 列出每个节点的 requests 占用。它接近 100% 时，即使实际负载很低，新 Pod 也进不来。",
                "`untolerated taint` 是节点主动拒绝。控制面节点通常带 `NoSchedule` 污点，这是设计如此，不是故障。",
            ],
        ),
        "tradeoffs": [
            ("requests 设得足", "调度有保障，性能稳定，不会因争抢抖动", "集群利用率低，成本高；大 request 会造成资源碎片"),
            ("requests 设得小", "密度高、成本低，调度容易成功", "节点超卖，实际负载上来后互相争抢，延迟抖动不可控"),
            ("强反亲和（每个节点一个副本）", "故障域隔离好，单节点故障影响面小", "节点数不足时部分副本 Pending；扩缩容受节点数限制"),
        ],
        "traps": [
            ("节点还有空闲 CPU 就能调度", "调度看 requests 的分配情况，不看实时使用率。两者差距大说明 requests 设置失真"),
            ("污点就是节点有问题", "污点是正常的隔离手段（控制面、专用节点池）。要看是设计如此还是意外打上的"),
            ("Pending 一定是资源不足", "也可能是亲和冲突、PVC 未绑定、镜像过大、甚至调度器本身异常"),
        ],
        "lab": [
            "创建一个 requests 超过任何单节点剩余资源的 Pod，读完整事件。",
            "给节点打 `NoSchedule` 污点，观察新 Pod 是否 Pending；再加容忍验证可调度。",
            "配置 Pod 反亲和，把副本数设成大于节点数，观察部分 Pending。",
        ],
        "quiz": [
            ("requests 与 limits 分别影响什么？", "requests 参与调度、决定预留；limits 是运行时上限，超过会被节流或 OOMKill。"),
            ("为什么利用率不高还会调度失败？", "因为调度按 requests 分配，资源碎片让单个节点无法满足大 Pod 的需求。"),
            ("污点与亲和有什么区别？", "污点是节点侧拒绝（节点说别来），亲和是 Pod 侧偏好或要求（Pod 说我要去哪）。"),
        ],
        "takeaway": "Pod 跑起来了，但 IP 会变。下一章讲 Service、Ingress 与网络模型。",
    },
    "Service、Ingress 与网络模型": {
        "hook": "Pod 重建后 IP 变了，上游还在往旧 IP 发请求，连接全部超时。用 Service 之后问题消失，但新的困惑出现：`ClusterIP` 在 `ip addr` 里看不到，`ping` 也不通，服务却能访问。**Service 不是一块网卡，它是一条 iptables/IPVS 规则**——虚拟地址只在规则里存在。",
        "goals": [
            "说清 Service 如何把虚拟 IP 映射到一组 Pod",
            "解释 ClusterIP、NodePort、LoadBalancer、Ingress 各自的层级",
            "判断「服务不通」该从哪一层开始查",
        ],
        "terms": [
            ("ClusterIP", "集群内虚拟 IP，由 kube-proxy 用 iptables/IPVS 规则把流量转发到 Endpoints"),
            ("Endpoints", "Service 背后的 Pod IP 列表，由 Endpoints 控制器根据 selector 与就绪状态维护"),
            ("Ingress", "七层入口：按域名与路径路由到不同 Service。它需要 Ingress Controller 才能真正工作"),
            ("覆盖网络（CNI）", "给 Pod 分配 IP 并打通跨节点通信的插件（Calico、Cilium）。Service 只是在其上做转发"),
        ],
        "why": "Kubernetes 的网络模型有三个独立层次：Pod 网络（CNI 负责，Pod 之间可直接通信）、Service（虚拟 IP 加转发规则，提供稳定入口）、Ingress（七层路由，提供外部入口）。混为一谈会导致排障方向错误：Pod 之间不通是 CNI 问题，Service 不通是 Endpoints 或规则问题，外部访问不通是 Ingress 或负载均衡问题。分层次看，才能快速定位。",
        "steps": [
            ("创建 Service", "声明 selector 与端口，分配 ClusterIP"),
            ("维护 Endpoints", "控制器筛选匹配 selector 且 Ready 的 Pod，写入 Endpoints/EndpointSlice"),
            ("下发转发规则", "kube-proxy 监听变更，写入 iptables 或 IPVS 规则"),
            ("请求命中规则", "访问 ClusterIP:port 时，内核按规则 DNAT 到某个 Pod IP"),
            ("七层入口", "Ingress Controller 按 Host/Path 把外部流量转到对应 Service"),
        ],
        "example": (
            "从三层分别验证连通性",
            "```bash\n# 1) Service 与 Endpoints 是否对得上\nkubectl get svc app -o wide\nkubectl get endpointslice -l kubernetes.io/service-name=app\n\n# 2) 直接在 Pod 里访问 ClusterIP（跳过 Ingress）\nkubectl exec -it debug -- curl -s -m 2 http://app.default.svc.cluster.local:8080/healthz\n\n# 3) 外部入口是否命中\nkubectl get ingress app\nkubectl logs -l app=ingress-nginx -n ingress-nginx --tail=20\n```",
            [
                "`EndpointSlice` 为空是最常见的「Service 不通」原因：selector 不匹配、Pod 未 Ready、或端口名不一致。",
                "在 Pod 内直接访问 ClusterIP 能把问题切分成「Service 层」与「Ingress 层」。如果这步通，问题就在入口。",
                "Ingress Controller 的日志能看到请求是否到达、路由到哪个后端、返回什么状态。404 往往是路径或 Host 配置不匹配。",
            ],
        ),
        "tradeoffs": [
            ("ClusterIP（集群内）", "稳定入口、自动负载均衡、无需关心 Pod IP", "仅集群内可用；四层转发，不理解 HTTP 语义"),
            ("NodePort", "无需云负载均衡即可从外部访问", "端口范围有限、暴露节点 IP、缺少健康检查与 TLS 终止"),
            ("LoadBalancer / Ingress", "标准外部入口，支持 TLS、域名、路径路由", "依赖云 LB 或 Controller；配置错误会表现为 502/404，排查链更长"),
        ],
        "traps": [
            ("Service 有一个真实网卡", "ClusterIP 是虚拟的，只存在于转发规则中，所以 `ping` 不通是正常的（ICMP 不被转发）"),
            ("Pod 就绪与否不影响 Service", "未 Ready 的 Pod 不会被加入 Endpoints（除非配置 `publishNotReadyAddresses`），这正是滚动更新不断流的关键"),
            ("Ingress 是标准资源所以一定生效", "它只是声明。没有 Ingress Controller 时，这个对象什么都不会发生"),
        ],
        "lab": [
            "创建一个 selector 不匹配的 Service，观察 Endpoints 为空且访问超时。",
            "在 Pod 内用 `curl` 访问 ClusterIP 与直接访问 Pod IP，对比结果。",
            "改 Ingress 路径制造 404，从 Controller 日志确认命中情况。",
        ],
        "quiz": [
            ("为什么 ClusterIP 无法 ping 通？", "它是虚拟地址，由 iptables/IPVS 规则做四层转发，不响应 ICMP，也没有对应网卡。"),
            ("Service 如何做到滚动更新不断流？", "只把 Ready 的 Pod 放入 Endpoints，配合就绪探针，新 Pod 未就绪时不接流量。"),
            ("Pod 之间不通该查哪一层？", "CNI 与节点网络。Service 层只管虚拟 IP 到 Pod 的转发，Pod 直连属于 CNI 职责。"),
        ],
        "takeaway": "网络解决了访问，数据还需要落盘。下一章讲 Volume、PVC 与 StorageClass。",
    },
    "Volume、PVC 与 StorageClass": {
        "hook": "一个有状态服务迁到 Kubernetes，Pod 重启后数据全丢。团队加了 `emptyDir`，重启还是丢——`emptyDir` 的生命周期跟 Pod 走。换成 PVC 后数据留下了，但换节点启动失败，因为存储类只支持「本地盘」。**有状态服务的难点不在挂载，而在「数据跟着 Pod 走还是 Pod 跟着数据走」**。",
        "goals": [
            "分清 emptyDir、hostPath、PVC 的生命周期差异",
            "解释 PV、PVC、StorageClass 三者的职责",
            "判断有状态服务在 Kubernetes 上的真实约束",
        ],
        "terms": [
            ("Volume", "Pod 级别的挂载声明。类型决定数据存在哪、活多久"),
            ("PV 与 PVC", "PV 是集群里的存储资源，PVC 是使用方的申请。二者解耦了「谁提供」与「谁使用」"),
            ("StorageClass", "存储模板：用什么插件、什么参数、什么回收策略。PVC 引用它来动态创建 PV"),
            ("访问模式与绑定", "RWO/ROX/RWX 决定能否多节点挂载。本地盘通常只能 RWO，且绑定到特定节点"),
        ],
        "why": "容器的文件系统是临时的，任何需要跨重启、跨副本共享或跨节点迁移的数据都必须落在卷上。但「有卷」不等于「有状态服务可用」：本地盘绑节点、网络盘有延迟与一致性语义、多副本同时写需要文件系统支持 RWX。这些约束决定了数据库这类服务在 Kubernetes 上要么用 Operator 精细编排，要么干脆放在集群外。理解这一层，才不会把「能跑起来」当成「可以上生产」。",
        "steps": [
            ("声明 PVC", "指定容量、访问模式与 StorageClass"),
            ("动态供给", "StorageClass 的 provisioner 创建实际存储（云盘、NFS、Ceph）并生成 PV"),
            ("绑定", "PVC 与 PV 一对一绑定，记录容量与访问模式"),
            ("挂载到 Pod", "kubelet 在节点上执行挂载，把卷映射到容器路径"),
            ("回收", "Pod 删除后按回收策略处理：Retain 保留、Delete 删除、Recycle 已废弃"),
        ],
        "example": (
            "一个有状态服务的存储声明",
            "```yaml\napiVersion: v1\nkind: PersistentVolumeClaim\nmetadata: {name: data-app-0}\nspec:\n  accessModes: [ReadWriteOnce]\n  storageClassName: ssd\n  resources: {requests: {storage: 100Gi}}\n---\n# StatefulSet 用 volumeClaimTemplates，每个副本独立 PVC\nvolumeClaimTemplates:\n  - metadata: {name: data}\n    spec:\n      accessModes: [ReadWriteOnce]\n      resources: {requests: {storage: 100Gi}}\n```\n\n```bash\nkubectl get pvc,pv\nkubectl describe pvc data-app-0 | tail -10   # 看绑定与事件\n```",
            [
                "`ReadWriteOnce` 表示只能被单个节点挂载。跨节点迁移时，云盘要先 detach 再 attach，这段时间 Pod 起不来是正常的。",
                "`volumeClaimTemplates` 让每个副本拥有独立 PVC（`data-app-0`、`data-app-1`）。共享一块盘做数据库只会互相破坏。",
                "`describe pvc` 的 `Events` 会显示 provisioner 的失败原因，比如配额不足、StorageClass 不存在、可用区不匹配。",
            ],
        ),
        "tradeoffs": [
            ("本地盘（local PV）", "性能最好，延迟最低，成本低", "绑定节点，节点故障数据不可用；无法跨节点迁移，容量规划僵硬"),
            ("网络盘（云盘/NFS/Ceph）", "可跨节点挂载，支持迁移与快照", "延迟高于本地盘，IOPS 受网络限制；RWX 文件系统的并发语义要验证"),
            ("emptyDir", "简单、快，适合缓存与临时文件", "随 Pod 销毁而消失，不能用于任何需要持久化的数据"),
        ],
        "traps": [
            ("加了卷就不会丢数据", "卷的类型决定生命周期。`emptyDir` 和容器可写层一样会随 Pod 消失"),
            ("PVC 删了数据就没了", "取决于回收策略。`Retain` 会保留 PV 与后端存储，需要手工清理"),
            ("有状态服务能像无状态一样水平扩", "每个副本的数据独立、需要成员发现与选主，通常要用 Operator 才能可靠编排"),
        ],
        "lab": [
            "分别用 `emptyDir` 与 PVC 挂载，重启 Pod 后对比数据是否保留。",
            "把 Pod 调度到另一个节点（本地盘场景），观察挂载失败与事件。",
            "删除 PVC 后检查 PV 状态，确认回收策略的实际行为。",
        ],
        "quiz": [
            ("PV 与 PVC 为什么要分开？", "PV 描述「集群有什么存储」，PVC 描述「我要什么存储」。解耦后使用方不必关心底层实现，管理员可统一供给。"),
            ("RWO 在多节点场景下意味着什么？", "同一时刻只能被一个节点挂载。跨节点使用会导致挂载失败或数据不一致，迁移必须先解挂。"),
            ("为什么数据库不建议共享一块 RWX 卷？", "数据库依赖自己对文件的锁与刷盘语义，多节点同时写会破坏一致性，正确做法是每个副本独立卷加复制。"),
        ],
        "takeaway": "配置与密钥也需要注入容器。下一章讲 ConfigMap、Secret 与注入方式。",
    },
    "ConfigMap、Secret 与注入": {
        "hook": "一次配置变更把 ConfigMap 里的数据库地址改错了，滚动重启后所有副本同时连不上库，全站不可用。事后发现 ConfigMap 是「全量生效」的，没有灰度。**配置注入方式决定了变更的爆炸半径**：环境变量要重启才生效、挂载文件可以热更新，两者在故障时的表现完全不同。",
        "goals": [
            "分清环境变量注入与文件挂载的行为差异",
            "解释 Secret 的保护边界与它的局限",
            "设计一个爆炸半径可控的配置变更流程",
        ],
        "terms": [
            ("ConfigMap", "非敏感配置的键值集合。可作为环境变量、命令行参数或挂载文件"),
            ("Secret", "敏感配置（密码、证书、token）。默认只做 base64 编码，不是加密"),
            ("不可变 ConfigMap", "设置 `immutable: true` 后不能修改，只能新建。它避免误改并提升性能"),
            ("热更新", "挂载为文件的 ConfigMap/Secret 会在一定延迟后被更新；环境变量注入则不会"),
        ],
        "why": "配置与镜像分离是十二要素应用的基本原则：同一镜像可以在不同环境用不同配置运行。但分离带来新的问题：配置错了怎么办、改了什么时候生效、如何回滚。环境变量注入简单但必须重启，且无法热更新；文件挂载可热更新，但应用要能监听文件变化，且更新有延迟（kubelet 同步周期）。Secret 的「加密」常被误解——默认只是 base64，真正的保护要靠 etcd 加密、RBAC 与外部密钥管理。",
        "steps": [
            ("创建对象", "写入 ConfigMap/Secret，命名空间隔离，按环境区分"),
            ("注入容器", "选择 env、envFrom 或 volume 挂载，决定生效方式"),
            ("启动读取", "进程启动时读取配置，环境变量是快照，文件是持续可见的路径"),
            ("变更传播", "更新对象后，挂载文件延迟更新；环境变量需要重建 Pod"),
            ("回滚", "配置也要版本化。用 GitOps 或带版本的名称（`app-config-v3`）便于回退"),
        ],
        "example": (
            "两种注入方式的差别",
            "```yaml\n# 方式一：环境变量（不热更新）\nenvFrom:\n  - configMapRef: {name: app-config}\n\n# 方式二：文件挂载（可热更新，有延迟）\nvolumes:\n  - name: cfg\n    configMap: {name: app-config}\nvolumeMounts:\n  - {name: cfg, mountPath: /etc/app, readOnly: true}\n```\n\n```bash\n# 改配置后观察文件是否更新（默认约 1 分钟内）\nkubectl exec -it app-xxx -- cat /etc/app/config.yaml\n```",
            [
                "环境变量在容器启动时确定，之后改 ConfigMap 不会影响已运行的容器。要生效必须重建 Pod——这也是它「不可热更新所以不会突然变化」的优点。",
                "挂载文件会被 kubelet 周期同步（默认约 1 分钟），并采用原子替换（符号链接切换），避免读到半个文件。",
                "应用必须自己监听文件变化并重新加载。不监听的话「热更新」只是磁盘上变了，进程里还是旧值。",
            ],
        ),
        "tradeoffs": [
            ("环境变量注入", "简单、通用、启动即确定，不会中途变化", "改配置必须重启；无法承载大文件；容易在 `describe` 里泄露敏感值"),
            ("文件挂载", "可热更新、可承载多文件与证书，支持原子替换", "更新有延迟；应用要实现 reload；挂载覆盖目录会导致原内容不可见"),
            ("不可变配置", "防止误改、提升 kubelet 性能（不用监听变化）", "每次变更都要新建对象并改引用，流程更重"),
        ],
        "traps": [
            ("Secret 是加密存储的", "默认只是 base64。必须开启 etcd 静态加密、收紧 RBAC，或用外部密钥管理（Vault、KMS）"),
            ("改了 ConfigMap 应用就会生效", "环境变量注入的不会；挂载的也要应用自己 reload。改完不重启是最常见的「改了没用」"),
            ("挂载单个文件不会覆盖目录", "挂到已存在的目录会覆盖该目录内容。要挂单文件必须用 `subPath`，但 `subPath` 不会热更新"),
        ],
        "lab": [
            "分别用 env 与 volume 注入同一配置，改值后观察生效情况。",
            "把 Secret 以环境变量注入，用 `kubectl describe` 观察是否会泄露。",
            "用 `subPath` 挂载单文件，改 ConfigMap 后验证不会更新。",
        ],
        "quiz": [
            ("环境变量与文件挂载在变更行为上的根本差别是什么？", "环境变量是启动时快照，不会变；文件是持续挂载，会被同步更新（有延迟）。"),
            ("Secret 默认的保护强度如何？", "仅 base64 编码，任何能读该对象的人都能解出明文。必须配合 RBAC、etcd 加密或外部密钥管理。"),
            ("`subPath` 为什么不能热更新？", "它把单个文件绑定挂载进容器，kubelet 的原子替换机制不适用于这种挂载方式，因此更新不会反映到容器内。"),
        ],
        "takeaway": "核心对象都讲完了。第四编进入平台工程：怎么把这些 YAML 管理成可交付的产品。",
    },
}
