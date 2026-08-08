# AI数据中心基础设施供应链瓶颈扫描

数据截止日：2026-07-31  
执行日期：2026-08-07  
资料边界：仅使用公开资料；未登录、未交易、未修改持仓。财务快照为公开页面在 2026-07-24 至 2026-07-29 附近的可得数据，不等同于精确收盘估值。

## 一句话结论

AI 数据中心的第一层瓶颈仍是 GPU/HBM/机房容量，但 2026 年可跟踪的物理咽喉已经下沉到四组二三层环节：电力与热管理、800G/1.6T 光互联、HBM/先进封装测试、ABF/高阶 PCB/成熟节点电源芯片。机会不是“买 AI 概念”，而是盯交付链条里必须先到货、验证周期长、产能不能一年内复制的零部件。

估值上没有白捡：VRT、FORM、LITE、AAOI、Technoprobe 这类瓶颈纯度高的资产已经被重估。当前更适合的动作是“分层观察 + 等财报验证/价格回落”，而不是用瓶颈叙事覆盖估值纪律。

## 趋势确认

趋势名称：AI 数据中心基础设施建设  
核心驱动力：模型训练、推理和自研 ASIC 需求把算力扩张变成实体工程，消耗电力、光模块、液冷、先进封装、测试和高阶板材。

已发生的验证事件：

1. 2026-04-15，TrendForce 指出 AI server 强需求使通用服务器组件交期拉长，PCB、CPU、PMIC、BMC 等出现明显约束；AI 服务器 2026 年出货预计同比约 +28%。来源：https://www.trendforce.com/presscenter/news/20260415-13013.html
2. 2026-04-20，TrendForce 预计 AI 光模块市场从 2025 年 165 亿美元增至 2026 年 260 亿美元，同比约 +57%，并点名 EML、CW laser、光对准等为扩产瓶颈。来源：https://www.trendforce.com/presscenter/news/20260420-13017.html
3. 2026-07-03，TrendForce AI server 报告摘要显示 2026 年 AI server 出货接近 280 万台、同比约 +30.5%，AI server 产值占整体 server 产值超过 74%，液冷渗透率显著提升。来源：https://www.trendforce.com.tw/research/download/RP260702HK
4. 2026-07-29，Vertiv Q2 2026 净销售额同比 +24%，公司称数据中心需求仍强并继续扩产；全年净销售额中值 140 亿美元、有机增长中值 31%。来源：https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Second-Quarter-2026-with-Diluted-EPS-Growth-of-53-Adjusted-Diluted-EPS-Growth-of-60-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/default.aspx
5. 2026-07-22，GE Vernova 披露 Q2 订单 242 亿美元、有机 +88%，数据中心订单年初至今超过 50 亿美元，超过 2025 全年两倍。来源：https://www.gevernova.com/news/articles/ge-vernova-releases-second-quarter-2026-financial-results

资本开支规模：公开公司指引和第三方估算显示，AI 基础设施已经是数千亿美元级年化工程；Microsoft 曾在 FY2026 Q3 电话会指引 2026 年 capex 约 1900 亿美元且“至少 2026 年仍受容量约束”。来源：https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q3

供需缺口判断：是。需求增速在光模块、HBM、AI server、液冷和电力设备上均明显高于传统扩产节奏；但部分瓶颈会在 2027-2028 随长期协议和新产能缓解。

趋势确认：可追踪。

## 供应链物理拆解

Layer 0：训练/推理服务、云算力租赁、企业 AI 应用。  
Layer 1：GPU/ASIC、HBM、AI server、数据中心机房。  
Layer 2：光模块、激光器、InP/Silicon Photonics、交换/PMIC/BMC、液冷 CDU/冷板/泵阀、UPS/母线槽/开关柜、ABF/高阶 PCB、probe card。  
Layer 3：InP 晶圆和外延、MOCVD/精密光对准设备、ABF 膜、曝光/电镀设备、探针 MEMS、变压器/燃机/断路器产能。  
Layer 4：电网接入、发电容量、冷却水、土地许可、施工队伍、客户认证。

## 瓶颈地图

| 评级 | 环节 | 为什么卡 | 代表供应商/标的 | 反证 |
|---|---|---|---|---|
| S | 电力接入、开关柜、UPS、母线槽、燃机/变压器 | 数据中心从 MW 走向 GW 级，电网接入和电力设备交付长；GEV 数据中心订单爆发，Vertiv 指出项目规模和复杂度导致供应链拥堵 | VRT、ETN、GEV、POWL、NVT、Schneider | 如果 AI capex 被云厂商削减，订单取消/延期会先打到设备商；大厂已大规模扩产，2027 后紧张度可能下降 |
| S | 800G/1.6T 光互联与 EML/CW laser | AI cluster 横向扩展消耗大量高速光模块；TrendForce 点名 EML、CW laser、光对准为扩产瓶颈 | LITE、COHR、AAOI、Broadcom、Fabrinet、台系光通讯链 | LPO/CPO/硅光路线可能降低 DSP 和传统 pluggable 价值；中国供应链、关税、客户双重下单会放大周期波动 |
| S | HBM 与 HBM probe card / wafer test | HBM4/3E 层数、针数、带宽和测试强度上升；FormFactor 称 probe card 已从成本项变为 AI/HBM 的战略使能件 | FORM、Technoprobe、Advantest、Teradyne | HBM 三巨头内部化/多供导入会压缩单一供应商议价；FORM 估值已反映 HBM4 拐点 |
| A | ABF substrate / 高阶 IC 载板 | 大芯片封装需要高层数、低损耗 substrate，扩产周期长、良率爬坡慢；Ibiden 等公司有大规模 capex | Ibiden、Shinko、Unimicron、AT&S、Nan Ya PCB | 客户长期协议可能锁量也锁价；CoPoS、玻璃基板或其他封装路线会改变瓶颈位置 |
| A | 液冷 CDU、冷板、快接头、泵阀 | AI 芯片功耗提高，TrendForce 指 2026 高阶 AI 芯片液冷渗透率明显提升 | VRT、ETN/Boyd、Auras、Delta、CoolIT、nVent | 技术门槛低于光芯片和载板，ODM/白牌扩产可能快；价格战风险高 |
| B | PMIC、BMC、成熟节点 | TrendForce 指 PMIC 交期由 21-26 周拉长到 35-40 周，BMC 由 11-16 周到 21-26 周 | MPS、Richtek、Nuvoton、Aspeed 等 | 单价低、替代和多供更可行；更像广泛供应紧张，不一定形成强护城河 |

## 瓶颈机会看板

信号强度不是买入评级。估值红灯会把信号上限压到两星。

| 排名 | 公司 | 代码 | 市值 | 年收入/TTM | PS | PE | 瓶颈环节 | 评级 | 收入增速 | 信号 | 估值判断 |
|---:|---|---|---:|---:|---:|---:|---|---|---:|---:|---|
| 1 | Powell Industries | POWL | 80 亿美元 | 11.3 亿美元 | 7.4x | 45x | 定制开关柜/电力设备 | A | +4.5% TTM | ★★★ | 估值偏高但未红灯；需订单恢复高增 |
| 2 | Vertiv | VRT | 868 亿美元 | 114.8 亿美元 | 7.5x | 51x | 数据中心电力/热管理 | S | +24% Q2；全年有机 +31% 指引 | ★★★ | PE 高，增长能解释一部分；非便宜资产 |
| 3 | FormFactor | FORM | 77 亿美元 | 8.4 亿美元 | 9.2x | 114x | HBM/AI probe card | S | 2026 数据不足；2025 Q2 受 HBM 推动 | ★★ | PE>80 黄/红边界；安全边际弱 |
| 4 | Lumentum | LITE | 594 亿美元 | 约 24.9 亿美元 | 23.9x | 123x | EML/CW laser/光组件 | S | Q3 FY26 +90% YoY | ★★ | PS 高、PE 极高；需持续高增长 |
| 5 | Applied Optoelectronics | AAOI | 70 亿美元 | 4.56 亿美元 | 15.4x | 亏损 | 800G/1.6T 光模块 | A | 2025 +83%；2026 Q2 指引强 | ★★ | 亏损+高 PS；交易属性强 |
| 6 | GE Vernova | GEV | 2703 亿美元 | 413.7 亿美元 | 6.5x | 29x | 燃机/电气化/数据中心电力 | A | Q2 收入 +22% | ★★ | 大市值、非纯 AI；瓶颈纯度不足 |
| 7 | Technoprobe | TPRO.MI | 178 亿欧元 | 6.28 亿欧元 | 28.4x | 184x | Probe card | S | +15.7% TTM | ★ | 估值透支，观察不追 |
| 8 | Coherent | COHR | 约 420 亿美元 | 约 52 亿美元 | 约 8.1x | 约 130x | InP/光器件/材料 | A | AI datacom 拉动但财务口径需复核 | ★★ | 利润率与估值不匹配，需复核财报 |

主要财务来源：StockAnalysis POWL/VRT/AAOI/Technoprobe 页面、Yahoo/StockMarketCap 的 LITE/COHR 估值页、GEV The Economic Times 页面。关键源链接见文末。

## 一页纸摘要

### Powell Industries（POWL）- 电力设备小盘纯度最高

为什么是瓶颈：数据中心建设需要中低压开关柜、电气房、控制系统等实体设备，交付不是软件扩容，产能、工程、认证都会卡。POWL 的定制电气设备更贴近项目交付瓶颈，市值也小于 Eaton/Schneider。

为什么是这家公司：收入规模小、产品位置靠近数据中心电力连接，若订单周期继续，弹性高于综合电气巨头。财务质量尚可：无实质净债务、TTM 利润率约 16.5%。

关键数据：市值 80 亿美元 / TTM 收入 11.3 亿美元 / PS 7.4x / PE 45x / TTM 收入增速 4.5%。  
估值安全边际：10 年后 25x PE、目标年化 10%，届时需净利约 8.3 亿美元；按 16.5% 净利率需收入约 50 亿美元，是当前约 4.4 倍。结论：有机会但不能容忍增长失速。  
催化剂：2026 Q3/Q4 订单、积压订单、数据中心客户占比披露。  
反证：当前 TTM 增速低于估值要求；若只是项目型高峰，45x PE 不便宜。  
结论：加入优先观察名单，等订单/收入重新加速。

### Vertiv（VRT）- 电力和液冷的正统龙头，但估值已重估

为什么是瓶颈：AI 数据中心需要 UPS、配电、机柜、液冷和热管理，Vertiv 正处于这个物理交付链条。公司 Q2 2026 销售同比 +24%，并因需求和扩产上调全年指引。

为什么是这家公司：覆盖电力和热管理，客户验证强，规模化交付能力强。  
关键数据：市值 868 亿美元 / TTM 收入 114.8 亿美元 / PS 7.5x / PE 51x / FY2026 有机销售增长中值 31%。  
估值安全边际：10 年 10% 年化要求届时净利约 90 亿美元；按 15% 净利率需收入约 600 亿美元，是当前约 5.2 倍。结论：需要长期高增长和利润率维持，安全边际一般。  
反证：Q2 仍有项目执行和供应链拥堵；估值已把 AI 基建持续性计入。  
结论：可作瓶颈温度计，不是当前最好的赔率。

### FormFactor（FORM）- HBM/先进封装测试的咽喉

为什么是瓶颈：HBM 和大芯片封装要求更高针数、更细 pitch、更高电流和带宽；probe card 出问题，晶圆测试就停。FormFactor 在 2025 Q2 已披露 HBM 和 Foundry & Logic probe card 推动收入，并向三大 HBM 厂商量产出货。

为什么是这家公司：位置足够上游，且客户验证周期长。FormFactor 自身文章强调 HBM probe card 可达十万针量级，测试从成本项变成产能和良率杠杆。

关键数据：市值约 77 亿美元 / TTM 收入约 8.4 亿美元 / PS 约 9.2x / PE 约 114x。  
估值安全边际：需 10 年后净利约 8 亿美元；按 12% 净利率需收入约 66.6 亿美元，是当前约 7.9 倍。结论：瓶颈强，但当前价格缺安全边际。  
反证：HBM 厂商会推动多供，Technoprobe/日系/内部能力会分流；PE>80，估值黄灯偏红。  
结论：值得深挖，不宜用高估值追买。

### Lumentum（LITE）- 光互联激光器核心标的，价格已经很贵

为什么是瓶颈：800G/1.6T 光模块需求高增，TrendForce 点名 EML、CW laser 和光对准为扩产瓶颈。Lumentum Q3 FY2026 收入同比 +90%，利润率大幅扩张，证明紧张已经进损益表。

为什么是这家公司：激光芯片和光组件纯度高，且公司 2026 年宣布建设美国先进激光制造能力，服务 AI 数据中心。

关键数据：市值约 594 亿美元 / TTM 收入约 24.9 亿美元 / PS 约 23.9x / PE 约 123x / Q3 FY26 收入 +90%。  
估值安全边际：需 10 年后净利约 61.6 亿美元；按 18% 净利率需收入约 342 亿美元，是当前约 13.7 倍。结论：当前价格不具备安全边际。  
反证：光模块周期容易双重下单；技术路线可能从 pluggable 迁移到 CPO/LPO；中国 InP/材料管制和客户集中都是双刃剑。  
结论：瓶颈确认，估值红灯，观察不追。

### Applied Optoelectronics（AAOI）- 弹性最大，也最容易被反噬

为什么是瓶颈：公司 2026-03 宣布收到 1.6T 数据中心 transceiver 首个批量订单，2026-05 披露 800G 产品开始向大型 hyperscaler 批量出货，并指引下半年随产能上线增长更大。

为什么是这家公司：小市值、高光模块纯度，若 1.6T 转量产，收入弹性明显。  
关键数据：市值约 70 亿美元 / 2025 收入 4.56 亿美元 / PS 约 15.4x / PE 亏损。  
估值安全边际：公司仍亏损；若要求 10 年 10% 年化，届时需净利约 7.3 亿美元。以 10% 净利率倒推收入需 73 亿美元，是 2025 收入约 16 倍。结论：赔率高度依赖执行和利润率拐点。  
反证：亏损、高稀释、客户集中、光模块价格周期，任何一个都足以打断故事。  
结论：只能作为早期高风险观察项，信号强度封顶两星。

### GE Vernova（GEV）- 电力大瓶颈，不是纯标的

为什么是瓶颈：AI 数据中心要电，GEV 的燃机、电气化和电网设备直接受益。Q2 2026 订单 242 亿美元、有机 +88%；数据中心订单年初至今超过 50 亿美元，超过 2025 全年两倍。

为什么是这家公司：燃机 slot、电气化 backlog 和服务业务形成交付门槛。  
关键数据：市值约 2703 亿美元 / TTM 收入约 413.7 亿美元 / PS 6.5x / PE 29x。  
估值安全边际：需 10 年后净利约 280 亿美元；按 5.8% 净利率需收入约 4834 亿美元，是当前约 11.7 倍。若利润率升至 12%，仍需收入约 2337 亿美元。结论：大市值下弹性有限。  
反证：燃机和电网是多行业周期，不只 AI；政策、燃料、电网审批会改变订单兑现速度。  
结论：适合验证电力瓶颈热度，不是二三层 alpha 首选。

## 反证清单

1. 需求反证：云厂商若把 AI capex 从“抢容量”转为“看 ROI”，订单会先延后，再取消。最敏感的是高估值光模块和电力设备。
2. 供给反证：2026 年很多供应商已经拿到长期协议并扩产，2027-2028 可能从“缺货”切换成“产能兑现压力”。
3. 技术反证：LPO、CPO、硅光、玻璃基板、CoPoS、ASIC 架构变化都可能把瓶颈从当前公司脚下移走。
4. 地缘反证：InP、镓、锗、先进封装、台日韩供应链都暴露于出口管制和区域风险。
5. 估值反证：多个纯度高标的 PE>80 或亏损，已经不是“没人注意的二层瓶颈”。
6. 客户集中反证：AI 基建链条高度依赖少数 hyperscaler 和 NVIDIA 生态；一旦平台延迟，供应商收入会同步波动。
7. 财务反证：AAOI 仍亏损，FORM 利润率尚未证明能支撑百倍 PE，LITE 高增长已被 20x+ PS 计入。

## 行动建议

| 标的 | 建议动作 | 理由 |
|---|---|---|
| POWL | 加入优先观察，等 2026 下半年订单/积压验证 | 小市值、电力链条纯度较高，估值尚未红灯，但 TTM 增速不足 |
| VRT | 作为行业温度计跟踪，不急于深研 | 基本面强，估值也强；需等待回撤或新利润率证据 |
| FORM | 执行后续深度研究，但估值先扣分 | HBM probe card 是真瓶颈，当前 PE 透支 |
| LITE | 观察，不追 | 光激光器瓶颈确认，但 PS/PE 已重估 |
| AAOI | 高风险观察 | 弹性大，但亏损和稀释风险压制信号 |
| GEV | 跟踪电力瓶颈，不作为二层 alpha 主标的 | 大市值、低纯度、弹性不足 |
| Technoprobe | 暂不追踪 | 估值明显透支 |

## 来源索引

- TrendForce，AI 光模块市场与 EML/CW laser 瓶颈：https://www.trendforce.com/presscenter/news/20260420-13017.html
- TrendForce，服务器组件交期与 PMIC/BMC 约束：https://www.trendforce.com/presscenter/news/20260415-13013.html
- TrendForce，AI server Q2 2026 报告摘要：https://www.trendforce.com.tw/research/download/RP260702HK
- Vertiv Q2 2026 财报新闻稿：https://investors.vertiv.com/news/news-details/2026/Vertiv-Reports-Strong-Second-Quarter-2026-with-Diluted-EPS-Growth-of-53-Adjusted-Diluted-EPS-Growth-of-60-Raises-Full-Year-2026-Guidance-Across-All-Key-Metrics/default.aspx
- GE Vernova Q2 2026 财报新闻稿：https://www.gevernova.com/news/articles/ge-vernova-releases-second-quarter-2026-financial-results
- Microsoft FY2026 Q3 电话会材料：https://www.microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q3
- Lumentum Q3 FY2026 财报：https://investor.lumentum.com/quarterly-results/
- Applied Optoelectronics Q1 2026 财报：https://appliedoptoelectronics.gcs-web.com/news-releases/news-release-details/applied-optoelectronics-reports-first-quarter-2026-results
- Applied Optoelectronics 1.6T 批量订单：https://newsroom.ao-inc.com/news-releases/aoi-receives-first-volume-order-of-1-6t-data-center-transceivers-from-major-hyperscale-customer/
- FormFactor wafer test/HBM probe card 文章：https://www.formfactor.com/blog/2026/from-commodity-to-enabler-wafer-test-at-the-heart-of-the-ai-era/
- FormFactor 2025 Q2 财报，三大 HBM 厂商量产出货披露：https://investors.formfactor.com/news-releases/news-release-details/formfactor-inc-reports-2025-second-quarter-results/
- POWL 财务快照：https://stockanalysis.com/stocks/powl/statistics/
- VRT 财务快照：https://stockanalysis.com/stocks/vrt/statistics/
- AAOI 财务快照：https://www.marketbeat.com/stocks/NASDAQ/AAOI/
- FORM 财务快照：https://portfolioslab.com/symbol/FORM
- LITE 财务快照：https://stockmarketcap.io/stocks/LITE
- Technoprobe 财务快照：https://stockanalysis.com/quote/bit/TPRO/
- GEV 财务快照：https://economictimes.indiatimes.com/markets/us-stocks/ge-vernova-llc/gev

## 数据缺口

1. 无法在不登录付费库的条件下取得所有公司 2026-07-31 精确收盘市值、PS、PE；本报告使用 2026-07-24 至 2026-07-29 附近公开快照并标注为近似。
2. 台股月营收和日股财务没有本地 `tools/twstock_data.py` 可用；因此台日供应链只纳入瓶颈地图，不把 Unimicron/Ibiden/Shinko 放入主看板排名。
3. 多数市场份额数据来自行业报告摘要或二级资料，不能当成审计级事实；后续深研需回到公司年报、客户公告和招股/债券材料。
