# AI 数据中心基础设施供应链物理瓶颈扫描

研究截止日：2026-07-31  
执行日期：2026-08-07，本机 `date` 确认：Fri Aug 7 23:26:15 CST 2026  
范围：公开来源；未登录、未发布、未交易、未读取 secrets、未修改持仓。  
重要限制：逐日历史市值/PE 在公开网页中并非每家公司都能精确还原到 2026-07-31。本报告优先采用 2026-07-24 至 2026-07-29 可公开抓取的市场数据快照，低流动性/非美股用接近日期快照，并在表内标注。

## 0. 结论先行

AI 数据中心基础设施的硬瓶颈排序：

1. S 级：电力接入、变压器/开关柜、现场配电工程。没有电，GPU、光模块、液冷都只是库存。
2. S 级：高速光互联里的 InP/EML/CW 激光器和光模块高精度封装测试。需求从 800G 向 1.6T 迁移，单位系统光通道数量和功耗压力同步上升。
3. A 级：CoWoS/2.5D 封装、ABF/高阶载板、T-glass/NER-glass/高端玻纤布。2027 年略缓和，但 2026 年仍约束 AI 芯片出货节奏。
4. A 级：液冷 CDU、冷板、机房水侧/热侧改造。瓶颈不是“能不能做”，而是高密度部署经验、交付速度、现场集成。
5. B 级：高速连接器、母线槽、铜缆、HVLP 铜箔、AI PMIC。紧，但可由多供应商和架构切换缓冲。

投资结论：最值得继续研究的是 Fabrinet（FN）和 Hammond Power Solutions（HPS.A）。FN 的估值和收入验证最干净；HPS.A 位于电力瓶颈，但财务弹性小、利润率低。Lumentum、Coherent、Vertiv、Powell、nVent 都处在真瓶颈上，但按 2026 年 7 月底附近价格，多数缺乏 10 年 25x PE 退出的安全边际。

## 1. 超级趋势确认

趋势名称：AI 数据中心基础设施建设

核心驱动力：大模型训练/推理把数据中心从 IT 采购变成电力、热、光、封装、工程交付的物理军备竞赛。

已发生验证事件：

1. 2026-05-06，TrendForce 将全球前九大 CSP 2026 年 CapEx 预测上调至约 8,300 亿美元，年增 79%；微软 2026 年 CapEx 约 1,900 亿美元，Google 约 1,800-1,900 亿美元。来源：https://www.prnewswire.com/news-releases/north-american-ai-data-center-expansion-drives-2026-capex-of-top-nine-csps-to-us830-billion-says-trendforce-302764269.html
2. 2026-07-30，Amazon Q2 2026 AWS 净销售额 422 亿美元，同比增 37%，TTM 自由现金流转为流出 76 亿美元，主要因 AI 相关 PPE 采购增加。来源：https://www.aboutamazon.com/news/company-news/amazon-earnings-q2-2026-report
3. 2026-07-22，Alphabet Q2 2026 Google Cloud 收入 248 亿美元，同比增 82%，Cloud backlog 达 5,140 亿美元。来源：https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/
4. 2026-04，IEA 指出 2024 年全球数据中心用电约 415 TWh，到 2030 年约 945 TWh；美国 2030 年前数据中心将贡献近一半电力需求增量，并提示约 20% 规划项目有延迟风险。来源：https://www.iea.org/reports/energy-and-ai/executive-summary

资本开支规模：公开可见口径已超过 5,000 亿美元/年，TrendForce 对 2026 年前九大 CSP 的估计为约 8,300 亿美元。

供需缺口判断：是。微软在 2026 财年 Q3 电话会称 Azure 容量至少到 2026 年仍受限，且 Q4 CapEx 超 400 亿美元，2026 日历年约 1,900 亿美元。来源：https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q3

趋势确认：可追踪。

## 2. 供应链物理拆解

Layer 0：训练/推理服务、AI 云、企业 AI 平台。

Layer 1：GPU/ASIC、HBM、AI 服务器、交换机、数据中心。

Layer 2 重点扫描：

| 环节 | 物理实体 | 当前判断 |
|---|---|---|
| 光互联 | 800G/1.6T 光模块、EML/CW 激光器、光探测器、硅光外部光源、光纤 | S 级 |
| 电力接入 | 大型变压器、配电变压器、开关柜、母线槽、断路器、电缆 | S 级 |
| 封装/载板 | CoWoS、硅中介层、ABF 基板、T-glass/NER-glass、PCB | A 级 |
| 液冷 | CDU、冷板、泵、换热器、管路、冷却液、现场调试 | A 级 |
| 高速互连 | 高速连接器、铜缆、背板/中板、电源连接 | B 级 |
| 测试 | 光模块测试、CPO/硅光测试、探针卡、ATE、老化测试 | B 级 |

Layer 3：

| 环节 | 物理实体 | 当前判断 |
|---|---|---|
| InP 上游 | InP 晶圆、外延、MOCVD/MBE、铟/磷原料 | S 级 |
| 电网设备上游 | GOES 电工钢、铜、绕线、油浸/干式制造产线、重件运输 | S 级 |
| 高端板材上游 | T-glass、NER-glass、HVLP 铜箔、低 Dk 树脂 | A 级 |
| 先进封装设备 | 混合键合、临时键合、检测、封装基板产线 | A 级 |

Layer 4：

电力、土地、并网排队、天然气轮机、核电/SMR、冷却水、许可、熟练工程团队。

## 3. 瓶颈地图

### S 级瓶颈

| 环节 | 为什么卡 | 供应商/受益方 | 反证 |
|---|---|---|---|
| 电力接入与变压器 | IEA 指出变压器和电缆等待时间三年内翻倍；DOE/NREL 口径显示大型电力变压器典型采购 2.5-3 年，超高压可到 5 年；WoodMac 指 2025 年美国 power transformer 缺口约 30%。 | Hitachi Energy、Siemens Energy、GE Vernova、Eaton、Schneider、HPS、Powell | 许多受益方太大或业务分散；政策、并网改革、项目取消会释放排队需求。 |
| InP/EML/CW 激光器 | TrendForce 称 AI 光模块 2026 市场 260 亿美元，同比 57%，关键光电芯片如 EML/CW 激光供应紧；NVIDIA 在 2026-03-02 同时给 Lumentum/Coherent 多年采购承诺和各 20 亿美元投资。 | Lumentum、Coherent、Broadcom、Sumitomo、Mitsubishi、Fabrinet、少数台日供应链 | 1.6T 路线仍可能在硅光、LPO/CPO 架构中重新分配价值；中国光模块供应链如果未被限制，价格压力会快于美国供应链扩产。 |

### A 级瓶颈

| 环节 | 为什么卡 | 供应商/受益方 | 反证 |
|---|---|---|---|
| CoWoS/2.5D 封装 | TrendForce 2026-04-30 称 CoWoS 短缺延伸到设备、载板、封装材料；预计 2027 年 TSMC CoWoS 产能增 60% 后略缓和。 | TSMC、ASE/SPIL、Amkor、Ibiden、Shinko、Unimicron、Kinsus | 2027 供给开始缓和；OSAT 和 Intel EMIB/FOEB 替代会削弱单一瓶颈溢价。 |
| 高端玻纤布/T-glass | TrendForce Insights 2026-04-30 称 Nittobo 在 T-glass 约 90% 份额、NER-glass 60-70%，新增产能至少到 2027 年中才上线。 | Nittobo、Grace Fabric Technology、台日 CCL/PCB 链 | 下游可能通过设计改版、材料混用降低单耗；Nittobo 非纯 AI 标的。 |
| 液冷 CDU/冷板/现场集成 | Vertiv、CoolIT、Schneider/Motivair 2026 年均扩产或推出 MW 级 CDU；高密度机柜从 30-60 kW 走向 100 kW+，现场改造变复杂。 | Vertiv、nVent、Schneider、Ecolab/CoolIT、Carrier、Modine | 供应商多，空冷+后门换热+液冷混合路线可缓冲；液冷硬件毛利不一定长期维持。 |

### B 级瓶颈

| 环节 | 为什么卡 | 供应商/受益方 | 反证 |
|---|---|---|---|
| 高速连接器/背板/铜缆 | GB200/Rubin 级 rack scale 设计提升连接器、busbar、背板价值量。 | Amphenol、TE、Molex、Luxshare、Credo | 大供应商多，客户议价强；铜缆与光互联路线会动态替代。 |
| AI PMIC/8 寸 BCD | TrendForce 2026-04-15 称 AI server 电源密度需求排挤通用服务器 PMIC，交期拉长。 | Monolithic Power、Onsemi、Infineon、TI | PMIC 厂商业务分散，AI 占比未必足够纯。 |

## 4. 机会看板

估值数据口径：美股主要取 StockAnalysis/Yahoo 2026-07-24 至 2026-07-29 快照；HPS.A 取 GoMarketCap/FT 2026-07-24 至 2026-07-27 近似快照。PS=市值/TTM 收入。安全边际用“10 年后 25x PE 退出”，并给出乐观收入 CAGR 和净利率假设。若乐观情景年化回报低于 10%，标注无安全边际。

| 排名 | 公司 | 代码 | 市值 | 年收入 | PS | PE | 瓶颈环节 | 评级 | 市场份额/位置 | 收入增速 | 信号强度 | 估值判断 |
|---:|---|---|---:|---:|---:|---:|---|---|---|---:|---:|---|
| 1 | Fabrinet | FN | 161.1 亿美元 | 42.35 亿美元 | 3.8x | 40.4x | 光模块封装/精密制造 | A | 多家光通信 OEM 代工，非单一激光芯片 | TTM +29.8% | ★★★★ | PS 绿灯、PE 偏高但可解释 |
| 2 | Hammond Power Solutions | HPS.A | 23.2 亿美元 | 6.82 亿美元 | 3.4x | 49.8x | 干式变压器/配电 | S | 北美中小型变压器纯度高 | TTM 约高双位数，公开口径不完整 | ★★★ | PS 绿灯、PE 黄灯、利润率低 |
| 3 | nVent Electric | NVT | 241.4 亿美元 | 43.3 亿美元 | 5.6x | 50.7x | 液冷+电气连接保护 | A | 与 Siemens/NVIDIA 100MW AI 数据中心蓝图合作 | TTM +40.3% | ★★★ | 估值偏高，需验证液冷占比 |
| 4 | Coherent | COHR | 504.1 亿美元 | 66.0 亿美元 | 7.6x | 约 126x | InP/激光/光网络 | S | NVIDIA 多年采购承诺，Datacenter & Communications 占比高 | Q3 FY26 +21%，D&C pro forma +41% | ★★ | PE 红灯，无安全边际 |
| 5 | Vertiv | VRT | 1,035.4 亿美元 | 108.4 亿美元 | 9.6x | 67.7x | 电源+液冷+数据中心基础设施 | A | 端到端 critical digital infrastructure | TTM +强，FY26 指引有机 +30-32% | ★★ | 市值过大，10 年回报压力重 |
| 6 | Powell Industries | POWL | 84.6 亿美元 | 11.3 亿美元 | 7.5x | 46.7x | 开关柜/配电工程 | S | 2026 Q2 后获超 4 亿美元数据中心订单 | TTM +4.5%，订单 +97% | ★★ | 收入未完全体现，估值提前 |
| 7 | Lumentum | LITE | 507.2 亿美元 | 24.9 亿美元 | 20.4x | 123.9x | EML/CW 激光器 | S | NVIDIA 20 亿美元投资+采购承诺 | Q3 FY26 +90% | ★★ | 高估值需高增速，PE 红灯 |
| 8 | Amphenol | APH | 1,769.7 亿美元 | 259.0 亿美元 | 6.8x | 41.3x | 高速连接器/电源连接 | B | 龙头但太大，业务分散 | TTM +54.4% | ★★ | 好公司，非瓶颈纯标的 |

## 5. 一页纸摘要

### Fabrinet（FN）- 光模块精密封装与制造的“产能铲子”

为什么是瓶颈：800G/1.6T 光模块不是简单装配，光耦合、封装、测试良率和交付节奏本身构成瓶颈。TrendForce 明确指出 2026 年 AI 光模块市场预计 260 亿美元，同比 57%，且关键光电芯片和高精度制造流程限制扩产。

为什么是这家公司：Fabrinet 是光通信 OEM 的精密制造平台，Q3 FY2026 收入 12.14 亿美元，同比从 8.72 亿美元提升 39%，并指引 Q4 12.5-12.9 亿美元。它不是押单一技术路线，而是吃整个光模块放量的制造环节。

催化剂时间线：近期看 FY2026 Q4 业绩；中期看 1.6T 模块 ramp、客户新项目导入、CapEx 转化为收入。

主要风险：客户集中和代工毛利天花板；若光模块价格下行或中国供应链未受限制，制造利润可能先被压。

关键数据：市值 161.1 亿美元 / TTM 收入 42.35 亿美元 / PS 3.8x / PE 40.4x / TTM 收入增速 29.8% / 瓶颈业务占比估计 >60%。

估值安全边际检验：乐观假设 10 年收入 CAGR 18%、净利率 12%，10 年后 25x PE 退出，年化回报约 15.2%。要达到 10% 年化，10 年后需净利润 16.7 亿美元、收入 139.3 亿美元，是当前收入 3.3 倍。结论：有安全边际，但不是深度便宜。

交叉验证：客户/收入验证通过；估值绿灯；价格验证不足。

结论：值得深入研究。

### Hammond Power Solutions（HPS.A）- 北美电力瓶颈里的纯度型变压器标的

为什么是瓶颈：DOE/NREL 2026 年公开信息显示，典型大型电力变压器采购约 2.5-3 年，超高压可到 5 年；IEA 指出电网关键部件等待时间三年内翻倍。数据中心项目最怕的不是 GPU 到不了，而是并不上电。

为什么是这家公司：HPS 做干式变压器和电力质量产品，制造分布在加拿大、美国、墨西哥、印度，业务纯度高于综合电气巨头。2026-06-29 完成 AEG Power Solutions 收购，扩大电力电子/供电能力。

催化剂时间线：近期看 Q2 2026 披露和 AEG 整合；中期看数据中心、电网、工业电气化订单是否持续转化。

主要风险：规模小、利润率低、原材料和劳动成本敏感；大型电力变压器最紧的环节未必完全落在 HPS 的产品范围内。

关键数据：市值约 23.2 亿美元 / TTM 收入约 6.82 亿美元 / PS 3.4x / PE 49.8x / 净利率约 6.8% / 瓶颈业务占比估计 >70%。

估值安全边际检验：乐观假设 10 年收入 CAGR 10%、净利率 10%，10 年后 25x PE 退出，年化回报约 6.7%。要达到 10% 年化，10 年后需净利润 2.4 亿美元、收入 24.1 亿美元，是当前收入 3.5 倍。结论：当前价格安全边际不足。

交叉验证：瓶颈验证强；收入和订单验证需要最新季度细节；估值黄灯。

结论：加入观察名单，等待价格或利润率改善。

### nVent Electric（NVT）- 液冷与电气保护的工程化节点

为什么是瓶颈：AI rack 从 30-60 kW 到 100 kW+ 后，CDU、冷板、机房水侧改造和电气保护需要一起设计。nVent 与 Siemens/NVIDIA 的 100MW AI 数据中心参考架构把液冷和电气系统合在同一部署方案里。

为什么是这家公司：nVent 同时覆盖电气连接/保护和液冷，2026 年与 Siemens/NVIDIA 绑定 reference architecture，符合“从硬件到现场交付”的瓶颈逻辑。

催化剂时间线：近期看 2026-07-31 Q2 结果；中期看液冷订单占比、Motivair/CoolIT/Vertiv 等竞争压力。

主要风险：AI 液冷占收入比例不透明；估值已经反映大量增长。

关键数据：市值 241.4 亿美元 / TTM 收入 43.3 亿美元 / PS 5.6x / PE 50.7x / TTM 收入增速 40.3%。

估值安全边际检验：乐观假设 10 年收入 CAGR 14%、净利率 14%，10 年后 25x PE 退出，年化回报约 8.8%。要达到 10% 年化，10 年后需净利润 25.0 亿美元、收入 178.9 亿美元，是当前收入 4.1 倍。结论：接近但不足。

结论：加入观察名单，必须等液冷收入拆分和订单验证。

### Coherent（COHR）- InP/激光器瓶颈的核心玩家，但价格已经很满

为什么是瓶颈：光互联从 800G 走向 1.6T，InP 激光、CW laser、硅光外部光源成为关键光源；TrendForce 和 NVIDIA 供应协议都指向激光器产能是关键约束。

为什么是这家公司：NVIDIA 2026-03-02 宣布对 Coherent 投资 20 亿美元，并给出多年采购承诺和未来产能访问权。Coherent Q3 FY2026 收入 18.1 亿美元，Datacenter & Communications 13.62 亿美元。

主要风险：估值和增发/稀释；硅光/CPO 可能改变价值分配；激光器扩产后供需反转。

关键数据：市值约 504.1 亿美元 / TTM 收入约 66.0 亿美元 / PS 7.6x / PE 约 126x / Q3 FY26 收入 +21%。

估值安全边际检验：乐观假设 10 年收入 CAGR 16%、净利率 15%，10 年后 25x PE 退出，年化回报约 8.0%。要达到 10% 年化，10 年后需净利润 52.3 亿美元、收入 348.7 亿美元，是当前收入 5.3 倍。结论：无安全边际。

结论：瓶颈真，价格不友好；暂不追踪为买点，只追踪订单/产能。

### Vertiv（VRT）- AI 数据中心电力与液冷的一站式平台，胜率高但赔率低

为什么是瓶颈：AI 数据中心部署涉及 UPS、配电、热管理、液冷、服务；Vertiv Q2 2026 净销售 32.74 亿美元，同比 +24%，FY2026 指引收入 138-142 亿美元，有机增长 30-32%。

为什么是这家公司：Vertiv 明确扩建 Ohio 热管理产能，Ironton 项目预计 2027 Q2 运行，液冷和 chilled water 系统产能提升约 45%。

主要风险：市值已超过 1,000 亿美元，供应链拥堵和大型项目节奏会造成季度波动；平台型公司不是“小瓶颈套利”。

关键数据：市值 1,035.4 亿美元 / TTM 收入 108.4 亿美元 / PS 9.6x / PE 67.7x / FY26 有机收入指引 +30-32%。

估值安全边际检验：乐观假设 10 年收入 CAGR 16%、净利率 16%，10 年后 25x PE 退出，年化回报约 6.3%。要达到 10% 年化，10 年后需净利润 107.4 亿美元、收入 671.4 亿美元，是当前收入 6.2 倍。结论：无安全边际。

结论：作为行业温度计跟踪，不作为优先买入标的。

### Powell Industries（POWL）- 配电工程订单爆发，但收入还没跟上估值

为什么是瓶颈：数据中心必须把电送进机房，开关柜和配电系统是项目关键路径。Powell FY2026 Q2 新订单 4.90 亿美元，同比 +97%，backlog 18 亿美元；季后又获得超 4 亿美元数据中心订单，是公司史上最大订单。

为什么是这家公司：它做 custom-engineered electrical energy management/control/distribution，正好卡在数据中心和 behind-the-meter generation 的交付口。

主要风险：项目型公司收入确认滞后且波动；Q3 结果在 2026-08-03 发布，超过本报告截止日，未纳入。

关键数据：市值 84.6 亿美元 / TTM 收入 11.3 亿美元 / PS 7.5x / PE 46.7x / TTM 收入 +4.5%。

估值安全边际检验：乐观假设 10 年收入 CAGR 12%、净利率 16%，10 年后 25x PE 退出，年化回报约 5.2%。要达到 10% 年化，10 年后需净利润 8.8 亿美元、收入 54.9 亿美元，是当前收入 4.9 倍。结论：无安全边际。

结论：观察订单转收入，不在当前价格追。

### Lumentum（LITE）- 激光器最纯，但估值红灯

为什么是瓶颈：Lumentum Q3 FY2026 收入 8.084 亿美元，同比 +90%，公司称利润率提升受 laser chips 和 scale-across components 支撑。NVIDIA 2026-03-02 对 Lumentum 投资 20 亿美元并给采购承诺。

主要风险：PS 20x、PE 120x+；当前价格隐含未来多年高增长和高利润率，任何供给缓和或订单放缓都会放大回撤。

关键数据：市值 507.2 亿美元 / TTM 收入 24.9 亿美元 / PS 20.4x / PE 123.9x / Q3 FY26 收入 +90%。

估值安全边际检验：乐观假设 10 年收入 CAGR 22%、净利率 25%，10 年后 25x PE 退出，年化回报约 8.4%。要达到 10% 年化，10 年后需净利润 52.6 亿美元、收入 210.5 亿美元，是当前收入 8.5 倍。结论：无安全边际。

结论：强瓶颈、弱价格；暂不追踪为机会，只作产业信号。

## 6. 反证清单

1. 终端需求反证：AI CapEx 规模过大，若推理收入/ROI 不足，CSP 会延后项目。Amazon Q2 2026 自由现金流已经转负，说明资金约束开始变硬。
2. 电力反证：IEA 指出更高效率情景下 2035 数据中心用电可比基准低 20%；若模型效率和芯片效率提升快，电力瓶颈缓和。
3. 光互联反证：LPO、硅光、CPO、OCS 会改变离散 EML/传统可插拔光模块价值分配。瓶颈可能从模块转移到外部光源、测试或封装。
4. CoWoS 反证：TrendForce 已预计 2027 年 TSMC CoWoS 新增超过 60% 产能，ASE/SPIL/Amkor 和 Intel EMIB/FOEB 分流会降低稀缺性。
5. 液冷反证：Vertiv、CoolIT、Schneider/Motivair 都在扩产，且供应商数量多；硬件可能比工程交付更快商品化。
6. 估值反证：多数标的已涨成“大票成长股”，不是被忽视的小瓶颈。瓶颈再真，也不自动等于股价有安全边际。
7. 地缘反证：若美国限制中国光模块，Lumentum/Coherent/Fabrinet 受益；若限制不落地，中国供应链继续放量，价格压力会反噬。
8. 项目取消反证：并网队列中存在大量投机项目，押金、监管审查、融资成本上行会让“纸面需求”消失。

## 7. 行动建议

| 标的 | 建议动作 | 理由 |
|---|---|---|
| FN | 执行深度研究 | 光模块制造瓶颈真实，估值仍可用增长解释，收入已体现。 |
| HPS.A | 加入观察名单 | 电力瓶颈最硬，纯度高；但利润率和估值安全边际不足。 |
| NVT | 加入观察名单，等液冷收入拆分 | 工程位置对，但 AI 液冷收入占比不透明。 |
| COHR | 只跟踪产业信号 | NVIDIA 验证强，但 PE 红灯，10 年回报不足。 |
| VRT | 作为行业温度计 | 基本面强，市值太大，赔率不够。 |
| POWL | 等订单转收入和回撤 | 订单爆发，但 TTM 增速尚未支撑估值。 |
| LITE | 暂不追踪为机会 | 纯度高但估值透支，红灯封顶。 |
| APH | 暂不追踪 | 好公司但太大、业务分散、瓶颈纯度不足。 |

## 8. 关键来源

- TrendForce, AI optical transceiver market and component bottlenecks, 2026-04-20: https://www.trendforce.com/presscenter/news/20260420-13017.html
- TrendForce, CSP 2026 CapEx forecast, 2026-05-06: https://www.prnewswire.com/news-releases/north-american-ai-data-center-expansion-drives-2026-capex-of-top-nine-csps-to-us830-billion-says-trendforce-302764269.html
- TrendForce, AI competition tightening CoWoS/3nm/substrates, 2026-04-30: https://www.trendforce.com/presscenter/news/20260430-13028.html
- TrendForce Insights, glass fiber cloth shortage, 2026-04-30: https://insights.trendforce.com/p/glass-fiber-cloth-shortage
- IEA, Energy and AI executive summary: https://www.iea.org/reports/energy-and-ai/executive-summary
- DOE Office of Electricity, large power transformer concerns: https://www.energy.gov/oe/addressing-security-and-reliability-concerns-large-power-transformers
- NREL/DOE hydropower LPT supply-chain challenges, 2026-07-15: https://www.nlr.gov/news/detail/program/2026/us-hydropower-faces-supply-chain-challenges-with-large-power-transformers
- Wood Mackenzie transformer deficit press release, 2025-08-14: https://www.woodmac.com/press-releases/power-transformers-and-distribution-transformers-will-face-supply-deficits-of-30-and-10-in-2025/
- Microsoft FY2026 Q3 earnings call: https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q3
- Amazon Q2 2026 results: https://www.aboutamazon.com/news/company-news/amazon-earnings-q2-2026-report
- Alphabet Q2 2026 CEO remarks: https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q2-2026/
- NVIDIA and Coherent strategic partnership, 2026-03-02: https://nvidianews.nvidia.com/news/nvidia-and-coherent-announce-strategic-partnership-to-develop-optics-technology-to-scale-next-generation-data-center-architecture
- NVIDIA and Lumentum strategic partnership, 2026-03-02: https://nvidianews.nvidia.com/news/nvidia-announces-strategic-partnership-with-lumentum-to-develop-state-of-the-art-optics-technology
- Fabrinet Q3 FY2026 results: https://www.sec.gov/Archives/edgar/data/1408710/000140871026000014/fn-2026504xex991q326.htm
- Lumentum Q3 FY2026 results: https://investor.lumentum.com/quarterly-results/default.aspx/1000/
- Coherent Q3 FY2026 SEC exhibit: https://www.sec.gov/Archives/edgar/data/820318/000119312526208972/d57080dex991.htm
- Coherent Q3 FY2026 investor presentation: https://www.sec.gov/Archives/edgar/data/820318/000119312526208972/d57080dex992.htm
- Vertiv Q2 2026 results: https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Second-Quarter-2026-with-Diluted-EPS-Growth-of-53-Adjusted-Diluted-EPS-Growth-of-60-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/default.aspx
- Vertiv Ohio thermal management expansion, 2026-03-30: https://www.vertiv.com/en-us/about/news-and-events/corporate-news/2026/vertiv-to-expand-ohio-manufacturing-to-boost-u.s.-production-of-critical-thermal-management-technologies-for-ai-data-centers/
- Powell Q2 FY2026 results: https://powellindustriesinc.gcs-web.com/news-releases/news-release-details/powell-industries-announces-second-quarter-fiscal-2026-results
- nVent/Siemens/NVIDIA reference architecture: https://www.nvent.com/en-us/resources/news/nvent-and-siemens-to-release-joint-reference-architecture-purpose-built-for-nvidia-ai-data-centers
- Carrier Q2 2026 results: https://www.carrier.com/us/en/news/carrierreports-second-quarter-2026-results/
- CoolIT 2026 capacity and liquid cooling scale: https://www.coolitsystems.com/resources/news/coolit-25-years-liquid-cooling/
- StockAnalysis/Fiscal.ai valuation pages for FN, LITE, POWL, APH, NVT: https://stockanalysis.com/
- Yahoo Finance valuation snapshot for VRT/COHR: https://finance.yahoo.com/
- GoMarketCap/FT market snapshots for HPS.A: https://gomarketcap.com/companies/TSX-HPS.A/hammond-power-solutions-inc and https://markets.ft.markitdigital.com/data/equities/tearsheet/summary?s=HPS.A%3ATOR
