# AI 数据中心基础设施行业漏斗筛选

截止日：2026-07-31  
本机日期校验：2026-08-07 23:51:23 CST  
资料边界：仅使用公开资料；2026-07-31 之后披露的 AMD、Arista 等后续财报不纳入筛选，只在“待更新数据点”标注。  
结论属性：研究筛选，不构成投资建议、交易指令或持仓调整。

## 0. 结论先行

从“AI 数据中心基础设施”全市场入口收敛后，三家候选为：

| 公司 | 代码 | 角色 | 类型 | 推荐度 | 估值门 |
|---|---:|---|---|---:|---|
| NVIDIA | NVDA | AI 加速计算平台、网络、软件生态 | 核心 | ★★★★☆ | 只有在前瞻 FCF 收益率 >= 3.5% 或前瞻 PE <= 28x 且数据中心收入增速仍 > 35% 时才可进入；更理想为回调 25%-35% |
| TSMC | 2330.TW / TSM | 先进制程制造瓶颈 | 核心/防守 | ★★★★★ | ADR 对应前瞻 PE <= 24x，或股价隐含长期 EPS CAGR <= 12% 时；若 PE > 30x 只观察 |
| Vertiv | VRT | 电力、液冷、热管理和机柜侧集成 | 卫星/高弹性 | ★★★★☆ | 前瞻 EV/EBITDA <= 22x 或 FCF 收益率 >= 4.0%；若订单/收入 book-to-bill < 1 连续两个季度则暂停 |

最接近但未进入前三：Broadcom、Arista、Micron、Eaton、GE Vernova、ASML、SK hynix。淘汰原因不是“差”，而是组合约束：三家必须覆盖算力平台、制造瓶颈、物理基础设施三段，避免全仓押注同一个半导体利润池。

## 1. Universe 定义

行业边界：只纳入直接构成 AI 数据中心资本开支的“卖铲子”公司，包括 GPU/ASIC/CPU、HBM/存储、先进制程/设备、交换机/光模块/互连、服务器 ODM、供配电、UPS、液冷/热管理、发电与电网设备、数据中心运营商。云厂商本身仅在供给侧显著外售基础设施时纳入观察，不作为主筛对象。

入口来源：

- A 类：公开 AI 基础设施 ETF/科技 ETF 重仓、公司新闻和财报中反复出现的活跃标的。
- B 类：2026 年 AI/HBM/电力/冷却主题涨幅和事件驱动标的，免费公开来源无法完整复原 30/90 日涨幅榜，已列为缺失项。
- C 类：市值锚定，覆盖美股、A 股、港股、台湾、韩国、日本、欧洲。

公开 ETF 证据：VistaShares AIS 把 AI 基础设施定义为高性能 AI 半导体、AI 数据中心和 AI 应用，且其 Bill of Materials 明确包括 power/cooling、servers、networking、storage 等数据中心项目；AIS 2026-08-06 前十大含 MU、SK hynix、AMD、VRT、TSM、MRVL、INTC、NVDA、工业富联。State Street XLK 2026-08-05 指数前十大含 NVDA、AVGO、AMD、MU、CSCO、INTC、AMAT、LRCX，半导体设备权重约 44.9%。  
来源：VistaShares AIS https://www.vistashares.com/etf/ais/ ；XLK https://www.ssga.com/us/en/institutional/etfs/state-street-technology-select-sector-spdr-etf-xlk

### 1.1 全市场扫描池

市值为 2026-07-31 附近公开价格和股本口径的粗略量级，非交易终端精确值；缺失项在第 7 节列明。

| 公司名 | 代码 | 市场 | 市值量级 | 主业一句话 | 该行业占比 | 入选类别 |
|---|---:|---|---:|---|---:|---|
| NVIDIA | NVDA | 美股 | ≈4.9T USD | AI GPU、NVLink/InfiniBand/Ethernet、CUDA 平台 | >80% | A/B/C |
| TSMC | 2330.TW/TSM | 台/美 | ≈2.0T+ USD | 先进制程代工，NVIDIA/AMD/ASIC 产能瓶颈 | >60% | A/C |
| Broadcom | AVGO | 美股 | ≈1.9T USD | AI ASIC、网络芯片、VMware 基础设施软件 | 40%-60% | A/B/C |
| ASML | ASML | 荷/美 | ≈0.7T USD | EUV/DUV 光刻机 | 50%+ | C |
| AMD | AMD | 美股 | ≈0.8T USD | GPU/CPU/网络加速器 | 45%-60% | A/B/C |
| Micron | MU | 美股 | ≈1.0T USD | DRAM/HBM/NAND | 60%+ | A/B/C |
| SK hynix | 000660.KS | 韩国 | ≈0.4T USD | HBM/DRAM，AI GPU 内存核心供应商 | 60%+ | A/B/C |
| Samsung Electronics | 005930.KS | 韩国 | ≈0.5T USD | 存储、晶圆代工、服务器组件 | 30%-45% | C |
| Intel | INTC | 美股 | ≈0.4T USD | CPU、AI 加速器、代工 | 30%-45% | A/B/C |
| Marvell | MRVL | 美股 | ≈0.1T USD | 定制硅、DPU、光互连 DSP | 50%+ | A/B |
| Arista Networks | ANET | 美股 | ≈0.2T USD | 云数据中心交换机、AI 后端网络 | 70%+ | A/B/C |
| Cisco | CSCO | 美股 | ≈0.25T USD | 网络设备、安全和数据中心网络 | 30%-40% | A/C |
| Astera Labs | ALAB | 美股 | ≈30B-50B USD | PCIe/CXL/以太网连接芯片 | >80% | B |
| Credo | CRDO | 美股 | ≈20B-40B USD | 高速 SerDes/有源电缆芯片 | >70% | B |
| Coherent | COHR | 美股 | ≈20B-40B USD | 光模块、激光、硅光材料 | 40%-60% | B |
| Lumentum | LITE | 美股 | ≈10B-20B USD | 光通信器件 | 40%-60% | B |
| Fabrinet | FN | 美股 | ≈10B USD | 光通信制造服务 | 40%-60% | B |
| Amphenol | APH | 美股 | ≈100B+ USD | 高速连接器、电缆 | 30%-45% | A/C |
| Corning | GLW | 美股 | ≈50B USD | 光纤、玻璃、连接材料 | 30%-40% | B/C |
| Dell | DELL | 美股 | ≈100B+ USD | AI 服务器和企业基础设施 | 30%-45% | A/C |
| Super Micro Computer | SMCI | 美股 | ≈30B-60B USD | AI 服务器整机 | >70% | A/B |
| HPE | HPE | 美股 | ≈30B-50B USD | 服务器、网络、HPC | 40%-60% | A/C |
| Lenovo | 0992.HK | 港股 | ≈20B USD | AI 服务器、PC、企业基础设施 | 30%-40% | A/C |
| Quanta Computer | 2382.TW | 台湾 | ≈40B-60B USD | 云服务器 ODM | 50%+ | A/C |
| Wiwynn | 6669.TW | 台湾 | ≈30B-50B USD | 云服务器 ODM | >70% | A/B |
| Foxconn Industrial Internet | 601138.SH | A 股 | ≈70B-100B USD | AI 服务器/网络设备制造 | 50%+ | A/B/C |
| Hon Hai Precision | 2317.TW | 台湾 | ≈80B-120B USD | 服务器、电子制造 | 30%-45% | A/C |
| Vertiv | VRT | 美股 | ≈70B-90B USD | UPS、配电、液冷、热管理 | >70% | A/B/C |
| Eaton | ETN | 美股 | ≈160B USD | 电力管理、配电、热管理并购 | 30%-45% | A/B/C |
| Schneider Electric | SU.PA | 法国 | ≈150B-180B USD | 电气自动化、数据中心电力 | 30%-45% | A/C |
| Siemens Energy | ENR.DE | 德国 | ≈80B-120B USD | 燃机、电网、电力设备 | 30%-45% | B/C |
| GE Vernova | GEV | 美股 | ≈250B+ USD | 燃机、电网、电力系统 | 30%-45% | B/C |
| Caterpillar | CAT | 美股 | ≈250B+ USD | 发电机组、工程设备 | <30%，非纯正 | B/C |
| Comfort Systems USA | FIX | 美股 | ≈30B-50B USD | 数据中心机电工程 | 40%-60% | B |
| Modine | MOD | 美股 | ≈10B USD | 数据中心冷却 | 40%-60% | B |
| Carrier | CARR | 美股 | ≈60B USD | HVAC/冷却 | <30%，非纯正 | C |
| nVent | NVT | 美股 | ≈15B-25B USD | 机柜、电气连接和液冷外壳 | 30%-45% | B |
| Delta Electronics | 2308.TW | 台湾 | ≈40B-60B USD | 电源、风扇、热管理 | 40%-60% | A/C |
| Lite-On | 2301.TW | 台湾 | ≈10B-20B USD | 电源、光电组件 | 30%-45% | B |
| Digital Realty | DLR | 美股 | ≈60B-80B USD | 数据中心 REIT | >70% | A/C |
| Equinix | EQIX | 美股 | ≈80B-100B USD | 数据中心互联 REIT | >70% | A/C |
| GDS | GDS | 美/港 | ≈10B-20B USD | 中国/亚洲数据中心 | >70% | B |
| Chindata/秦淮数据 | 未上市/并购后 | 私有 | 缺失 | 亚洲数据中心运营 | >70% | 私有观察 |
| Cerebras | 未上市 | 私有 | 私募估值缺失 | Wafer-scale AI 系统 | >80% | 未来 IPO |
| CoreWeave | CRWV | 美股 | ≈80B-120B USD | GPU 云/AI 数据中心运营 | >80% | B/C |
| xAI / OpenAI / Anthropic | 未上市 | 私有 | 缺失 | AI 模型和算力需求方 | 非基础设施 | 需求端观察 |

## 2. 粗筛：价值投资 5 条硬指标

硬指标口径：PE/FCF 用 2026-07-31 附近价格和已披露 2026 指引或近四季 run-rate 粗估；ROE、现金流、负债率以最新已披露财报为主。结论分为“保留、标黄保留、淘汰”。

| 公司 | PE/估值 | ROE | 现金流/净利 | 负债率 | 护城河 | 综合 | 留/弃 | 淘汰理由 |
|---|---:|---:|---:|---:|---:|---|---|---|
| NVIDIA | 前瞻 PE 约 35-45x，偏贵 | 远超 15% | CFO 强，Q1 FY27 FCF 48.6B | 低 | ★★★★★ | 4.5/5 | 保留 | 估值高，但平台垄断、软件生态和现金流极强 |
| TSMC | 前瞻 PE 约 24-30x | >25% | OCF 强但 capex 高 | <60% | ★★★★★ | 5/5 | 保留 | 先进制程瓶颈，估值相对 NVDA 更有安全边际 |
| Broadcom | 前瞻 PE 约 30-35x | 高但受并购会计影响 | Q2 FCF 10.3B | 并购后杠杆偏高 | ★★★★☆ | 4/5 | 保留 | 资产负债率/无形资产高，软件并购复杂度高 |
| Arista | 前瞻 PE 约 45-55x | >25% | Q1 CFO 1.69B | 低 | ★★★★ | 4/5 | 保留 | 客户集中于大云厂，估值高；Q2 财报在截止日后 |
| Micron | 周期低 PE 幻觉 | 周期上行极高 | Q3 CFO 25.4B | 中 | ★★★ | 3.5/5 | 标黄保留 | HBM 强，但存储周期性和资本开支强度高 |
| Vertiv | 前瞻 PE 约 25-30x | 改善至高位 | Q2 OCF 1.1B，FCF 0.93B | 净现金 | ★★★★ | 4.5/5 | 保留 | 订单强，直接暴露电力/液冷；需监测周期和产能 |
| Eaton | 前瞻 PE 约 30x | >15% | Q1 FCF 转强 | 并购后上升 | ★★★★ | 4/5 | 保留 | AI 纯度不如 Vertiv，且 Boyd 并购消化需验证 |
| GE Vernova | PE 高、重估快 | 改善中 | Q2 FCF 5.1B | 低/改善 | ★★★ | 3.5/5 | 标黄保留 | 电力瓶颈真实，但燃机/电网周期和执行风险高 |
| ASML | PE 约 30x+ | >30% | 强但订单周期波动 | 低 | ★★★★★ | 4/5 | 保留 | 终极瓶颈强，但 AI 数据中心收入是间接暴露 |
| SK hynix | 周期 PE 低 | 周期上行极高 | 改善强 | 中 | ★★★★ | 4/5 | 保留 | HBM 领先，但存储周期和韩国资本开支竞赛风险 |
| AMD | 前瞻 PE 高 | <15%/改善 | FCF 弱于 NVDA | 低 | ★★★ | 3/5 | 淘汰 | 截止日前 Q2 未披露；GPU 生态劣势明显 |
| Intel | 估值难以用 PE | ROE 弱/亏损压力 | FCF 压力 | 高 | ★★☆ | 2/5 | 淘汰 | 转型期、代工资本开支重、质量指标不足 |
| Marvell | PE 高/利润低 | <15% | FCF 有但质量弱 | 中 | ★★★ | 3/5 | 淘汰 | AI ASIC/光互连弹性好，但财务质量不够稳定 |
| Astera Labs | 高 PS/高 PE | 新上市，高波动 | 正在验证 | 低 | ★★★ | 3/5 | 淘汰 | 估值透支，客户/产品集中 |
| Credo | 高 PS/高 PE | 不稳定 | 不稳定 | 低 | ★★☆ | 2.5/5 | 淘汰 | 小盘弹性强，但不符合价值投资现金流门槛 |
| Coherent/Lumentum/Fabrinet | 周期估值分化 | 不稳定 | 不稳定 | 中 | ★★☆ | 2.5/5 | 淘汰 | 光模块景气强，但产品替代和价格压力大 |
| Dell/SMCI/HPE | PE 不高 | 中低 | 营运资金波动大 | 中 | ★★ | 2.5/5 | 淘汰 | 服务器整机毛利低，供应链和应收/库存风险高 |
| Quanta/Wiwynn/FII/Hon Hai | PE 中等 | 中高 | 周期波动 | 中 | ★★☆ | 3/5 | 淘汰 | ODM 规模强但议价权弱，利润池薄 |
| Schneider | PE 中高 | >15% | 稳健 | 中 | ★★★★ | 4/5 | 保留但未进精析 | 质量好，但数据中心纯度和可得财务细分不足 |
| Comfort Systems/Modine/nVent/Delta | PE 高低不一 | 多数改善 | 分化 | 中 | ★★☆-★★★ | 3/5 | 淘汰/观察 | 直接受益但规模、覆盖和周期数据不足 |
| DLR/EQIX/GDS/CoreWeave | EV/EBITDA/FFO 高 | REIT/云运营不适用 | capex 重 | 高 | ★★★ | 2.5/5 | 淘汰 | 资产重、融资敏感，和“卖铲子”利润池不同 |

粗筛保留 10 家：NVIDIA、TSMC、Broadcom、Arista、Micron、Vertiv、Eaton、GE Vernova、ASML、SK hynix。

## 3. 精细分析

### NVIDIA（NVDA）

一句话商业模式：把 GPU、网络、系统、CUDA/软件栈打包卖给 hyperscaler、AI 云、企业和主权 AI 项目，按硬件平台、系统集成和软件生态变现。

财务质量：截至 2026-07-31 可用的最新完整财报是 FY2027 Q1，NVIDIA 披露收入 816 亿美元，同比增长 85%；Data Center 收入 752 亿美元，同比增长 92%；GAAP 毛利率 74.9%；GAAP EPS 2.39 美元。公司同季经营现金流 503 亿美元、自由现金流 486 亿美元，现金生成能力已是“类平台垄断”水平。来源：NVIDIA Q1 FY2027 新闻稿 https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-First-Quarter-Fiscal-2027/default.aspx

护城河深度：护城河来自 CUDA/开发者生态、NVLink/NVSwitch/InfiniBand/以太网系统设计、GPU 架构节奏、封装/HBM/供应链优先权、客户迁移成本。未来五年护城河大概率仍在，但最大风险是客户自研 ASIC 和推理成本下降改变边际增量利润。

主要风险：1. 大客户自研 ASIC 降低 GPU 增量份额；2. 对台积电、CoWoS、HBM 供应链集中；3. 出口管制和主权 AI 地缘风险。

估值快评：2026-07-31 附近市值约 4.86 万亿美元，估值已经反映高增长和高利润率。不是便宜公司，而是“最好生意以不便宜价格出售”。进入终选：是。理由是 AI 数据中心基础设施绕不开它。

### TSMC（2330.TW / TSM）

一句话商业模式：为全球芯片设计公司制造最先进逻辑芯片，按晶圆和先进封装产能收费。

财务质量：TSMC 2026 Q2 披露美元收入 402 亿美元，毛利率 67.7%，营业利润率 60.3%；2nm 占晶圆收入 3%，3nm 占 30%，5nm 占 33%，先进节点贡献突出。3Q26 指引收入 446-458 亿美元，毛利率 65%-67%，营业利润率 56%-58%。来源：TSMC 2026 Q2 results https://investor.tsmc.com/english/quarterly-results/2026/q2

护城河深度：护城河来自工艺良率、客户协同、资本开支规模、EUV 工艺学习曲线、先进封装和供应链生态。5 年后仍在的概率很高，因为先进制程不是单点技术，而是持续资本、人才、设备、客户设计协同的复利系统。

主要风险：1. 台湾地缘政治和客户集中；2. 海外厂成本稀释利润率；3. AI 需求若放缓，先进封装/先进制程扩产可能造成短期折旧压力。

估值快评：相比 NVIDIA，TSMC 的利润池更“基础设施化”，弹性低一些，但估值通常更接近传统半导体优质龙头。进入终选：是。它是高确定性低弹性的巴菲特型核心。

### Broadcom（AVGO）

一句话商业模式：为 hyperscaler 提供定制 ASIC、网络芯片，同时通过 VMware 获取企业基础设施软件现金流。

财务质量：Broadcom FY2026 Q2 披露收入 221.87 亿美元，同比增长 48%；GAAP 净利润 93.10 亿美元；经营现金流 104.93 亿美元，自由现金流 102.62 亿美元；Q3 FY2026 指引收入约 294 亿美元。来源：Broadcom Q2 FY2026 新闻稿 https://www.broadcom.com/company/news/financial-releases/64371 ；SEC 10-Q https://www.sec.gov/Archives/edgar/data/1730168/000173016826000054/avgo-20260503.htm

护城河深度：定制 ASIC 客户关系、网络芯片规模、IP 组合、企业软件续费构成护城河。问题是 VMware 并购使财务结构、无形资产和客户关系更复杂，报表可读性低于纯硬件平台。

主要风险：1. 少数 hyperscaler ASIC 项目集中；2. 软件并购整合与客户反弹；3. 杠杆和无形资产导致传统资产负债率指标失真。

估值快评：强现金流、强资本配置，但估值不低。进入终选：否。不是质量问题，而是与 NVIDIA/TSMC 在半导体利润池重叠，组合需要保留物理基础设施敞口。

### Arista Networks（ANET）

一句话商业模式：向云厂商、AI 集群和大型企业销售高性能交换机、EOS 软件和数据中心网络系统。

财务质量：截止日前可用最新为 Q1 2026，收入 27.09 亿美元，同比增长 35.1%，经营现金流 16.94 亿美元；资产负债表现金和有价证券充足，总负债 81.69 亿美元、股东权益 134.87 亿美元。来源：Arista Q1 2026 SEC exhibit https://www.sec.gov/Archives/edgar/data/1596532/000159653226000074/ex991q126-earningsrelease.htm

护城河深度：EOS 软件、一致性网络架构、云客户验证周期、低延迟高可靠工程能力是护城河。AI 后端网络从 InfiniBand 转向以太网的趋势有利于 Arista。

主要风险：1. Microsoft/Meta 等大客户集中；2. NVIDIA Spectrum-X 和白盒交换机竞争；3. 估值高，对增速降档敏感。

估值快评：好公司，估值偏满。进入终选：否。网络层确定性强，但与 NVIDIA 平台层存在竞争/依赖交错，风险收益不如 Vertiv 的新利润池。

### Micron（MU）

一句话商业模式：生产 DRAM、HBM、NAND，把 AI 训练/推理集群所需内存带宽和容量卖给平台与服务器客户。

财务质量：Micron FY2026 Q3 收入 414.6 亿美元，GAAP 净利润 282.4 亿美元，经营现金流 253.9 亿美元，调整后自由现金流 183.0 亿美元，现金与投资 302 亿美元。来源：Micron Q3 FY2026 https://micron.gcs-web.com/news-releases/news-release-details/micron-technology-inc-reports-record-results-third-quarter

护城河深度：HBM 技术、客户认证、产能和工艺节点有护城河，但存储行业的本质仍是周期性资本开支和价格波动。HBM 长约和战略客户协议能提升稳定性，但不能完全消灭周期。

主要风险：1. HBM 价格和供需拐点；2. 韩国与美国扩产竞赛；3. NAND/传统 DRAM 拖累综合利润率。

估值快评：当前 PE 可能看起来低，但这是周期高点盈利。进入终选：否，列入观察。若 HBM 合同把盈利稳定性从周期品改造成长期协议型利润池，可重审。

### Vertiv（VRT）

一句话商业模式：向数据中心提供 UPS、配电、机柜、热管理、液冷和服务，把高密度 AI 机房的电力与散热复杂度产品化。

财务质量：Vertiv 2026 Q2 披露销售额 32.74 亿美元，同比增长 24%；调整后营业利润率 22.6%；经营现金流 11.00 亿美元、调整后自由现金流 9.25 亿美元，并实现净现金头寸。公司把 2026 年收入指引上调到 138-142 亿美元，调整后 EPS 6.65-6.75 美元，调整后 FCF 24-26 亿美元。来源：Vertiv Q2 2026 https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Second-Quarter-2026-with-Diluted-EPS-Growth-of-53-Adjusted-Diluted-EPS-Growth-of-60-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/default.aspx

护城河深度：护城河不是专利垄断，而是客户认证、项目交付、服务网络、系统集成和“出故障成本极高”的转换成本。液冷和高功率机柜提升了工程复杂度，有利于龙头。

主要风险：1. 数据中心建设节奏放缓导致订单消化；2. 高增长引发交付和质量风险；3. 竞争者 Eaton/Schneider/Delta/Modine 抢份额。

估值快评：相对传统工业很贵，相对 AI 物理瓶颈仍可解释。进入终选：是。它是组合中最高弹性的物理基础设施候选。

### Eaton（ETN）

一句话商业模式：电力管理公司，向数据中心、工业、楼宇、航空等终端卖配电、开关、电源管理和热管理组件。

财务质量：Eaton Q1 2026 销售 75 亿美元，同比增长 17%；经营现金流 5.07 亿美元，自由现金流 3.14 亿美元；Electrical Americas 12 个月滚动订单加速 42%，由数据中心动能驱动；公司还完成 Boyd Thermal 等 110 亿美元战略并购。来源：Eaton Q1 2026 https://www.eaton.com/us/en-us/company/news-insights/news-releases/2026/eaton-reports-record-first-quarter-2026-results.html

护城河深度：品牌、渠道、认证、安装基础和电力系统集成能力强。相比 Vertiv，Eaton 更稳、更分散，但 AI 数据中心纯度低。

主要风险：1. 并购后杠杆和整合；2. 传统工业周期稀释 AI 主题；3. 估值已反映数据中心成长。

估值快评：好公司，适合更保守的工业电气组合。进入终选：否。若不接受 Vertiv 的波动，Eaton 是替代。

### GE Vernova（GEV）

一句话商业模式：提供燃机、电网、电气化设备，受益于数据中心带来的电力瓶颈。

财务质量：GE Vernova Q2 2026 订单 242 亿美元，有机增长 88%；收入 111 亿美元；经营现金流 55 亿美元，自由现金流 51 亿美元；现金余额 131 亿美元；2026 年 FCF 指引上调至 115-125 亿美元。来源：GE Vernova Q2 2026 https://www.gevernova.com/news/press-releases/ge-vernova-reports-second-quarter-2026-financial-results-raises-2026-financial

护城河深度：燃机技术、服务存量、电网设备交付能力强；但它不是纯数据中心公司，而是电气化周期的综合受益者。

主要风险：1. 燃机周期和项目交付；2. 政策/能源转型方向变化；3. 重估过快导致安全边际不足。

估值快评：电力瓶颈很真，但股价重估也很快。进入终选：否。放入电力瓶颈观察池。

### ASML（ASML）

一句话商业模式：向晶圆厂出售 EUV/DUV 光刻机和服务，是先进制程供给的上游瓶颈。

财务质量：ASML 质量长期优秀，ROE 和现金流强，但订单呈半导体资本开支周期波动。AI 数据中心拉动先进逻辑/HBM 先进封装，但 ASML 的收入传导是间接的。

护城河深度：EUV 垄断、供应链复杂度、客户工艺协同，属于全球最深护城河之一。

主要风险：1. 出口管制；2. 客户资本开支周期；3. High-NA EUV 节奏和客户采用率。

估值快评：极好公司，但作为 AI 数据中心基础设施三选一，它与 TSMC 的“先进制程瓶颈”重叠。进入终选：否。

### SK hynix（000660.KS）

一句话商业模式：提供 HBM/DRAM，是 AI GPU 性能的内存带宽瓶颈。

财务质量：HBM 需求推动盈利强劲修复，AIS ETF 把 SK hynix 列为 2026-08-06 最大持仓之一，显示市场认可其 AI 基础设施纯度。来源：VistaShares AIS https://www.vistashares.com/etf/ais/

护城河深度：HBM 工艺、封装、客户认证有护城河，且与 NVIDIA 平台绑定较深。但存储行业历史上供给扩张会破坏长期超额收益。

主要风险：1. HBM 价格周期；2. 三星/Micron 追赶；3. 韩股公司治理和资本开支纪律。

估值快评：弹性强，但周期属性重。进入终选：否。作为期权型可替代 Vertiv，但本报告选择产业链互补性更强的 Vertiv。

## 4. 终选三家四大师深度分析

### 4.1 NVIDIA：核心平台，但估值门最严格

段永平视角：NVIDIA 做的是“把算力变成可用生产资料”的生意。单卖 GPU 不是本质，真正的生意是让客户用最短时间部署、训练、推理和运维 AI 系统。它的本分是持续提升每瓦性能、系统吞吐、软件可用性和开发者效率。只要客户不是只买芯片，而是买完整的 AI factory 交付确定性，NVIDIA 就不是普通半导体公司。

巴菲特视角：

| 护城河 | 强度 | 具体证据 |
|---|---:|---|
| 品牌/定价权 | ★★★★★ | H100/Blackwell/Rubin 平台成为 AI 算力默认选项 |
| 转换成本 | ★★★★★ | CUDA、库、模型优化、运维工具链迁移成本高 |
| 网络效应 | ★★★★☆ | 开发者、框架、云实例和生态伙伴围绕 NVIDIA 优化 |
| 规模效应 | ★★★★★ | 采购、封装、网络、系统集成和软件研发规模优势 |
| 技术/资源壁垒 | ★★★★★ | GPU、NVLink、网络、系统、软件全栈能力 |

10 年后护城河仍在的概率高，但形态会从“GPU 卡”转成“AI 工厂平台”。安全边际不在当前估值，而在极高现金流、平台替代难度和客户 capex 刚性。

芒格视角：最可能失败的路径是：大客户 ASIC 在推理侧取得足够性价比，NVIDIA 增量毛利率下降；供应链或地缘约束使先进芯片无法交付；AI 应用回报不足导致 hyperscaler capex 降档。聪明人不买的理由很充分：市值已近全球最大，预期极高，任何毛利率或增速放缓都可能引发估值压缩。最坏情景可用“平台仍强但增长降档”的 25x FCF 估值，若未来稳态 FCF 1500 亿美元，对应 3.75 万亿美元，低于 2026-07-31 附近市值，说明当前安全边际不足。

李录视角：NVIDIA 处于文明级趋势，但它不是唯一受益者。AI 对算力的需求类似电气化早期的发电机和电网，也类似 PC/互联网早期的 CPU/网络设备。终局可能不是赢家通吃，但会高度集中。NVIDIA 最大问题是“太明显”：好生意不等于任何价格都合理。

综合推荐度：★★★★☆  
仓位类型：核心，但只在估值门内进入  
建议买入区间：回调 25%-35%，或前瞻 PE <= 28x / FCF 收益率 >= 3.5%  
建议持仓比例：AI 基础设施主题仓位 35%-45%  
关键监测指标：Data Center 增速、毛利率、Blackwell/Rubin 交付、hyperscaler 自研 ASIC 订单、出口管制。

### 4.2 TSMC：最像“桥梁收费站”的确定性资产

段永平视角：TSMC 做的是“帮全世界最好的芯片设计公司把图纸变成量产芯片”的生意。它的本分是良率、交付、保密、工艺领先和资本纪律。只要先进制程难度继续上升，客户越强，TSMC 越重要。

巴菲特视角：

| 护城河 | 强度 | 具体证据 |
|---|---:|---|
| 品牌/定价权 | ★★★★☆ | 客户愿意为良率、交付和工艺领先付溢价 |
| 转换成本 | ★★★★★ | 设计、PDK、良率爬坡、封装协同迁移成本极高 |
| 网络效应 | ★★★★ | 顶级客户、EDA、IP、设备商围绕其工艺生态协同 |
| 规模效应 | ★★★★★ | 资本开支、学习曲线和产能利用率优势 |
| 技术/资源壁垒 | ★★★★★ | 2/3/5nm 先进节点和先进封装综合能力 |

10 年后护城河大概率仍在。真正的安全边际来自它在客户价值链中的不可替代性，以及相对平台公司更低的估值泡沫。

芒格视角：失败路径主要是地缘冲突、海外扩张导致成本结构恶化、以及客户自研/ASIC 需求波动传导到先进制程利用率。聪明人不买的理由是：台湾单点风险无法通过财报完全建模；资本开支巨大；客户集中。最坏情景若地缘风险导致估值折价、利润率回落到 40%-45% 营业利润率，仍可能是一家高质量资产，但股权风险溢价会显著上升。

李录视角：TSMC 是文明级算力基础设施的“制造地基”。类比工业革命中的高精度机床和电气时代的电网设备。AI、手机、汽车、工业芯片都会用到先进制程或先进封装，需求不是单一应用。它未必赢者通吃，但领先者获得大部分高端利润。

综合推荐度：★★★★★  
仓位类型：核心/防守  
建议买入区间：前瞻 PE <= 24x 可积极；24-30x 分批；>30x 等待  
建议持仓比例：AI 基础设施主题仓位 35%-45%  
关键监测指标：3nm/2nm 占比、CoWoS/先进封装产能、毛利率、海外厂成本、地缘风险。

### 4.3 Vertiv：AI 机房物理瓶颈的高弹性候选

段永平视角：Vertiv 做的是“让高功率服务器房不掉电、不烧坏、能运维”的生意。AI 让机柜功率密度从传统数据中心走向液冷和更复杂供配电，客户买的是 uptime 和交付确定性。它的本分是工程可靠性、交付速度和服务响应。

巴菲特视角：

| 护城河 | 强度 | 具体证据 |
|---|---:|---|
| 品牌/定价权 | ★★★☆ | 在关键数字基础设施中有品牌和认证优势 |
| 转换成本 | ★★★★ | 机房电力/热设计嵌入工程方案，替换成本高 |
| 网络效应 | ★★ | 不明显，更多是安装基础和服务网络 |
| 规模效应 | ★★★★ | 全球制造、服务和项目交付规模 |
| 技术/资源壁垒 | ★★★★ | UPS、配电、热管理、液冷系统集成能力 |

10 年后护城河取决于 Vertiv 能否把液冷和电力模块变成标准化平台，而不是一次性项目工程公司。安全边际来自 2026 年快速增长同时已转为净现金和强 FCF。

芒格视角：失败路径是数据中心建设周期过热后回落、项目交付复杂度引发质量/成本事故、竞争者用价格或渠道抢份额。聪明人不买的理由是：工业公司被市场按 AI 成长股估值，若订单增速放缓，估值压缩会很痛。最坏情景可按传统优质工业 15x EBITDA 或 18x EPS 估值，若 2026 调整 EPS 6.7 美元且增长降档，股价下行空间不小。

李录视角：Vertiv 不是文明级平台本身，而是文明级算力趋势中的“铲子和电表”。AI 数据中心的物理约束很硬：电力、散热、施工、并网都不能靠软件跳过。历史类比是互联网机房建设期的电力和冷却供应商，但这次机柜功率密度更高，供应商的工程价值更大。

综合推荐度：★★★★☆  
仓位类型：卫星/高弹性  
建议买入区间：EV/EBITDA <= 22x 或 FCF 收益率 >= 4%；若订单转弱则等待  
建议持仓比例：AI 基础设施主题仓位 15%-25%  
关键监测指标：订单、积压订单、液冷收入占比、调整后 FCF、交付周期、毛利率、质量事故。

## 5. 组合表

| 公司 | 类型 | 推荐度 | 建议仓位 | 核心逻辑 | 关键风险 |
|---|---|---:|---:|---|---|
| TSMC | 核心/防守 | ★★★★★ | 35%-45% | 先进制程和封装瓶颈，估值相对更可接受 | 地缘、海外厂成本、capex 周期 |
| NVIDIA | 核心/平台 | ★★★★☆ | 35%-45% | AI 算力平台事实标准，现金流极强 | 估值高、自研 ASIC、出口管制 |
| Vertiv | 卫星/弹性 | ★★★★☆ | 15%-25% | 电力/液冷/热管理成为 AI 机房硬约束 | 数据中心建设周期、交付、竞争 |

替代组合：

- 更保守：TSMC + NVIDIA + Eaton。
- 更半导体化：NVIDIA + TSMC + Broadcom。
- 更高弹性：NVIDIA + Vertiv + Micron 或 SK hynix。

## 6. ETF 替代

| ETF | 市场 | 用途 | 注意事项 |
|---|---|---|---|
| AIS | 美股 | 最贴近 AI 基础设施 Bill of Materials，覆盖半导体、存储、电力、服务器 | 主动/主题 ETF，费用和换手需关注 |
| XLK | 美股 | 大型科技/半导体 Beta，流动性好 | 含 Apple/Microsoft 等非基础设施权重 |
| 2806.HK Global X AI Infrastructure ETF | 港股 | 港股账户可用的 AI 基建主题替代 | 规模较小、流动性和跟踪误差需核查 |

## 7. 缺失项与待核实数据

明确缺失：

- 无法在免费公开网页中稳定还原截至 2026-07-31 的全球全市场 30 日成交额排名、30/90 日涨幅榜和每只股票精确市值；本报告用公开 ETF 持仓、公司财报、主题新闻和市值锚定替代。
- A 股/港股/台股/韩股部分公司“AI 数据中心收入占比”缺少统一披露，采用业务结构和公开 ETF/行业归类估算。
- 私有公司如 Cerebras、xAI、OpenAI、Anthropic 的估值和收入并非统一审计口径，不进入上市公司三选。
- 截止日 2026-07-31 当天之后披露的 AMD Q2 2026、Arista Q2 2026、部分 8 月公司新闻不纳入打分。

待更新：

- NVIDIA FY2027 Q2 财报：验证 Q2 收入 910 亿美元指引、Data Center 中国收入缺口、毛利率。
- AMD Q2 2026：截止日后披露，需补入数据中心 GPU/CPU 收入、毛利率和 FCF。
- Arista Q2 2026：截止日后披露，需补入 AI 后端网络增速和客户集中度。
- Vertiv Q3 2026：跟踪订单、液冷收入、项目交付和 FCF。
- TSMC 2026 Q3：跟踪 2nm/3nm/5nm 占比、CoWoS 扩产和毛利率。
- Micron/SK hynix：跟踪 HBM 合约时长、价格和 2027 供给扩张。

## 8. 整体行业位置判断

阶段：扩张期中段，局部过热。需求端仍由 hyperscaler、AI 云、主权 AI 和企业推理驱动；供给端瓶颈从 2023-2024 年 GPU 稀缺，扩展到 2025-2026 年先进封装、HBM、电力、液冷、并网和施工周期。

估值状态：半导体平台龙头估值偏高；存储看似低 PE 但带周期高点风险；电气/冷却龙头已从传统工业估值重定价为 AI 基建成长股。行业不是便宜区，必须设估值门。

资金状态：AIS 截至 2026-07-31 的 1 年市场价格回报约 114.8%，说明主题资金已经拥挤；这强化了“只买高质量且过估值门”的纪律。

## 9. 信息充分度自评

| 维度 | 等级 | 说明 |
|---|---|---|
| 公司财务数据完整性 | B | 美股龙头和台积电较充分；A/H/日韩部分细分收入缺失 |
| 估值数据时效性 | C | 免费公开源无法完整复原 2026-07-31 全市场精确收盘市值和 PE |
| 行业格局判断 | B | ETF Bill of Materials、财报和订单证据一致，但小盘/亚洲标的覆盖不完全 |
| 管理层信息 | B | 龙头信息充分，私有公司和部分亚洲公司不足 |

## 10. 资料来源清单

- VistaShares AIS ETF：AI 基础设施定义、持仓、行业/地区暴露、Bill of Materials。https://www.vistashares.com/etf/ais/
- State Street XLK：科技/半导体权重与大型持仓参照。https://www.ssga.com/us/en/institutional/etfs/state-street-technology-select-sector-spdr-etf-xlk
- Global X AI Infrastructure ETF Hong Kong：港股主题 ETF 参照。https://www.globalxetfs.com.hk/funds/global-x-ai-infrastructure-etf/
- NVIDIA Q1 FY2027 results。https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-First-Quarter-Fiscal-2027/default.aspx
- TSMC 2026 Q2 quarterly results。https://investor.tsmc.com/english/quarterly-results/2026/q2
- Broadcom Q2 FY2026 release。https://www.broadcom.com/company/news/financial-releases/64371
- Broadcom FY2026 Q2 10-Q。https://www.sec.gov/Archives/edgar/data/1730168/000173016826000054/avgo-20260503.htm
- Arista Q1 2026 earnings release exhibit。https://www.sec.gov/Archives/edgar/data/1596532/000159653226000074/ex991q126-earningsrelease.htm
- Micron FY2026 Q3 results。https://micron.gcs-web.com/news-releases/news-release-details/micron-technology-inc-reports-record-results-third-quarter
- Vertiv Q2 2026 results。https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Second-Quarter-2026-with-Diluted-EPS-Growth-of-53-Adjusted-Diluted-EPS-Growth-of-60-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/default.aspx
- Eaton Q1 2026 results。https://www.eaton.com/us/en-us/company/news-insights/news-releases/2026/eaton-reports-record-first-quarter-2026-results.html
- GE Vernova Q2 2026 results。https://www.gevernova.com/news/press-releases/ge-vernova-reports-second-quarter-2026-financial-results-raises-2026-financial

