# AI 数据中心基础设施产业链投资研究报告

截止日：2026-07-31  
生成日：2026-08-07（本机 `date`：Fri Aug 7 23:52:19 CST 2026）  
范围：只研究 AI 数据中心“基础设施”链条，不含纯 AI 应用、SaaS 或模型公司。  
结论性质：研究与组合建议，不构成交易指令；未登录、未发布、未交易、未读取 secrets。

## 0. 一页结论

AI 数据中心基础设施不是单一行业，而是“半导体资本品 + 高端制造 + 电力工程 + 云租赁”的复合产业链。到 2026-07-31，投资逻辑已从“GPU 短缺”扩展为“每瓦算力、每 GB/s 内存、每 Tbps 网络、每 MW 供电和冷却能力”的系统性瓶颈。

**主判断**：这是文明级趋势中的中期资本开支浪潮，确定性最高的利润池仍在芯片平台、HBM/先进封装、先进制程代工、AI 网络，以及高功率数据中心电力/热管理。风险最高的环节在重资产 GPU 云和高估值的二线设备商，因为它们同时承受客户集中、技术迭代、融资成本和折旧周期。

**主题组合建议（占投资者总组合的上限）**：保守型 8-10%，均衡型 12-15%，进取型最高 20%。单一主题不建议超过总资产 20%，因为 2026 年市场已把相当多的增长预期资本化。

**建议主题内配置**：

| 层级 | 主题仓位 | 标的 | 所属环节 | 核心逻辑 |
|---|---:|---|---|---|
| 核心仓位 | 50% | NVDA / TSM / AVGO | 加速器、代工、定制 ASIC+交换芯片 | 护城河最宽，订单能见度最高，利润池集中 |
| 卫星仓位 | 30% | MU / SK Hynix / ANET / VRT / ETN | HBM、以太网、制冷供配电 | 第二层瓶颈，增长弹性高 |
| 期权仓位 | 10% | CRWV / CLS / COHR / CIEN / SMCI | GPU 云、ODM、光互连、服务器 | 高 beta，高执行风险 |
| ETF 替代 | 10% | SMH / SOXX / IGV+数据中心 REIT 篮子 | 半导体及基础设施 | 不想承担个股判断时使用 |

**不建议追涨的区域**：负自由现金流且依赖外部融资的 AI 云、只靠单一大客户订单重估的供应链小票、以及把“AI 数据中心”作为营销标签但收入占比很低的多元化公司。

## 1. 投资逻辑链与验证

```
AI 模型训练与推理需求增长
    -> 单模型训练集群、在线推理吞吐、企业私有部署都需要更多加速计算
        -> 产生 GPU/ASIC、HBM、先进封装、以太网/光互连、电力和液冷瓶颈
            -> 云厂商和新型 GPU 云扩张资本开支
                -> 半导体、服务器、网络、供配电、制冷、数据中心地产分段受益
                    -> 最终由 AI 应用收入、云租赁价格和资本成本决定周期长度
```

| 环节 | 核心假设 | 验证证据 | 判断 |
|---|---|---|---|
| AI 需求 -> 算力需求 | 云和模型公司仍在扩张训练/推理容量 | Microsoft FY2026 Q3 call 称 calendar 2026 capex 约 1900 亿美元且 2026 年仍受产能约束；Amazon Q2 2026 称 AWS 年化收入 1690 亿美元、AWS 同比 +37%，TTM FCF 因 AI 投资转为 -76 亿美元；Meta Q2 2026 capex 310.8 亿美元，全年 capex 指引 1300-1450 亿美元 | 已验证，但需求弹性取决于 AI 收入兑现 |
| 算力需求 -> 硬件瓶颈 | GPU 不再是唯一瓶颈，HBM、网络、电力同样卡住交付 | NVIDIA FY2026 revenue 2159 亿美元、Data Center +68%；Micron FQ3 2026 revenue 414.6 亿美元，称 HBM4 已量产出货给 lead customer；Arista 2025 revenue 90 亿美元并强调 AI networking；Vertiv Q2 2026 sales +24%、全年有机增长指引约 30-32% | 已验证 |
| 硬件瓶颈 -> 产业链利润 | 瓶颈环节获得超额毛利和现金流 | TSMC 2Q26 gross margin 67.7%、operating margin 60.3%；Broadcom FY2025 adjusted EBITDA 430 亿美元、FCF 269 亿美元；Vertiv adjusted operating margin 指引 23.3-24.3% | 已验证 |
| 资本开支 -> 股票回报 | 订单增长能否超过估值收缩和折旧压力 | Oracle FY2026 FCF -237 亿美元但 RPO 6380 亿美元；CoreWeave Q1 2026 backlog 近 1000 亿美元，但 net loss 7.4 亿美元、interest expense 5.36 亿美元 | 分化；上游强于重资产运营 |

**已发生商业事件**：

| 事件 | 时间 | 含义 |
|---|---|---|
| OpenAI 与 Broadcom 宣布合作部署 10GW OpenAI-designed AI accelerators，计划 2026 下半年开始、2029 年完成 | 2025-10-13 | 定制 ASIC 与以太网成为 GPU 之外的核心增量 |
| Oracle FY2026 RPO 达 6380 亿美元，Q4 顺序增加 850 亿美元，主要来自大规模 AI 合同 | 2026-06-10 | AI 云需求已经进入多年合同和预付款形态 |
| CoreWeave Q1 2026 backlog 接近 1000 亿美元、active power 超 1GW，目标 2030 年超过 8GW | 2026-05-07 | GPU 云需求真实存在，但资本结构压力也真实 |
| Digital Realty Q2 2026 backlog 达 19 亿美元 annualized GAAP base rent，并于 7 月签署两份 hyperscale 租约 | 2026-07-23 | 数据中心地产/电力接入成为基础设施瓶颈 |

段永平追问：这个需求是真需求还是库存？答案是“两者都有”。云收入和多年合约是真需求，部分初创 GPU 租赁和二级供应链订单可能是库存/融资驱动需求。

## 2. 产业链全景图

```
上游
  EDA/IP -> 半导体设备 -> 晶圆代工 -> HBM/DRAM/NAND -> 先进封装/基板
      -> 加速器 GPU/ASIC/CPU/DPU

中游硬件
  AI 服务器/ODM -> 高速交换芯片 -> 交换机 -> 光模块/光器件/传输
      -> 机柜/母线/UPS/变压器/开关柜 -> 液冷/CDU/热管理

下游资产
  hyperscaler 自建数据中心 -> GPU 云/新型 AI cloud -> colocation/REIT
      -> 企业私有 AI 集群/主权 AI

辅助
  电网并网/发电/储能 -> 工程总包 -> 数据中心运维 -> 融资/租赁/REIT
```

| 环节 | 商业模式 | 毛利率区间 | 格局 | 壁垒 | 周期性 | 卡脖子程度 |
|---|---|---:|---|---|---|---|
| GPU/AI 加速器 | 卖平台和系统 | 65-75% | NVIDIA 主导，AMD/ASIC 追赶 | CUDA、软件生态、封装供应、客户锁定 | 中 | 极高 |
| 定制 ASIC/交换芯片 | 芯片设计+平台 | 55-75% | Broadcom/Marvell 寡头 | IP、客户共同设计、规模 | 中 | 高 |
| HBM/DRAM | 存储芯片 | 40-85%，强周期 | SK Hynix/Samsung/Micron 三强 | 制程、良率、客户认证 | 强 | 极高 |
| 晶圆代工/先进封装 | 制造服务 | 50-68% | TSMC 绝对领先 | 制程、资本、客户信任 | 中 | 极高 |
| 半导体设备 | 设备销售+服务 | 45-55% | ASML/AMAT/LAM/TEL | 专利、工艺 know-how | 强 | 高 |
| AI 服务器/ODM | 制造集成 | 6-15% | Dell/SMCI/Quanta/Foxconn/CLS | 供应链、认证、交付 | 强 | 中 |
| 以太网交换/网络 OS | 设备+软件 | 60-65% | Arista/Cisco + white box | 软件、客户嵌入 | 中 | 高 |
| 光模块/传输 | 器件+模块 | 30-45% | Coherent/Lumentum/Ciena/中际旭创等 | 良率、供应链、客户认证 | 强 | 高 |
| 供配电 | 设备+工程 | 30-45% | Eaton/Schneider/ABB/Siemens | 认证、渠道、项目经验 | 中 | 高 |
| 热管理/液冷 | 设备+服务 | 30-40% | Vertiv/Schneider/Eaton/nVent | 系统集成、可靠性 | 中 | 高 |
| 数据中心/REIT | 租金+电力容量 | EBITDA margin 45-65% | DLR/EQIX/GDS 等 | 土地、电力、互联 | 中 | 中高 |
| GPU 云 | 算力租赁 | 毛利可高，但 FCF 压力大 | CoreWeave/Nebius/Oracle/AWS/Azure/GCP | 芯片供给、融资、客户 | 很强 | 中 |

## 3. 全球上市公司扫描

市值为 2026-07-31 附近公开市场近似量级，精确数值随汇率和股价快速变化。信息充分度：A=一手披露充分；B=有公开财报但 AI 拆分不完整；C=AI 收入或小市值信息不足。

### 3.1 GPU/AI 加速器、ASIC、CPU/DPU

| Tier | 公司 | 代码/市场 | 近似市值 | 纯正度 | 位置 | 信息 |
|---|---|---|---:|---|---|---|
| 1 | NVIDIA | NVDA/Nasdaq | 约 4.9-5.1T 美元 | 高 | GPU、NVLink、系统、软件 | A |
| 1 | Broadcom | AVGO/Nasdaq | 约 1.8-2.0T 美元 | 中高 | 定制 ASIC、以太网交换芯片 | A |
| 1 | AMD | AMD/Nasdaq | 约 300-400B 美元 | 中高 | GPU、CPU、网络 | A |
| 2 | Marvell | MRVL/Nasdaq | 约 80-120B 美元 | 中 | 定制 ASIC、互连 | B |
| 4 | Intel | INTC/Nasdaq | 约 400B 美元以内 | 中低 | CPU、Gaudi、代工 | A |
| 4 | Qualcomm | QCOM/Nasdaq | 约 170B 美元 | 低 | 边缘 AI、推理芯片选项 | B |
| 未上市 | Cerebras、Groq、SambaNova、Tenstorrent | - | - | 高 | 另类 AI 加速器 | C |

### 3.2 代工、HBM、先进封装、设备

| Tier | 公司 | 代码/市场 | 近似市值 | 纯正度 | 位置 | 信息 |
|---|---|---|---:|---|---|---|
| 1 | TSMC 台积电 | TSM/NYSE, 2330.TW | 约 1.5-1.7T 美元 | 高 | 先进制程、CoWoS/封装 | A |
| 1 | SK Hynix | 000660.KS | 约 200B+ 美元 | 高 | HBM/DRAM | A |
| 1 | Micron | MU/Nasdaq | 约 200B+ 美元 | 高 | HBM/DRAM/NAND | A |
| 1 | Samsung Electronics | 005930.KS | 约 400B+ 美元 | 中 | HBM、DRAM、代工 | A |
| 1 | ASML | ASML/Nasdaq/Amsterdam | 约 350-450B 美元 | 高 | EUV 光刻 | A |
| 1 | Applied Materials | AMAT/Nasdaq | 约 150-200B 美元 | 中高 | 半导体设备 | A |
| 2 | Lam Research | LRCX/Nasdaq | 约 120-170B 美元 | 中高 | 刻蚀/沉积设备 | A |
| 2 | Tokyo Electron | 8035.T | 约 80-120B 美元 | 中高 | 半导体设备 | A |
| 2 | ASM International | ASM.AS | 约 30-50B 美元 | 中 | ALD 设备 | B |
| 2 | Advantest | 6857.T | 约 60-90B 美元 | 中 | 测试设备 | A |
| 2 | Disco | 6146.T | 约 30-50B 美元 | 中 | 晶圆切割/研磨 | B |
| 2 | Ibiden / Unimicron / Shinko | 4062.T / 3037.TW / 6967.T | 10-30B 美元 | 中 | ABF 基板/封装材料 | B |
| A股/H股 | 中芯国际、华虹、北方华创、中微公司、沪硅产业 | 688981/0981.HK 等 | - | 中低到中 | 中国半导体国产替代 | B |

### 3.3 服务器、ODM、EMS、整机

| Tier | 公司 | 代码/市场 | 近似市值 | 纯正度 | 位置 | 信息 |
|---|---|---|---:|---|---|---|
| 1 | Dell Technologies | DELL/NYSE | 约 100B+ 美元 | 中高 | AI 服务器、企业集群 | A |
| 2 | Super Micro Computer | SMCI/Nasdaq | 约 40-80B 美元 | 高 | AI 服务器 | B |
| 2 | Quanta | 2382.TW | 约 50-80B 美元 | 中高 | hyperscale ODM | B |
| 2 | Foxconn/Hon Hai | 2317.TW | 约 100B+ 美元 | 中 | AI 服务器、机柜 | B |
| 2 | Wistron / Wiwynn | 3231.TW / 6669.TW | 20-40B 美元 | 中高 | ODM、AI server | B |
| 2 | Celestica | CLS/NYSE, TSX | 约 20-40B 美元 | 高 | 数据中心交换/硬件平台 | A |
| A股 | 浪潮信息、工业富联、中科曙光 | 000977/601138/603019 | - | 中高 | 中国 AI 服务器 | B |

### 3.4 网络、光互连、传输

| Tier | 公司 | 代码/市场 | 近似市值 | 纯正度 | 位置 | 信息 |
|---|---|---|---:|---|---|---|
| 1 | Arista Networks | ANET/NYSE | 约 200B+ 美元 | 高 | AI Ethernet fabric | A |
| 1 | Cisco | CSCO/Nasdaq | 约 250B 美元 | 中 | 网络设备、光互连 | A |
| 2 | Coherent | COHR/NYSE | 约 20-40B 美元 | 中高 | 光器件/收发器 | A |
| 2 | Ciena | CIEN/NYSE | 约 15-30B 美元 | 中 | DCI/传输 | A |
| 2 | Lumentum | LITE/Nasdaq | 约 10-20B 美元 | 中 | 光器件 | B |
| 2 | Fabrinet | FN/NYSE | 约 10-20B 美元 | 中 | 光模块制造 | B |
| A股 | 中际旭创、新易盛、天孚通信、光迅科技 | 300308/300502/300394/002281 | - | 高 | 光模块/光器件 | B |
| 港股 | 华工科技等相关链条 | - | - | 中 | 光通信设备 | C |

### 3.5 供配电、制冷、液冷、工程

| Tier | 公司 | 代码/市场 | 近似市值 | 纯正度 | 位置 | 信息 |
|---|---|---|---:|---|---|---|
| 1 | Schneider Electric | SU.PA | 约 150B+ 美元 | 中高 | 配电、能源管理、数据中心系统 | A |
| 1 | Eaton | ETN/NYSE | 约 160B+ 美元 | 中高 | UPS、开关柜、配电、热管理并购 | A |
| 1 | Vertiv | VRT/NYSE | 约 70-100B 美元 | 高 | 关键电源、液冷、机柜 | A |
| 2 | ABB | ABB/NYSE, SIX | 约 100B+ 美元 | 中 | 电气自动化 | A |
| 2 | Siemens | SIE.DE | 约 150B+ 美元 | 中 | 电气化、楼宇、自动化 | A |
| 2 | nVent | NVT/NYSE | 约 15-25B 美元 | 中 | 机柜、热管理 | B |
| 2 | Comfort Systems / EMCOR | FIX / EME | 约 20-40B 美元 | 中 | 数据中心机电工程 | B |
| A股 | 科华数据、英维克、申菱环境、奥特迅、金盘科技 | 多市场 | - | 中 | UPS、温控、液冷、变压器 | B/C |

### 3.6 数据中心运营、云、REIT

| Tier | 公司 | 代码/市场 | 近似市值 | 纯正度 | 位置 | 信息 |
|---|---|---|---:|---|---|---|
| 1 | Microsoft | MSFT/Nasdaq | 约 3T 美元 | 中 | Azure AI 基础设施 | A |
| 1 | Amazon | AMZN/Nasdaq | 约 2.5-3T 美元 | 中 | AWS、Trainium、数据中心 | A |
| 1 | Alphabet | GOOGL/Nasdaq | 约 3-4T 美元 | 中 | GCP、TPU | A |
| 1 | Oracle | ORCL/NYSE | 约 350B+ 美元 | 中高 | OCI AI 云 | A |
| 2 | CoreWeave | CRWV/Nasdaq | 约 40-80B 美元 | 高 | GPU 云 | A |
| 2 | Digital Realty | DLR/NYSE | 约 60-80B 美元 | 中高 | 数据中心 REIT | A |
| 2 | Equinix | EQIX/Nasdaq | 约 80-100B 美元 | 中 | 互联型数据中心 | A |
| 2 | GDS / VNET | GDS/VNET | 小中市值 | 中 | 中国/亚洲数据中心 | B |
| 未上市 | OpenAI、Anthropic、xAI、Lambda、Crusoe、ScaleMatrix 等 | - | - | 需求端/租赁端 | C |

## 4. 头部公司四大师分析

### NVIDIA（NVDA）

一句话：NVIDIA 是 AI 数据中心的“计算平台税收者”，不只卖 GPU，还把网络、系统、CUDA 软件生态和开发者心智打包出售。FY2026 revenue 2159 亿美元，同比 +65%；Data Center revenue 同比 +68%。Macrotrends 显示 2026-07 附近 PE 约 32-37 倍，CompaniesMarketCap 显示 2026-07 市值约 5.056T 美元；截至 2026-07-31，Barron's 报道 NVDA 收于 200.75 美元、市值约 4.86T 美元。

| 护城河 | 强度 | 证据 |
|---|---|---|
| 品牌/定价权 | ★★★★★ | 客户把 NVIDIA 视为默认训练/推理平台 |
| 转换成本 | ★★★★★ | CUDA、库、集群调优和工程经验绑定 |
| 网络效应 | ★★★★☆ | 开发者、框架、系统集成商共同强化 |
| 规模效应 | ★★★★★ | HBM/CoWoS/供应链优先级 |
| 技术壁垒 | ★★★★★ | GPU、NVLink、系统、软件全栈 |

风险：客户自研 ASIC、毛利率随系统化交付下行、出口管制、供应链瓶颈、估值对增速极敏感。最坏情景不是归零，而是从“垄断成长股”重估为“高端半导体周期股”。管理层：Jensen Huang 长期主义和生态建设记录 A。推荐度：★★★★★，但只适合用回撤/分批方式建仓。

段永平追问：这是好生意吗？是，但价格决定回报。好生意如果按“永远超预期”定价，投资回报仍会变差。

### TSMC 台积电（TSM/2330.TW）

一句话：AI 算力的物理制造底座。2Q26 revenue 402 亿美元，gross margin 67.7%，operating margin 60.3%；2026 年 1-6 月营收 NT$2.404T，同比 +35.6%。台积电的优势不是某一个客户，而是先进制程、先进封装、良率、客户信任和资本纪律的复合系统。

| 护城河 | 强度 | 证据 |
|---|---|---|
| 品牌/定价权 | ★★★★☆ | 顶级客户优先选择先进节点 |
| 转换成本 | ★★★★★ | 芯片设计、工艺、封装协同周期长 |
| 网络效应 | ★★★★☆ | EDA/IP/客户生态围绕先进节点优化 |
| 规模效应 | ★★★★★ | 资本开支、良率学习曲线 |
| 技术壁垒 | ★★★★★ | 先进制程与 CoWoS 产能 |

风险：台湾地缘政治、客户集中、资本强度提高、先进封装瓶颈被竞争者追赶。管理层：C.C. Wei 延续 Morris Chang 体系，资本纪律 A。推荐度：★★★★★，是主题中风险调整后最稳的核心标的之一。

巴菲特追问：10 年后护城河还在吗？大概率仍在，但地缘政治尾部风险无法被财务模型消除。

### Broadcom（AVGO）

一句话：AI 时代的“定制 ASIC + 以太网交换芯片 + 基础设施软件”复合平台。FY2025 adjusted EBITDA 430 亿美元、FCF 269 亿美元；Q4 FY2025 AI semiconductor revenue 同比 +74%，并预计 Q1 FY2026 AI semiconductor revenue 翻倍至 82 亿美元。OpenAI 10GW 合作强化定制 ASIC 能见度。

| 护城河 | 强度 | 证据 |
|---|---|---|
| 品牌/定价权 | ★★★★☆ | hyperscaler 定制芯片/网络选择少 |
| 转换成本 | ★★★★★ | ASIC 共同设计周期长 |
| 网络效应 | ★★★☆☆ | 以太网生态有外部标准支撑 |
| 规模效应 | ★★★★★ | 高端芯片 IP 和客户规模 |
| 技术壁垒 | ★★★★☆ | SerDes、交换芯片、ASIC 能力 |

风险：定制 ASIC 项目集中、客户议价强、VMware 软件业务掩盖半导体周期性。管理层：Hock Tan 并购和资本配置能力强，但风格强硬，A-。推荐度：★★★★★。

芒格追问：聪明人为什么不买？因为它贵，且部分人担心 AI ASIC 订单把 2028-2029 的增长提前资本化。

### Micron / SK Hynix / Samsung：HBM 三强

一句话：HBM 是 AI GPU 的“内存带宽税”。Micron FQ3 2026 revenue 414.6 亿美元、GAAP net income 282.4 亿美元，Cloud Memory gross margin 83%，并称 HBM4 已量产出货给 lead customer。SK Hynix 作为 HBM 领先者，2026 年仍在扩产；Samsung 是潜在追赶者但业务更分散。

| 公司 | 生意质量 | 护城河 | 主要风险 | 推荐 |
|---|---|---|---|---|
| SK Hynix | 强周期中的最强 AI 纯度 | ★★★★☆ | HBM 份额回落、扩产后过剩 | ★★★★☆ |
| Micron | 美国 HBM/DRAM 代表，2026 盈利弹性极强 | ★★★★☆ | 存储周期反转、客户集中 | ★★★★☆ |
| Samsung | 资产和研发强，但 AI HBM 叙事纯度较低 | ★★★☆☆ | 执行落后、集团折价 | ★★★☆☆ |

段永平追问：这是好生意吗？不是传统意义上的“稳定好生意”，但在 HBM 瓶颈期是非常好的周期生意。买点必须逆周期，不能把峰值毛利当永续。

### ASML / Applied Materials / Lam / Tokyo Electron

一句话：它们卖“制造 AI 芯片的铲子”。ASML 控制 EUV，AMAT Q2 2026 revenue 79.1 亿美元、GAAP gross margin 49.9%；Lam/TEL 受先进存储、先进逻辑和封装设备拉动。

| 公司 | 护城河 | 风险 | 推荐 |
|---|---|---|---|
| ASML | EUV 近乎不可替代，★★★★★ | 中国限制、客户 capex 周期 | ★★★★☆ |
| AMAT | 工艺覆盖广，★★★★☆ | 设备周期、出口管制 | ★★★★☆ |
| Lam | 存储/刻蚀暴露度高，★★★★☆ | 存储周期 | ★★★☆☆ |
| TEL | 日本半导体设备龙头，★★★★☆ | 汇率和周期 | ★★★☆☆ |

巴菲特追问：是否有不可替代性？ASML 最强，AMAT/Lam/TEL 是组合式不可替代，单点不如 ASML。

### Arista Networks（ANET）

一句话：AI 集群从 InfiniBand 走向 Ethernet scale-out 时，Arista 是最大网络设备受益者之一。公司 2025 revenue 90 亿美元，Q2 2025 gross margin 65.2%；2026 年推出 1.6T AI fabric 产品。媒体和公司信息显示 2026 年 AI backend Ethernet 需求强劲。

| 护城河 | 强度 | 证据 |
|---|---|---|
| 品牌/定价权 | ★★★★☆ | 云大客户标准化 |
| 转换成本 | ★★★★☆ | EOS 软件、自动化、运维体系 |
| 网络效应 | ★★★☆☆ | 以太网生态开放但强化采用 |
| 规模效应 | ★★★★☆ | 云客户采购规模 |
| 技术壁垒 | ★★★★☆ | 高速交换、低延迟、网络 OS |

风险：客户集中（Microsoft/Meta 重要）、white box 和 Broadcom 生态压价、估值高。管理层：Jayshree Ullal 执行记录 A。推荐度：★★★★☆。

### Dell / SMCI / Quanta / Hon Hai / Celestica

一句话：它们把芯片、板卡、电源、机柜和散热变成可交付系统。Dell FY2026 ISG revenue 608 亿美元，同比 +40%；Q4 AI-optimized servers revenue 90 亿美元，同比 +342%，FY27 AI-optimized servers revenue 指引约 500 亿美元。Celestica Q2 2026 revenue 47 亿美元，同比 +62%，CCS segment revenue +84%。

| 公司 | 生意质量 | 风险 | 推荐 |
|---|---|---|---|
| Dell | 客户与渠道强，利润率中等 | PC/传统业务拖累、硬件低毛利 | ★★★★☆ |
| SMCI | AI 服务器纯度高 | 治理、竞争、毛利波动 | ★★☆☆☆ |
| Quanta/Wiwynn | ODM 规模强 | 低毛利、客户压价 | ★★★☆☆ |
| Hon Hai | 制造规模最大 | 纯度较低 | ★★★☆☆ |
| Celestica | 网络/硬件平台高增长 | 大客户和周期 | ★★★☆☆ |

芒格追问：最可能怎么失败？不是订单消失，而是收入爆发但毛利被客户和上游吃掉，资本市场先给高估值、后按制造业利润率重估。

### Vertiv / Eaton / Schneider

一句话：AI 数据中心从“IT 项目”变成“电力和热管理项目”后，关键电源、配电、液冷和工程能力变成瓶颈。Vertiv Q2 2026 sales 32.74 亿美元，同比 +24%，adjusted operating margin 22.6%，全年有机增长指引 30-32%。Eaton Q1 2026 Electrical Americas rolling orders +42%，Electrical backlog +44%；Schneider 是全球能源管理和数据中心电气化核心供应商。

| 公司 | 护城河 | 风险 | 推荐 |
|---|---|---|---|
| Vertiv | 数据中心纯度高，客户认知强，★★★★☆ | 估值、供应链、项目延迟 | ★★★★☆ |
| Eaton | 配电资产和渠道强，★★★★☆ | 多元化降低弹性 | ★★★★☆ |
| Schneider | 全球能源管理平台，★★★★☆ | 欧洲估值和执行风险 | ★★★★☆ |

段永平追问：这是好生意吗？比服务器 ODM 更好，因为可靠性、认证和工程经验带来较高切换成本；但仍不是软件型生意。

### Digital Realty / Equinix / Oracle / CoreWeave

一句话：下游是最接近客户需求的环节，也是最接近融资和折旧风险的环节。Digital Realty Q2 2026 revenue 19 亿美元，同比 +29%，backlog 19 亿美元 annualized GAAP base rent；Oracle FY2026 OCI revenue +77%、RPO 6380 亿美元，但 FCF -237 亿美元；CoreWeave Q1 2026 revenue 20.78 亿美元、backlog 近 1000 亿美元，但净亏损 7.4 亿美元、利息费用 5.36 亿美元。

| 公司 | 生意质量 | 风险 | 推荐 |
|---|---|---|---|
| Digital Realty | 电力、土地、互联资产稀缺 | 利率、开发周期 | ★★★★☆ |
| Equinix | 互联生态最强 | AI hyperscale 纯度较低 | ★★★★☆ |
| Oracle | OCI AI 合同爆发 | 债务、capex、客户集中 | ★★★☆☆ |
| CoreWeave | 纯 AI 云，高增长 | 融资、折旧、客户集中，可能高波动 | ★★☆☆☆ |

芒格追问：最坏情景值多少钱？重资产 GPU 云在最坏情景中可能按“折旧资产 + 合同折价”定价，而不是按软件公司收入倍数定价。

## 5. 行业风险评估

| 风险 | 概率 | 影响 | 应对 |
|---|---|---|---|
| AI 应用收入低于 capex | 中 | 极高 | 控制主题上限，偏上游宽护城河 |
| GPU/ASIC 性能提升导致旧集群折旧加速 | 高 | 高 | 少配重资产 GPU 云，关注软件生态和代工 |
| HBM/CoWoS 过剩 | 中 | 高 | 存储股用周期仓位，不按峰值盈利估值 |
| 出口管制/地缘政治 | 中 | 极高 | TSMC/NVDA/ASML 需折价考虑尾部风险 |
| 电力并网和社区阻力 | 高 | 中高 | 关注已获电力容量和租约的运营商 |
| 利率上行 | 中 | 高 | 降低 REIT/GPU 云权重 |
| 客户集中 | 高 | 中高 | 避免单一客户驱动的小票过度集中 |
| 估值泡沫破裂 | 中高 | 高 | 分批买入，使用估值纪律 |

历史类比：

| 类比 | 赢家 | 输家 | 启示 |
|---|---|---|---|
| 19 世纪铁路 | 路权/枢纽/标准化设备 | 过度杠杆铁路公司 | 需求真实也会破产 |
| 1990s-2000s 光纤建设 | 设备和幸存网络运营商 | 过度建设运营商 | 容量周期会伤害高杠杆下游 |
| 智能手机供应链 | 平台、先进代工、关键零部件 | 同质组装商 | 龙头和瓶颈环节吃大头 |
| 云计算 2010s | AWS/Azure、服务器芯片、数据中心 REIT | 二线托管/硬件低毛利商 | 规模和资本效率胜过“讲故事” |

偏误自查：

| 偏误 | 当前表现 | 修正 |
|---|---|---|
| 叙事偏差 | “AI 必然改变世界”容易推出“所有 AI 基建股都值得买” | 只买利润池和护城河 |
| 锚定近期涨幅 | NVDA、VRT、ANET 等已被高预期定价 | 用估值区间和回撤买入 |
| 从众效应 | 市场把“AI data center”标签泛化 | 检查 AI 收入占比和现金流 |
| 上市公司偏差 | OpenAI、Anthropic、xAI 等未上市需求端影响巨大 | 标注未上市客户风险 |

芒格检查清单追问：这个行业会怎样让聪明人亏钱？答案是：拿真实趋势买错环节、买错价格、买入高杠杆资产。

## 6. 文明趋势判断（李录框架）

AI 基础设施背后的趋势是文明级范式转移，但 2025-2026 年资本开支节奏可能包含阶段性过热。类似电气化、互联网骨干网和云计算早期：长期需求真实，短期资本周期会反复。

10-20 年终局：

| 环节 | 终局判断 |
|---|---|
| 加速器 | GPU 与定制 ASIC 共存；NVIDIA 仍强，但 hyperscaler ASIC 占比上升 |
| 代工 | 先进制程和封装持续稀缺，TSMC 仍最核心 |
| 内存 | HBM 继续升级，但周期性不会消失 |
| 网络 | Ethernet scale-out 份额上升，Arista/Broadcom 受益 |
| 电力/液冷 | 单机柜功率上升，液冷从可选变标配 |
| 数据中心 | 电力容量、土地、并网速度决定资产价值 |
| GPU 云 | 可能出现少数赢家，更多玩家被融资成本和折旧淘汰 |

最可能赢家通吃：GPU 平台生态、先进代工、部分 ASIC IP。  
最可能被颠覆：低毛利服务器组装、二线 GPU 云、同质化光模块。  
李录追问：它提高了文明效率吗？是。关键在于投资者能否避开资本开支周期中的“伪护城河”。

## 7. 组合配置与价格纪律

### 7.1 主题内组合

| 层级 | 占主题仓位 | 标的 | 说明 |
|---|---:|---|---|
| 核心 | 20% | NVDA | 回撤或估值低于 30x forward EPS 更有吸引力；高于 40x 需降低收益率假设 |
| 核心 | 15% | TSM | 地缘折价下的长期核心，适合长期持有 |
| 核心 | 15% | AVGO | 定制 ASIC + 以太网，适合与 NVDA 对冲技术路径 |
| 卫星 | 8% | MU/SK Hynix | HBM 周期仓位，需看库存和价格 |
| 卫星 | 7% | ANET | AI Ethernet，估值纪律重要 |
| 卫星 | 8% | VRT | 液冷/关键电源纯度高，项目执行是关键 |
| 卫星 | 7% | ETN/SU.PA | 配电和能源管理，防守性强于 VRT |
| 期权 | 4% | DELL/CLS | AI server/ODM，收入弹性但毛利有限 |
| 期权 | 3% | COHR/CIEN/中际旭创/新易盛 | 光互连，高周期高弹性 |
| 期权 | 3% | DLR/EQIX | 电力和互联资产，受利率约束 |
| 期权 | 2% | CRWV/ORCL | 只适合高风险账户观察仓 |
| 现金/ETF | 10% | SMH/SOXX 或现金 | 用于回撤加仓或替代选股 |

### 7.2 买入、减仓、清仓信号

| 信号类型 | 条件 |
|---|---|
| 加仓 | hyperscaler capex 指引上修且云 AI 收入同步增长；NVDA/AVGO/TSM 订单未见取消；HBM 价格和出货继续改善；电力/液冷 backlog 转收入 |
| 加仓 | 核心标的因大盘回撤下跌 20-30%，但财报订单和毛利未恶化 |
| 减仓 | 客户 capex 上修但云收入/AI 收入不增长；FCF 快速恶化；管理层开始用非经常性指标解释增长 |
| 减仓 | HBM 现货/合约价格转弱，存储厂仍大幅扩产 |
| 清仓 | 核心技术路径被证伪；重大会计/治理问题；大客户订单取消；重资产云无法再融资 |

### 7.3 价格区间纪律

由于完整 2026-07-31 实时估值数据库在隔离环境中不可用，以下是基于商业质量的“估值带”而非精确目标价：

| 类型 | 合理买入估值 | 谨慎区 | 危险区 |
|---|---|---|---|
| NVDA/AVGO 类平台 | forward PE 25-35x | 35-45x | >45x 且增速下修 |
| TSMC/ASML 类制造瓶颈 | forward PE 18-28x | 28-35x | >35x 且 capex 周期见顶 |
| HBM 存储 | mid-cycle PE 10-15x | 峰值 PE 6-10x | 用峰值 EPS 看似低 PE 时追涨 |
| 电力/液冷 | forward PE 20-30x | 30-40x | >40x 且 backlog 放缓 |
| ODM/服务器 | forward PE 10-18x | 18-25x | >25x 且毛利下行 |
| GPU 云/REIT | EV/EBITDA 和 FCF 优先 | 看租约质量 | 负 FCF + 高杠杆 + 短客户合约 |

## 8. 综合决策备忘录

| 维度 | 结论 | 信心度 |
|---|---|---|
| 投资逻辑链 | 已被订单、capex、收入增长验证，但周期可能过热 | 高 |
| 最佳环节 | GPU 平台、先进代工、HBM、以太网、供配电/液冷 | 高 |
| 最宽护城河 | NVIDIA、TSMC、ASML、Broadcom | 高 |
| 最大风险 | AI 收入无法覆盖资本开支；融资和折旧压垮下游 | 高 |
| 文明趋势定位 | 长期范式转移 + 短期资本开支周期 | 中高 |
| 整体估值 | 核心龙头不便宜，二线弹性股分化大 | 中 |

四位大师模拟点评：

> 段永平：先看是不是好生意。GPU 平台、台积电、供配电龙头是好生意；服务器组装和高杠杆租 GPU，不一定是。

> 巴菲特：我更愿意拥有收费桥，而不是每隔三年必须重建桥的公司。护城河在生态、制程、客户信任和关键电力资产里。

> 芒格：AI 当然重要，但这不意味着任何价格都合理。避免复杂杠杆、客户集中和折旧速度被低估的公司。

> 李录：这是提高文明生产率的基础设施，但产业链利润不会平均分配。长期赢家往往是稀缺能力的拥有者。

最终建议：把 AI 数据中心基础设施作为长期主题配置，而不是短期全仓押注。核心仓位优先 NVDA、TSM、AVGO；卫星关注 HBM、电力/液冷和 AI Ethernet；期权仓位才考虑 GPU 云、光模块和 ODM。估值已经反映大量乐观预期，纪律比想象力更重要。

## 9. 关键来源

1. NVIDIA FY2026 Form 10-K, SEC: https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm
2. Microsoft FY2026 Q3 earnings call: https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q3
3. Amazon Q2 2026 results: https://www.aboutamazon.com/news/company-news/amazon-earnings-q2-2026-report
4. Meta Q2 2026 results: https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Second-Quarter-2026-Results/default.aspx
5. Alphabet Q2 2026 CEO remarks: https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/
6. Broadcom FY2025 results: https://www.broadcom.com/company/news/financial-releases/63716
7. OpenAI and Broadcom 10GW collaboration: https://www.broadcom.com/company/news/product-releases/63631
8. TSMC 2Q26 quarterly results: https://investor.tsmc.com/english/quarterly-results/2026/q2
9. TSMC June 2026 revenue 6-K: https://www.sec.gov/Archives/edgar/data/1046179/000104617926000447/tsm-revenue20260713.htm
10. Micron FQ3 2026 results: https://micron.gcs-web.com/news-releases/news-release-details/micron-technology-inc-reports-record-results-third-quarter
11. Applied Materials Q2 2026 results: https://ir.appliedmaterials.com/news-releases/news-release-details/applied-materials-announces-second-quarter-2026-results
12. Dell FY2026 results: https://www.dell.com/en-us/dt/corporate/newsroom/announcements/detailpage.press-releases~usa~2026~2~dell-technologies-delivers-fourth-quarter-and-full-year-fiscal-2026-results.htm
13. Arista FY2025 results and 2026 AI fabric release: https://www.arista.com/en/company/news/press-release/23416-pr-20260212 and https://www.arista.com/zh/company/news/press-release
14. Vertiv Q2 2026 results: https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Second-Quarter-2026-with-Diluted-EPS-Growth-of-53-Adjusted-Diluted-EPS-Growth-of-60-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/default.aspx
15. Eaton Q1 2026 results: https://www.eaton.com/us/en-us/company/news-insights/news-releases/2026/eaton-reports-record-first-quarter-2026-results.html
16. Coherent FQ3 2026 results: https://www.coherent.com/news/press-releases/third-quarter-fiscal-year-2026-results
17. Ciena Q2 2026 results: https://investor.ciena.com/financials/quarterly-results/default.aspx
18. Celestica Q2 2026 results: https://celestica.gcs-web.com/news-releases/news-release-details/celestica-announces-second-quarter-2026-financial-results
19. Oracle FY2026 results: https://investor.oracle.com/investor-news/news-details/2026/Oracle-Announces-Record-Q4-and-FY-2026-Results-Driven-by-Cloud-Infrastructure--Cloud-Applications/
20. CoreWeave Q1 2026 results: https://investors.coreweave.com/news/news-details/2026/CoreWeave-Reports-Strong-First-Quarter-2026-Results/
21. Digital Realty Q2 2026 results: https://investor.digitalrealty.com/news-releases/news-release-details/digital-realty-reports-second-quarter-2026-results
22. CompaniesMarketCap NVIDIA market cap, July 2026: https://companiesmarketcap.com/nvidia/marketcap/
23. Macrotrends NVIDIA PE ratio, July 2026: https://www.macrotrends.net/stocks/charts/NVDA/nvidia/pe-ratio
24. AP market close 2026-07-31: https://apnews.com/article/37d8d182f02f0fcdcf9f7db67e6dfadd

## 10. 数据抽检与 blocker

技能要求使用 `python3 tools/report_audit.py` 执行抽检，但当前隔离工作区不存在 `tools/` 目录，命令 `rg --files tools .` 返回 `rg: tools: No such file or directory`。因此自动准出流程无法执行。

人工抽检结果：

| 抽检项 | 报告数值 | 来源 | 状态 |
|---|---:|---|---|
| NVIDIA FY2026 revenue | 2159 亿美元 | SEC 10-K | 通过 |
| Microsoft calendar 2026 capex | 约 1900 亿美元 | Microsoft FY2026 Q3 call | 通过 |
| Meta Q2 2026 capex | 310.8 亿美元 | Meta IR | 通过 |
| TSMC 2Q26 gross margin | 67.7% | TSMC IR | 通过 |
| Micron FQ3 2026 revenue | 414.6 亿美元 | Micron IR / SEC exhibit | 通过 |
| Vertiv Q2 2026 sales | 32.74 亿美元 | Vertiv IR | 通过 |
| Oracle FY2026 RPO | 6380 亿美元 | Oracle IR | 通过 |
| CoreWeave Q1 2026 backlog | 近 1000 亿美元 | CoreWeave IR | 通过 |

未完成项：未能在隔离环境中批量精确锁定所有全球公司的 2026-07-31 收盘市值和估值倍数；报告中的“近似市值”用于分层，不用于精确交易。
