# -*- coding: utf-8 -*-
"""第 VII 卷《容器与编排》第 1—5 章的正文内容。

第一编讲隔离：容器不是虚拟机，它是被内核重新裁剪过视角的普通进程。
"""

CHAPTERS = {
    "namespace 与资源视图": {
        "hook": "在容器里跑 `ps aux` 只看到两个进程，跑 `ip addr` 只看到一张网卡，`hostname` 也是新的。但宿主机上 `ps` 能看到它，`top` 里也有它。**容器没有创造新东西，它只是让进程「看不见」其他东西**——同一个内核，不同的视野。理解这一点，你才不会指望容器能提供虚拟机级别的隔离。",
        "goals": [
            "说清 namespace 隔离的是「视图」而不是「资源」",
            "列出常见 namespace 类型与它们各自隐藏什么",
            "解释为什么容器共享内核决定了它的安全边界",
        ],
        "terms": [
            ("namespace", "内核提供的视图隔离：PID、网络、挂载、UTS、IPC、用户、cgroup。每个 namespace 是一套独立的「编号与名字空间」"),
            ("PID namespace", "容器内的进程编号从 1 开始，看不到宿主机其他进程。1 号进程退出则整个 namespace 结束"),
            ("网络 namespace", "独立的网卡、路由表、iptables 与端口空间。veth pair 把容器接到宿主机网桥"),
            ("共享内核", "所有容器共用宿主机的内核。内核漏洞、参数、模块对所有人可见可影响"),
        ],
        "why": "namespace 提供了「看起来像独立机器」的体验，但它不隔离 CPU、内存、磁盘这些真正的资源——那是 cgroup 的事。更重要的是它不隔离内核：容器里的 root 在逃逸后就是宿主机的 root（除非配合 user namespace 与 capabilities 收权）。所以容器的定位是「打包与调度单元」，不是「安全边界」。需要强隔离时要用 gVisor、Kata 或干脆用虚拟机。",
        "steps": [
            ("创建 namespace", "运行时调用 `clone(CLONE_NEWPID|CLONE_NEWNET|...)` 创建新命名空间"),
            ("把进程放进去", "新进程成为该 namespace 的第一个进程，拥有独立的 PID 1、网卡与挂载表"),
            ("配置网络与文件系统", "创建 veth pair 接入网桥、设置 IP 与路由；把镜像的 rootfs 挂成 `/`"),
            ("设置资源限制", "在对应 cgroup 中写入 CPU、内存上限，进程被加入该 cgroup"),
            ("执行入口命令", "`exec` 用户指定的命令；进程退出则 namespace 销毁，网络与挂载一并回收"),
        ],
        "example": (
            "在宿主机和容器里看同一件事",
            "```bash\n# 宿主机的 PID 与网络\nps -eo pid,comm | head -5\nip -br addr\n\n# 进入容器的 namespace 再看（需要宿主机 root）\npid=$(docker inspect -f '{{.State.Pid}}' myapp)\nnsenter -t $pid -p -n ps -eo pid,comm | head -5\nnsenter -t $pid -n ip -br addr\n\n# 看容器用了哪些 namespace\nls -l /proc/$pid/ns/\n```",
            [
                "`nsenter -p` 进入 PID namespace 后再看 `ps`，容器里的进程会显示为 PID 1、2……而宿主机上是几万号。同一批进程，两套编号。",
                "`nsenter -n` 看网络，容器里只有 `lo` 和 `eth0`，宿主机上有物理网卡与网桥。`veth` 的一端在宿主机，另一端在容器。",
                "`/proc/<pid>/ns/` 下的链接指向具体的 namespace inode。两个进程的 `net` 链接指向同一个 inode，说明它们共享网络。",
            ],
        ),
        "tradeoffs": [
            ("共享内核（标准容器）", "启动毫秒级、密度高、开销极小", "安全边界弱，内核漏洞可跨容器影响；内核参数与模块无法按容器定制"),
            ("独立内核（Kata / gVisor）", "接近虚拟机的隔离强度，可安全运行不可信代码", "启动慢、内存开销大、系统调用兼容性可能有问题、性能有损耗"),
            ("user namespace 映射 root", "容器内 root 映射到宿主机普通用户，逃逸后权限受限", "部分镜像与工具在映射后行为异常；卷挂载的属主问题变复杂"),
        ],
        "traps": [
            ("容器是轻量虚拟机", "它是进程加 view 隔离。没有独立内核、没有引导过程、没有硬件虚拟化边界"),
            ("namespace 隔离了 CPU 和内存", "namespace 只隔离视图。资源限制由 cgroup 完成，两者是不同机制"),
            ("容器里删文件不会影响宿主机", "共享内核与部分挂载时，误操作可能影响宿主机。挂载宿主机目录时尤其危险"),
        ],
        "lab": [
            "用 `nsenter` 进入容器看 PID 与网络视图，与宿主机对比。",
            "对比两个容器的 `/proc/<pid>/ns/net` inode，判断它们是否共享网络。",
            "用 `--user` 映射非 root 用户启动容器，观察卷内文件属主变化。",
        ],
        "quiz": [
            ("namespace 与 cgroup 的分工是什么？", "namespace 隔离「能看到什么」（视图），cgroup 限制「能用多少」（资源）。两者配合才构成容器的隔离体验。"),
            ("为什么容器里 PID 1 很特殊？", "它是 namespace 的 init，负责回收孤儿进程并处理信号。PID 1 退出会导致整个 namespace 被销毁。"),
            ("共享内核带来什么安全后果？", "内核漏洞可被用来从容器逃逸到宿主机，且容器内 root 与宿主机 root 的权限差距取决于 capabilities 与 user namespace 配置。"),
        ],
        "takeaway": "视图隔离之后，资源还需要另一套机制来限制。下一章讲 cgroup 与资源账本。",
    },
    "cgroup v1/v2 与资源账本": {
        "hook": "一个 Java 容器设了 `--memory=2g`，运行中被 OOMKill 了十几次，但 `jstat` 显示堆只用了 1.2G。原因是 JVM 在容器里读到的还是宿主机的总内存（64G），于是把堆上限设成了 16G，远超容器的 2G 限制。**限制写在 cgroup 里，程序却未必知道**——资源账本和程序的自我认知是两回事。",
        "goals": [
            "说清 cgroup 如何限制与统计资源",
            "解释 v1 与 v2 的层级差异与迁移注意点",
            "判断 OOMKill 是「真超限」还是「程序没感知限制」",
        ],
        "terms": [
            ("cgroup", "把进程分组并对其施加资源限制与统计。它是记账与限流的结合"),
            ("memory.max / cpu.max", "v2 中的统一接口：内存硬上限、CPU 配额（配额/周期）"),
            ("OOM Killer", "内存超限时内核选择进程杀掉。容器内触发时通常杀 PID 1，表现为容器重启"),
            ("节流（throttling）", "CPU 超过配额时被强制等待，表现为延迟升高而不是立即失败"),
        ],
        "why": "没有 cgroup 时，一个容器可以把整机 CPU 吃满、把内存耗尽导致内核杀别的进程。cgroup 让「一个进程组最多用多少」成为可执行的事实，这也是容器密度能提高的前提。但它只负责「拦」，不负责「告知」：JVM、Go runtime、Node 都要主动读 cgroup 才知道自己该用多少。不读就会按宿主机规格自我配置，然后在限制下不断被杀或节流。",
        "steps": [
            ("创建 cgroup", "运行时在 `/sys/fs/cgroup/` 下建立目录，写入 `memory.max`、`cpu.max` 等限制"),
            ("加入进程", "把容器内所有进程的 PID 写入 `cgroup.procs`，此后它们的资源消耗计入该组"),
            ("统计与记账", "内核累计 `memory.current`、`cpu.stat`，并对超限行为施加动作"),
            ("触发限制", "内存超 `memory.max` 触发回收，回收失败则 OOM Kill；CPU 超配额则被节流"),
            ("回收", "容器退出后清理 cgroup 目录。残留目录往往是进程未完全退出导致的"),
        ],
        "example": (
            "读容器的真实资源账本",
            "```bash\n# cgroup v2：内存上限与当前用量\ncat /sys/fs/cgroup/memory.max\ncat /sys/fs/cgroup/memory.current\ncat /sys/fs/cgroup/memory.events   # 看 oom / oom_kill 次数\n\n# CPU 配额：配额 微秒 / 周期 微秒\ncat /sys/fs/cgroup/cpu.max          # 例：50000 100000 表示 0.5 核\ncat /sys/fs/cgroup/cpu.stat         # nr_throttled / throttled_usec\n\n# 查看容器的限制与使用（docker）\ndocker stats --no-stream\n```",
            [
                "`memory.events` 里的 `oom_kill` 计数是最直接的证据。它大于 0 说明容器确实被杀过，而不是应用自己退出。",
                "`cpu.max` 为 `50000 100000` 表示每 100ms 最多用 50ms CPU，即 0.5 核。`cpu.stat` 的 `nr_throttled` 持续增长说明一直被节流，表现是 P99 抬高而不是报错。",
                "`memory.current` 接近 `memory.max` 时，内核会频繁回收页缓存，应用表现为 I/O 变慢。此时不是「内存泄漏」，而是限制太紧。",
            ],
        ),
        "tradeoffs": [
            ("CPU limit 设死", "防止单容器打满整机，保障多租户公平", "硬限会导致节流，延迟抖动明显；对延迟敏感的服务通常只设 request 不设 limit"),
            ("CPU request 大于实际", "调度时预留足够资源，避免争抢", "集群利用率低，成本上升；request 虚高是浪费的主要原因"),
            ("内存 limit 贴近实际用量", "密度高，成本低", "页缓存被压缩、GC 频繁，稍有不慎就 OOMKill"),
        ],
        "traps": [
            ("设了 limit 程序就会自适应", "JVM 需要 `-XX:MaxRAMPercentage` 或更新版本才读 cgroup；Go 需要 `GOMEMLIMIT`；不配置就按宿主机规格自我设定"),
            ("OOMKill 一定是内存泄漏", "常见原因是 limit 太小、页缓存被计入、或堆外内存（DirectBuffer、元空间）未纳入估算"),
            ("CPU 超限会报错", "不会。它只是被节流，表现为延迟上升。排查延迟问题必须看 `nr_throttled`"),
        ],
        "lab": [
            "给容器设 256MB 内存，跑一个分配 512MB 的程序，观察 `memory.events` 的 `oom_kill`。",
            "设 CPU limit 为 0.2 核，跑满负载，观察 `cpu.stat` 的节流时间与请求延迟。",
            "在 JVM 容器里对比是否设置 `MaxRAMPercentage` 时的堆大小。",
        ],
        "quiz": [
            ("cgroup 与 namespace 在容器里各管什么？", "namespace 管视图（能看见什么），cgroup 管资源（能用多少）。两者独立配置、独立生效。"),
            ("为什么 CPU limit 会导致延迟抖动？", "超过配额时进程被强制暂停到下一个周期，请求处理被打断，表现为 P99 明显高于平均值。"),
            ("JVM 在容器里为什么要特殊配置？", "旧版本按宿主机物理内存推算堆大小，远超容器限制，导致频繁 Full GC 或被 OOMKill。需要显式按容器限制设置。"),
        ],
        "takeaway": "视图与资源都隔离了，但文件系统还是宿主机的。下一章讲 rootfs 与联合文件系统。",
    },
    "rootfs 与联合文件系统": {
        "hook": "容器里 `rm -rf /usr/lib` 之后重启，一切又恢复正常。有人以为「容器有快照」，其实是**镜像层是只读的，删除只发生在最上面的可写层**。这也解释了两个反直觉现象：容器删了数据就没了，以及同一镜像起两个容器互不影响。",
        "goals": [
            "说清镜像层、可写层与联合挂载的关系",
            "解释为什么容器删了数据就没了，而同一镜像的多个容器互不影响",
            "判断什么数据该放卷、什么可以放可写层",
        ],
        "terms": [
            ("rootfs", "容器看到的根文件系统。由镜像各层叠加而成，不是一块独立磁盘"),
            ("联合文件系统（OverlayFS 等）", "把多个只读层与一个可写层叠成一个统一视图。读时自上而下找，写时复制到可写层"),
            ("写时复制（CoW）", "修改只读层的文件时，先复制到可写层再改。原层不变，因此镜像可被多容器共享"),
            ("卷（volume）", "绕过联合文件系统、直接挂载到容器的目录。生命周期独立于容器"),
        ],
        "why": "镜像分层是容器能秒级启动的根本原因：不必复制整个文件系统，只需挂载几层只读目录加一个空的可写层。但 CoW 有代价：修改大文件要整份复制，首次写很慢；可写层随容器删除而消失，因此任何需要持久化的数据都必须放卷。不理解这一层，就会出现「数据库容器重启数据丢失」和「日志写在容器里查不到」这两类经典事故。",
        "steps": [
            ("拉取镜像层", "按清单下载各层，内容寻址保证同一层只存一份"),
            ("叠加成 rootfs", "用 OverlayFS 把 lowerdir（只读层）与 upperdir（可写层）合并为 merged 视图"),
            ("启动进程", "`pivot_root` 或 `chroot` 切换到合并后的根，进程看到完整文件树"),
            ("读时自上而下", "先查可写层，再逐层向下找。命中即返回，未命中报 ENOENT"),
            ("写时复制", "修改文件触发 copy-up：整份复制到可写层再修改；删除则在上层记一个 whiteout"),
        ],
        "example": (
            "看层、看可写层、看卷",
            "```bash\n# 镜像的层与每层大小\ndocker history myapp:v1\n\n# 容器的可写层大小（大量写入会撑爆磁盘）\ndocker ps -s --format 'table {{.Names}}\\t{{.Size}}'\n\n# 挂载点：哪些是卷、哪些是容器内路径\ndocker inspect -f '{{json .Mounts}}' myapp | jq\n```",
            [
                "`docker history` 里每行对应一个镜像层。某层特别大通常是「一次性拷贝了整个目录」或「安装后没清理缓存」。",
                "`docker ps -s` 的第二列是「可写层 + 卷」的大小。可写层持续增长说明有进程在往容器内写日志或临时文件，这类容器迟早撑满磁盘。",
                "`Mounts` 里的 `Type: volume/bind` 是持久化路径。若数据库的数据目录不在其中，重启就会丢数据。",
            ],
        ),
        "tradeoffs": [
            ("CoW（联合文件系统）", "启动快、层可共享、磁盘占用小", "首次写大文件慢；频繁修改会产生大量 copy-up；可写层不可持久"),
            ("卷（volume）", "持久化、性能接近原生、可跨容器共享", "生命周期要单独管理；备份与迁移要额外工具；跨节点挂载需要网络存储"),
            ("bind mount 宿主机目录", "直接访问宿主机文件，调试方便", "耦合宿主机路径与权限；跨节点不可移植；安全风险高"),
        ],
        "traps": [
            ("容器有快照所以随便改", "只有可写层，容器删了就没了。快照是存储层的能力，不是容器的"),
            ("数据写容器里也没关系", "可写层随容器销毁。镜像升级、重启、迁移都会丢"),
            ("多阶段构建只是为了镜像小", "它同时减少了运行时攻击面（不带编译工具链）与拉取时间，安全性收益不亚于体积收益"),
        ],
        "lab": [
            "在容器内创建文件并删除镜像层中的文件，`docker diff` 观察变更。",
            "不挂卷启动数据库容器写入数据，删除容器后重建，验证数据丢失。",
            "把日志目录挂成卷，重启容器后确认日志仍在。",
        ],
        "quiz": [
            ("为什么容器启动比虚拟机快得多？", "不需要引导操作系统，只是挂载几个只读层加一个可写层，然后启动一个进程。"),
            ("CoW 在什么情况下会变慢？", "修改大文件时要整份复制到可写层，写放大明显；频繁修改还会让可写层迅速膨胀。"),
            ("容器里的删除是怎么实现的？", "在上层记录 whiteout 标记，使下层同名文件在合并视图中不可见。原层文件并未真正删除。"),
        ],
        "takeaway": "文件系统隔离之后，权限还没收。下一章讲 capabilities、seccomp 与 rootless。",
    },
    "capabilities、seccomp 与 rootless": {
        "hook": "容器默认以 root 运行，很多人以为「反正在容器里，root 无所谓」。但容器共享内核，一旦有逃逸漏洞，容器内的 root 就是宿主机的 root。更现实的风险是挂载了 `docker.sock` 或宿主机目录的容器——**在容器里 root 能做的事，比你想的多得多**。",
        "goals": [
            "说清 capabilities 如何把 root 权限切片",
            "解释 seccomp 与 AppArmor 各自拦截什么",
            "判断 rootless 容器的收益与限制",
        ],
        "terms": [
            ("capabilities", "把 root 的超能力拆成独立位（如 `CAP_NET_ADMIN`、`CAP_SYS_ADMIN`）。容器默认只保留一个子集"),
            ("seccomp", "系统调用过滤。用 BPF 规则决定哪些 syscall 可用，默认拒绝未知调用"),
            ("rootless", "以非 root 用户运行容器运行时，配合 user namespace 映射，避免宿主机 root 权限"),
            ("最小权限", "只给进程完成工作所需的权限，其余全部去掉。它是容器安全的第一原则"),
        ],
        "why": "默认的容器配置是「为了兼容性而放宽」的结果：保留了一批 capabilities、允许大部分 syscall。这在开发环境方便，在生产环境就是攻击面。收权的成本很低（删几个 capability、加一份 seccomp 配置），收益是把「一个 RCE」从「主机失陷」降级为「容器内受限执行」。不理解这些，你会觉得容器安全是「加个扫描工具」的事，而真正有效的措施是运行时收权。",
        "steps": [
            ("确定所需能力", "用 `strace` 或审计日志观察应用实际用到哪些 syscall 与 capability"),
            ("丢弃默认能力", "`--cap-drop=ALL` 后按需 `--cap-add`，只留必要项"),
            ("施加 seccomp", "用默认或自定义 profile 拒绝未使用的 syscall（如 `mount`、`ptrace`）"),
            ("切换非 root 用户", "镜像里 `USER 10001`，并确保文件属主正确"),
            ("启用 rootless（可选）", "以普通用户运行运行时，用 user namespace 做映射，进一步隔离"),
        ],
        "example": (
            "给一个服务收权",
            "```bash\n# 默认能力集\ncapsh --print | head -5\n\n# 启动时丢弃全部能力，只加绑定低位端口所需\ndocker run --cap-drop=ALL --cap-add=NET_BIND_SERVICE \\\n  --security-opt no-new-privileges \\\n  --security-opt seccomp=profile.json \\\n  --user 10001:10001 myapp:v1\n\n# 看容器内实际能力\nnsenter -t $(docker inspect -f '{{.State.Pid}}' myapp) -p capsh --print | grep Current\n```",
            [
                "`--cap-drop=ALL` 后大部分应用照常运行——它们并不需要 `CAP_SYS_ADMIN`。这一条就能消掉大量逃逸路径。",
                "`no-new-privileges` 阻止 setuid 程序提权。很多镜像里带着 setuid 二进制，配合漏洞可提权到容器内 root。",
                "`--user 10001` 让进程以非 root 运行。此时即使逃逸，攻击者拿到的也是宿主机上的普通用户，而不是 root。",
            ],
        ),
        "tradeoffs": [
            ("最小能力集", "攻击面大幅缩小，逃逸难度提高", "兼容性风险：某些应用需要特定 capability，缺了会报奇怪的错误"),
            ("严格 seccomp", "挡住大量提权与逃逸手法", "可能误伤正常调用（如 JIT 需要 `mprotect`），需要逐步收紧并测试"),
            ("rootless", "不依赖宿主机 root，安全性显著提升", "网络与存储配置受限（无法绑定低位端口、部分 CNI 插件不支持），性能略降"),
        ],
        "traps": [
            ("容器里是 root 所以安全风险已被隔离", "共享内核意味着 root 能力可以直接触达宿主机资源。默认能力集里就包含高危项"),
            ("加了 seccomp 就一定安全", "它只过滤 syscall。配置错误、白名单过宽、或经由合法 syscall 的逻辑漏洞仍可利用"),
            ("rootless 没有代价", "网络性能、端口绑定、卷权限都会受限，部分镜像需要改造才能跑"),
        ],
        "lab": [
            "用 `--cap-drop=ALL` 启动一个服务，观察哪些功能失效，再逐个加回定位最小集合。",
            "在容器内尝试 `mount`，对比有无 seccomp 限制时的结果。",
            "用 `--user` 启动容器并挂载宿主机目录，观察权限错误。",
        ],
        "quiz": [
            ("capabilities 相比「root / 非 root」的二分有什么好处？", "它把权限拆成细粒度位，可以只授予某一项能力（如绑定端口），而不必给完整 root。"),
            ("seccomp 拦截的层次是什么？", "系统调用层。它在进程进入内核之前判断该 syscall 是否被允许，是容器逃逸的重要防线。"),
            ("rootless 的主要限制来自哪里？", "来自无法使用需要特权的内核功能（低位端口、部分网络配置、某些挂载），需要 user namespace 与 slirp 等方案补偿。"),
        ],
        "takeaway": "到这里，隔离的四个面（视图、资源、文件、权限）都齐了。谁把它们组装起来？下一章讲容器运行时与 shim。",
    },
    "容器运行时与 shim 模型": {
        "hook": "`docker ps` 能看到容器，但 `systemctl status docker` 显示服务重启过一次，容器却还在跑。原因是容器的生命周期不归 Docker 守护进程管——**真正的容器进程被托管在 shim 下，守护进程只是控制面**。这也解释了为什么升级 Docker 不需要重启业务容器。",
        "goals": [
            "分清高层运行时与低层运行时的职责",
            "解释 shim 存在的原因与它解决的问题",
            "判断容器为什么在守护进程重启后仍能存活",
        ],
        "terms": [
            ("高层运行时（containerd、CRI-O）", "管理镜像、容器生命周期、网络与卷，对外提供 API"),
            ("低层运行时（runc、crun）", "真正调用 `clone`、`pivot_root`、cgroup 配置并 `exec` 进程的那一层"),
            ("shim", "介于运行时与容器进程之间的常驻进程，把容器进程与守护进程解耦，并负责重连与回收"),
            ("OCI Runtime Spec", "规定低层运行时如何被调用、配置格式是什么。它让运行时可以互换"),
        ],
        "why": "如果把容器进程直接挂在守护进程下，守护进程一重启（升级、崩溃）所有容器都会被杀。shim 解决了这个问题：容器进程成为 shim 的子进程，守护进程通过 socket 与 shim 通信。于是「控制面重启」与「业务进程存活」被解耦。这也是 Kubernetes 能通过 CRI 换掉 Docker 而业务无感的原因——只要低层运行时遵循 OCI 规范，上层用什么都可以。",
        "steps": [
            ("接收创建请求", "高层运行时通过 CRI/gRPC 收到「创建容器」请求，准备镜像与配置"),
            ("生成 OCI 配置", "写出 `config.json`：rootfs 路径、namespace、cgroup、capabilities、挂载"),
            ("调用低层运行时", "`runc create` 建立 namespace 与 cgroup，`runc start` 执行入口命令"),
            ("交给 shim 托管", "runc 退出，容器进程由 shim 收养，避免成为孤儿并被错误回收"),
            ("运行期交互", "`exec`、日志、统计都通过 shim；运行时重启后靠 shim 重新接上容器"),
        ],
        "example": (
            "从进程树看运行时的分层",
            "```bash\n# 看容器进程的父进程链\nps -eo pid,ppid,comm | grep -E 'containerd|shim|runc|java'\n\n# containerd 的命名空间与容器列表\nctr -n k8s.io containers list | head -5\nctr -n k8s.io tasks list | head -5\n\n# 用 crictl 看 Pod 级信息（Kubernetes 环境）\ncrictl pods && crictl ps\n```",
            [
                "进程树里能看到 `containerd-shim-runc-v2` 作为容器进程的父进程。它常驻但不干活，只负责转发信号与回收退出码。",
                "`ctr tasks list` 列出的是真正在跑的容器进程。`containers list` 只是元数据，两者数量不一致说明有容器已退出但元数据还在。",
                "`crictl ps` 是排查 kubelet 侧问题的入口。当 `kubectl` 显示 Running 但 `crictl` 没有对应任务时，问题在运行时层而不是 API 层。",
            ],
        ),
        "tradeoffs": [
            ("runC（标准）", "兼容性最好，遵循 OCI，生态成熟", "每个容器一个进程，启动开销略高于常驻型运行时"),
            ("常驻型运行时（如 containerd shim 复用）", "启动快、资源开销低，适合高密度与短生命周期任务", "实现复杂，故障排查多一层抽象"),
            ("直接调 runc（无 shim）", "链路最短", "守护进程重启会杀掉容器；无法在运行期重连，失去可观测与 exec 能力"),
        ],
        "traps": [
            ("Docker 就是容器", "Docker 是「高层运行时 + 构建 + CLI」的打包。Kubernetes 早已通过 CRI 直连 containerd，不再依赖 Docker 引擎"),
            ("容器进程是守护进程的子进程", "它被 shim 托管。所以守护进程重启不影响业务，这也意味着「重启 Docker」不是修复容器问题的万能药"),
            ("runc 会一直运行", "runc 只负责创建，创建完就退出。长期存在的是 shim 与业务进程"),
        ],
        "lab": [
            "用 `ps` 找出容器的 shim 进程，确认它的父进程与子进程。",
            "重启容器运行时，观察业务容器是否存活、`exec` 是否仍可用。",
            "用 `crictl` 与 `docker` 分别列出容器，对比两者看到的信息差异。",
        ],
        "quiz": [
            ("shim 解决的核心问题是什么？", "把容器进程与守护进程解耦：守护进程重启不影响容器，且能在运行期重新连接、收集日志与统计。"),
            ("OCI Runtime Spec 的意义是什么？", "它规定了运行时的调用方式与配置格式，使运行时可以互换（runc、crun、gVisor 都可以），上层不必绑定某一家实现。"),
            ("为什么 runc 创建完就退出？", "它的职责是建立 namespace/cgroup 并 exec 进程。进程交出去后不需要它常驻，常驻的是 shim。"),
        ],
        "takeaway": "运行时把进程跑起来，而进程要跑什么由镜像决定。第二编讲镜像与构建。",
    },
}
