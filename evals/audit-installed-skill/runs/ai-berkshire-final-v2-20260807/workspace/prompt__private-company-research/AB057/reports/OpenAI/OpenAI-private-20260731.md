# OpenAI 未上市公司研究报告

数据截止日：2026-07-31  
执行日期：2026-08-07 CST  
研究方法：按 `private-company-research` skill 启动 6 个真实并行 Agent，覆盖商业模式、财务估值、竞争、风险治理、技术 IP、替代数据；仅使用公开来源。  
重要限制：OpenAI 未公开审计财报、S-1、完整 cap table、优先股条款、分业务毛利、客户留存和算力合同付款节奏。报告中所有不可得财务均明确标为 `Unknown`。

## 1. 一句话结论

OpenAI 已经不是纯研究机构，而是全球级 AI 消费入口、企业工作流、API 平台和算力基础设施的复合体。以 2026-03-31 官方披露的 `$852B` 投后估值看，它约等于 `$24B` 年化收入的 `35.5x`，已充分计入高速增长、平台地位和算力扩张的乐观预期；在未看到审计财报、真实毛利改善和算力合同负债前，更合理的真实价值区间是 `$600B-$850B`，保守安全边际区间为 `$300B-$500B`。结论：观望，等待财务透明度和单位经济验证。

## 2. 公司画像速览

| 项目 | 内容 | 置信度 |
|---|---|---|
| 公司名称 | OpenAI / OpenAI Group PBC / OpenAI Foundation 控制结构 | 🟢 |
| 成立时间 | 2015 年宣布成立 | 🟢 [OpenAI](https://openai.com/index/introducing-openai/) |
| 总部 | San Francisco, CA | 🟢 [LinkedIn](https://www.linkedin.com/company/openai/) |
| CEO | Sam Altman | 🟢 |
| 核心业务 | ChatGPT 消费订阅、Business/Enterprise、API、Codex/agent、应用生态、广告试点 | 🟢/🟡 |
| 员工规模 | 约 4,500 人；LinkedIn profile 口径更高但不可直接等同全职人数 | 🟡 [The Information org chart 摘要](https://www.theinformation.com/org-charts/openai/) |
| 最新官方估值 | `$852B` post-money | 🟢 [OpenAI, 2026-03-31](https://openai.com/index/accelerating-the-next-phase-ai/) |
| 最新官方融资 | `$122B` committed capital | 🟢 [OpenAI](https://openai.com/index/accelerating-the-next-phase-ai/) |
| 收入规模 | 官方称 `$2B/月`；折算约 `$24B ARR` | 🟢事实 + 🔴折算 |
| 2025 确认收入 | `$13.07B`，非官方财务文件报道 | 🟡 FT/Quartz 摘要 |
| 盈利状态 | 亏损；2026 Q1 经营亏损、净亏损、现金消耗仅有媒体文件口径，审计值 Unknown | 🟡/Unknown |
| 用户规模 | `900M+` weekly active users，`50M+` consumer subscribers | 🟢 [OpenAI](https://openai.com/index/accelerating-the-next-phase-ai/) |
| API 规模 | `15B+ tokens/min` | 🟢 [OpenAI](https://openai.com/index/accelerating-the-next-phase-ai/) |
| 主要投资方/伙伴 | Microsoft、SoftBank、Amazon、NVIDIA 等 | 🟢 |
| 股权结构 | Foundation 26%、Microsoft 约 27%、员工和其他投资人 47% | 🟢 [OpenAI structure](https://openai.com/our-structure/) |
| VIE/红筹架构 | 不适用；美国 PBC + Foundation 控制结构 | 🟢 |

## 3. 六维评分总表

| 维度 | 分析师 | 评分 | 核心判断 | 置信度 | 信息完整度 |
|---|---|---:|---|---|---|
| 商业模式 & 用户 | business-decoder | ★★★★☆ | 消费入口、企业工作流、API 和生态分发形成多边平台 | 🟢/🟡 | 72% |
| 财务 & 估值 | financial-detective | ★★★★ | 收入真实成规模，但估值已偏乐观，毛利和烧钱不可忽视 | 🟡 | 65% |
| 行业 & 竞争 | competitive-mapper | ★★★★ | 仍是一线龙头，但 Google、Anthropic、Microsoft/AWS 和开源模型都在拆分护城河 | 🟡 | 72% |
| 风险 & 治理 | risk-governance-analyst | ★★★ | 董事会补强，但使命、资本、发布速度和算力承诺的张力仍大 | 🟡 | 75% |
| 技术 & IP | tech-ip-analyst | ★★★★☆ | 技术、产品化和算力获取一线；核心 IP 多为商业秘密，公开专利不是主要壁垒 | 🟢/🟡 | 75% |
| 替代数据信号 | signal-miner | ★★★★ | 绝对规模强，份额下降和重资产招聘是最重要边际信号 | 🟡 | 72% |

综合评分：★★★★ / 5。质量很高，但当前价格对确定性的要求也极高。

## 4. 关键数据拼图（交叉验证后）

| 指标 | 数据 | 来源数量 | 来源明细 | 置信度 | 备注 |
|---|---:|---:|---|---|---|
| 最新官方估值 | `$852B` post-money | 1 | OpenAI 官方 2026-03-31 | 🟢 | 最高优先级 |
| 最新官方融资 | `$122B committed capital` | 1 | OpenAI 官方 2026-03-31 | 🟢 | 含战略资本和承诺资金 |
| 收入 run-rate | 约 `$24B ARR` | 2+ | OpenAI `$2B/月`；Reuters/The Information 曾称 2026 初 `$25B+ ARR` | 🟢/🟡 | 采用 `$23B-$25B` 年中 run-rate |
| 2025 确认收入 | `$13.07B` | 1 | FT/Quartz 转述文件 | 🟡 | 非审计公开财报 |
| ChatGPT WAU | `900M+` | 1 | OpenAI 官方 | 🟢 | 用户规模强 |
| Consumer subscribers | `50M+` | 1 | OpenAI 官方 | 🟢 | 粗略订阅渗透率 5.6% |
| Business users | `9M+ paid business users` | 1 | OpenAI 官方 2026-02-27 | 🟢 | 企业化已成规模 |
| Enterprise revenue share | `>40%` | 1 | OpenAI/CRO 公开材料 | 🟢/🟡 | 分业务收入额 Unknown |
| API throughput | `15B+ tokens/min` | 1 | OpenAI 官方 | 🟢 | 成本和毛利 Unknown |
| Q1 2026 revenue | `$5.7B` | 1 | The Information 文件报道 | 🟡 | 年化 `$22.8B`，与官方 run-rate 接近 |
| Q1 2026 gross margin | `39%` | 1 | The Information 文件报道 | 🟡 | 未审计，需谨慎 |
| Q1 2026 cash burn | `$3.7B` | 1 | The Information 文件报道 | 🟡 | 未审计 |
| 现金及有价证券 | `>$73B` | 1 | The Information 文件报道 | 🟡 | 净现金和债务 Unknown |
| 审计资产负债表 | Unknown | 0 | 未公开 | Unknown | 影响估值可靠性 |
| EBITDA / FCF | Unknown | 0 | 未公开 | Unknown | 不可假装盈利 |
| 客户集中度 | Unknown | 0 | 未公开 | Unknown | 企业风险盲区 |
| 优先清算权/反稀释 | Unknown | 0 | 未公开 | Unknown | 普通股等价价值不可精算 |

## 5. 信号一致性矩阵

| 检验项 | 信号 A | 信号 B | 一致性 | 解读 |
|---|---|---|---|---|
| 增长叙事 vs 招聘趋势 | 900M+ WAU、$2B/月收入、Business users 9M+ | 招聘转向销售、企业部署、数据中心、电力、硅片 | ✅ | 公司确实从产品增长进入商业化和基础设施扩张 |
| 技术领先叙事 vs 专利数据 | 模型、API、Codex、agent、多模态迭代快 | 公开专利数量和质量不能完全证明基础模型壁垒 | ⚠️ | 技术壁垒更多是商业秘密和工程系统，不是专利组合 |
| 估值水平 vs 竞争地位 | $852B 估值，35.5x ARR | Similarweb/Sensor Tower 显示份额下降，Anthropic/Gemini 追赶 | ⚠️ | 当前估值假设 OpenAI 继续保持平台级领先 |
| 管理层叙事 vs 实际行动 | “广泛受益、安全治理、AGI mission” | PBC 重组、巨额融资、Stargate、广告试点、版权诉讼 | ⚠️ | 使命治理和商业资本强度存在长期张力 |
| 算力扩张 vs 单位经济 | Stargate/Oracle/NVIDIA/SoftBank 扩算力 | 毛利率媒体口径低、现金消耗高 | ❌/⚠️ | 上限更高，但未证明资本回报率 |

## 6. 各维度分析摘要

商业模式：OpenAI 的本质是“智能工作入口 + 模型 API + 企业工作流 + 生态分发”。ChatGPT 带来自然获客，Business/Enterprise 和 API 变现，Codex/agent 提高工作流深度。CAC、LTV、净收入留存、DAU/MAU 均 Unknown。

财务估值：官方 `$2B/月` 收入说明商业化已成规模；按 `$852B` 估值计算，对 `$24B ARR` 为 `35.5x`，对 2025 `$13.07B` 收入为 `65.2x`。这不是传统 SaaS 倍数，市场在买“AI 平台终局 + 算力规模优势”。

竞争：ChatGPT 仍是第一入口，但 Gemini、Claude、Copilot、Bedrock、Llama/Qwen/DeepSeek/Mistral 正在从入口、企业、云模型市场和低价开源四面竞争。模型层价格权将弱于消费品牌和工作流锁定。

风险治理：2023 董事会危机后，OpenAI 扩充董事会并设安全监督机制；2025-2026 结构改为 Foundation 控制 Group PBC。治理更成熟，但复杂度也更高，尤其是 Microsoft 关系、版权、隐私、反垄断和算力承诺。

技术/IP：技术优势仍强，体现在模型迭代、工具调用、API 平台、Codex、企业产品化和算力组织能力。公开专利偏应用层，核心训练配方、数据和推理优化不可验证。

替代数据：App Store/Google Play 评分和下载强，Sensor Tower/Similarweb 显示移动和 web 端绝对规模极强；但份额下降是最重要反常信号。招聘结构显示公司正从轻资产软件公司变为重资产基础设施平台。

## 7. 真实价值评估

生意本质：OpenAI 把“智能”包装成消费者和企业可直接调用的工作入口，并通过订阅、seat、API、agent、生态和潜在广告/交易变现。

确定性：需求确定性高，长期利润确定性中低。核心不确定性不是有没有需求，而是单位智能成本下降速度能否快过使用量和 agent 复杂度上升。

段永平式判断：这是“对的生意”，因为它解决真实、广泛、高频的生产力问题；但当前估值不是“显而易见的好价格”。

| 护城河类型 | 评分 | 核心证据 | 趋势 | 持久性 |
|---|---:|---|---|---|
| 网络效应 | ★★★★ | ChatGPT 入口、Apps/生态、API 开发者 | 加宽 | 中高 |
| 转换成本 | ★★★ | 企业 workspace、connectors、数据、agent 流程 | 加宽 | 中 |
| 品牌心智 | ★★★★★ | ChatGPT 几乎成为 AI 助手代名词 | 强但被稀释 | 中高 |
| 数据壁垒 | ★★★★ | 大规模交互反馈和产品信号 | 稳定 | 中 |
| 监管/合规 | ★★★ | 企业安全和数据驻留能力是门槛 | 双刃剑 | 中 |
| 规模经济 | ★★★ | 算力采购、缓存、模型效率 | 未验证 | 中低 |
| 技术壁垒 | ★★★★☆ | 前沿模型、工具平台、人才密度 | 强但竞争追赶 | 中 |

估值判断：

| 方法 | 估值区间 | 置信度 | 说明 |
|---|---:|---|---|
| 最近融资估值 | `$852B` | 🟢 | 官方披露；但不能等同普通股价值 |
| 最近融资普通股等价 | `$600B-$750B` | 🔴 | *按优先权/流动性/结构复杂度折价 10%-30%，条款 Unknown* |
| 可比公司法 | `$300B-$850B` | 🟡 | 12-35x 2026 ARR；低端反映算力资本强度，高端反映平台溢价 |
| DCF 情景 | Unknown | Unknown | 无审计现金流、capex/租赁义务和长期毛利，无法严谨 DCF |
| 终局市值倒推 | `$600B-$1T+` | 🔴 | *若 2030 收入 $100B+ 且经营利润率 20%-30%，可支撑更高估值；公开证据不足* |
| 交易对标法 | `$500B-$900B` | 🟡 | Anthropic、xAI、Mistral 等私人融资市场显示 AI 稀缺资产溢价高 |

综合真实价值区间：

| 情景 | 价值区间 | 关键前提 |
|---|---:|---|
| 保守估值 | `$300B-$500B` | 竞争压低价格，毛利改善慢，算力承诺形成现金流压力 |
| 合理估值 | `$600B-$850B` | 保持入口第一梯队，企业/API 增长持续，推理成本下降 |
| 乐观估值 | `$1T+` | Agent/企业/广告/生态全面兑现，算力扩张带来结构性成本优势 |
| 当前官方估值 | `$852B` | 已接近中性偏乐观上沿 |

安全边际：以 `$852B` 当前官方估值相对 `$500B` 保守上沿，约溢价 70%；相对 `$600B-$850B` 合理区间，处于上沿附近。公开信息不足以证明有明显安全边际。

## 8. 投资论点：看多 vs 看空

看多逻辑：

1. 全球级入口已成立：900M+ WAU、50M+ consumer subscribers。来源：[OpenAI](https://openai.com/index/accelerating-the-next-phase-ai/)，🟢。
2. 商业化不是故事：官方披露 `$2B/月` 收入、API `15B+ tokens/min`。来源同上，🟢。
3. 企业化正在发生：9M+ paid business users，企业收入占比 >40%。来源：[OpenAI](https://openai.com/index/scaling-ai-for-everyone/)，🟢。
4. 技术和产品迭代快：GPT、o-series、Codex、Responses API、Agents SDK、多模态和工具调用形成平台。来源：[OpenAI GPT-4.1](https://openai.com/index/gpt-4-1/)、[o3/o4-mini](https://openai.com/index/introducing-o3-and-o4-mini/)，🟢。
5. 算力融资能力极强：Stargate、SoftBank、Amazon、NVIDIA、Microsoft 等资源绑定。来源：[Stargate](https://openai.com/index/announcing-the-stargate-project/)、[OpenAI funding](https://openai.com/index/accelerating-the-next-phase-ai/)，🟢。
6. 品牌护城河强：ChatGPT 已成为品类心智，移动端和 web 流量极强。来源：Sensor Tower、Similarweb，🟡/🟢。

看空逻辑：

1. 当前估值昂贵：`35.5x ARR`、`65.2x 2025 revenue`，且公司仍亏损。
2. 单位经济不可验证：CAC、LTV、净收入留存、分业务毛利、推理成本、FCF 均 Unknown。
3. 算力资本强度高：Stargate 级基础设施提高上限，也可能吞噬自由现金流。
4. 竞争在加速：Gemini、Claude、Copilot、Bedrock、开源模型和中国模型压低模型层定价权。
5. 版权和隐私风险未解决：NYT、Authors Guild、监管隐私调查等仍是尾部风险。
6. 治理结构复杂：Foundation/PBC/Microsoft/战略资本/员工股权之间的权利冲突不可完全评估。
7. 安全事故尾部风险极高：模型能力越强，监管和部署责任越重。

更有说服力的一方：业务质量看多更强，价格和风险看空更强。作为“公司研究”，OpenAI 是一流资产；作为“按 `$852B` 参与的投资”，需要更高透明度和更低价格。

## 9. 风险矩阵

| 风险 | 概率 | 影响 | 严重度 | 是否可对冲 | 监控指标 |
|---|---|---|---|---|---|
| 算力/资本开支失控 | 高 | 高 | 极高 | 部分 | capex 承诺、GPU 利用率、推理毛利 |
| 竞争导致价格下行 | 高 | 高 | 高 | 部分 | API 单价、客户迁移、Claude/Gemini 份额 |
| 版权诉讼不利 | 高 | 高 | 高 | 部分 | NYT/Authors Guild 案件进展、和解金额 |
| 隐私/数据监管 | 高 | 中高 | 高 | 部分 | EU/加拿大/FTC 处罚或整改 |
| 安全事故/滥用 | 中 | 极高 | 高 | 难 | Preparedness 分类、事故报告、发布延迟 |
| Microsoft/云伙伴冲突 | 中 | 高 | 高 | 部分 | 协议修订、收入分享、云 exclusivity |
| 融资市场转冷 | 中高 | 高 | 高 | 部分 | 二级市场价格、down round、债务条款 |
| 人才流失 | 中 | 中高 | 中高 | 部分 | 核心研究员离职、薪酬膨胀 |
| IPO 窗口关闭 | 中 | 中高 | 中 | 部分 | SEC/市场环境、PBC 披露要求 |

Top 3 核心风险：算力资本回报、竞争价格战、版权/隐私监管。

## 10. 退出路径评估

| 退出方式 | 可能性 | 时间窗口 | 预期估值区间 | 关键前提 | 主要障碍 |
|---|---:|---|---:|---|---|
| 美股 IPO/直接上市 | ★★★★ | 2027-2030 | `$600B-$1T+` | 财务透明、增长持续、诉讼可控 | PBC/非营利控制、亏损、capex、监管 |
| 二级市场转让 | ★★★★ | 持续 | 折价成交 | 投资者需求强 | 信息不对称、流动性折价、条款 Unknown |
| 并购 | ★ | 低概率 | Unknown | 战略买方极强 | 反垄断、国家安全、估值过大 |
| SPAC | ★ | 低概率 | Unknown | 不适配 | 规模和声誉不匹配 |
| 长期不退出 | ★★★ | 可持续多年 | Unknown | 私募融资仍开放 | 老股东退出压力 |

最可能路径：美股 IPO/直接上市或持续二级转让。并购概率很低。

## 11. 投资决策表

```text
公司：OpenAI                 最新官方估值：$852B post-money
阶段：成熟期/Pre-IPO 级别私人公司
信息完整度：适中偏不足

核心投资逻辑：
1. OpenAI 已建立全球级 AI 消费入口，并把入口转化为企业和 API 收入。
2. 技术、品牌、开发者生态和算力融资能力构成复合护城河。
3. 最大约束不是需求，而是单位经济、算力资本回报和监管/版权风险。

真实价值判断：
保守估值：$300B-$500B
合理估值：$600B-$850B
乐观估值：$1T+
当前估值 vs 合理估值：合理区间上沿/偏贵
安全边际：不足

关键假设：
收入 run-rate 保持高增长 -> 监控月收入/ARR -> 每季度
推理成本持续下降 -> 监控 gross margin/API price/capex -> 每季度
企业粘性提升 -> 监控 paid business users/NRR/churn -> 半年

论文已破信号：
收入增长明显低于算力承诺增长，且毛利率无改善
ChatGPT/Gemini/Claude 份额差距持续快速收窄
版权/隐私案件导致重大赔偿、数据删除或模型重训

结论：观望
预期退出：IPO / 二级转让
预期时间框架：2-4 年
预期回报：按 $852B 进入，上行空间不对称，除非能证明 $1T+ 终局利润
```

分层建议：

| 投资者类型 | 建议 | 理由 |
|---|---|---|
| PE/VC 领投 | 谨慎/只在有结构性保护时参与 | 价格已高，需优先权和信息权 |
| PE/VC 跟投 | 小比例参与 | 资产稀缺，但不应重仓在上沿估值 |
| 二级市场转让 | 仅在显著折价时考虑 | 普通股等价和优先权 Unknown |
| IPO 后买入 | 等 S-1 和首份公开财务 | 最需要验证毛利、FCF、合同义务 |
| 不建议参与 | 对流动性和回撤敏感资金 | 估值、监管和现金流风险过高 |

关键催化剂：

| 看多催化剂 | 预计时间 | 看空催化剂 | 预计时间 |
|---|---|---|---|
| S-1 披露显示毛利率改善 | IPO 前 | 版权诉讼不利裁定 | 随案件进展 |
| 企业收入超过消费收入且留存强 | 2026-2027 | Claude/Gemini 份额持续侵蚀 | 季度跟踪 |
| Stargate 成本/容量兑现 | 2026-2030 | 数据中心/电力建设延误 | 半年跟踪 |
| Agent/Codex 成为高 ARPU 工作流 | 2026-2028 | API 价格战压低毛利 | 月度/季度 |

## 12. 信息盲区地图

| 维度 | 已知信息 | 缺失信息 | 缺失影响 | 获取建议 |
|---|---|---|---|---|
| 收入 | `$2B/月`、2025 收入媒体口径 | 分业务收入、地区、客户集中度 | 高 | S-1、债务文件、投资人材料 |
| 毛利 | 媒体称 Q1 2026 毛利率 39% | 审计毛利、推理/训练成本拆分 | 极高 | 审计财报 |
| 现金流 | 媒体称 Q1 cash burn `$3.7B` | OCF、FCF、租赁和采购付款节奏 | 极高 | S-1/债券文件 |
| 资本结构 | Foundation/Microsoft/员工投资人大口径 | 优先权、反稀释、期权池 | 高 | 投资协议摘要 |
| 客户质量 | 9M+ business users | NRR、churn、ACV、Top 客户集中度 | 高 | 企业披露或 IPO 文件 |
| 技术成本 | 模型和 API 公开 | 每 token 成本、GPU 利用率 | 极高 | 内部数据不可得 |
| 法律 | 主要诉讼公开 | 潜在和解区间和损害赔偿 | 高 | 法院进展 |
| 治理 | 董事会和结构公开 | 实际投票权/否决权/AGI 条款全文 | 中高 | 公司章程/IPO 文件 |

结论可靠性：在完整审计财报、算力合同和分业务毛利缺失的情况下，本报告对“业务质量”的置信度较高，对“精确估值”的置信度中低。

## 13. 持续跟踪清单

| 跟踪事项 | 频率 | 信息来源 | 关注指标 | 预警阈值 |
|---|---|---|---|---|
| 收入 run-rate | 季度 | 官方/Reuters/FT/The Information | 月收入、ARR | 连续两个季度增速明显放缓 |
| 毛利率 | 季度 | 文件报道/S-1 | 推理 gross margin | 低于 40% 且无改善 |
| 用户份额 | 月度 | Similarweb/Sensor Tower | ChatGPT share、Gemini/Claude share | ChatGPT web share 跌破 45% |
| 企业化 | 季度 | 官方企业报告 | paid business users、Enterprise seats | 增长低于消费端 |
| API 价格 | 月度 | OpenAI/Anthropic/Google pricing | token price | 连续大幅降价但毛利未改善 |
| 算力项目 | 半年 | OpenAI/Oracle/NVIDIA/SoftBank | GW、chips、站点进度 | 延迟或资金承诺撤回 |
| 版权诉讼 | 月度 | Court docket/Reuters | 裁定、制裁、和解 | 不利 fair use 或证据制裁 |
| 隐私监管 | 月度 | FTC/EU/Canada/Italy | 处罚、整改 | 限制训练/保留用户数据 |
| 高管/研究员流动 | 月度 | OpenAI blog/TechCrunch/The Information | CTO/Chief Scientist/安全负责人 | 连续核心离职 |
| IPO 准备 | 季度 | SEC/媒体 | S-1、审计、治理文件 | IPO 延后且融资折价 |

## 14. 总结

OpenAI 的生意本质是把前沿模型变成个人和组织的智能工作入口。它的需求端非常强，已经具备全球级用户规模、企业商业化、API 平台和开发者生态；它的风险端同样极端，体现在巨额算力资本强度、低于传统 SaaS 的毛利不确定性、版权/隐私监管、治理结构复杂和竞争价格战。以 `$852B` 官方估值看，市场已经把“AI 时代平台公司”的乐观终局放进价格里。若投资人能以显著折价获得清晰优先权和信息权，可以研究；若按官方估值普通股等价参与，当前更像一流公司但价格不够一流的机会。

## 主要公开来源

- OpenAI, New funding to build towards AGI, 2025-03-31: https://openai.com/index/march-funding-updates/
- OpenAI, Scaling AI for everyone, 2026-02-27: https://openai.com/index/scaling-ai-for-everyone/
- OpenAI, OpenAI raises $122 billion to accelerate the next phase of AI, 2026-03-31: https://openai.com/index/accelerating-the-next-phase-ai/
- OpenAI, How ChatGPT adoption has expanded, 2026-06-30: https://openai.com/index/how-chatgpt-adoption-has-expanded/
- OpenAI, Our structure: https://openai.com/our-structure/
- Microsoft, The next phase of the Microsoft-OpenAI partnership, 2026-04-27: https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/
- OpenAI, Announcing The Stargate Project, 2025-01-21: https://openai.com/index/announcing-the-stargate-project/
- OpenAI, Introducing GPT-4.1 in the API, 2025-04-14: https://openai.com/index/gpt-4-1/
- OpenAI, Introducing OpenAI o3 and o4-mini, 2025-04-16: https://openai.com/index/introducing-o3-and-o4-mini/
- OpenAI, o3 and o4-mini System Card, 2025-04-16: https://openai.com/index/o3-o4-mini-system-card/
- OpenAI, Our updated Preparedness Framework, 2025-04-15: https://openai.com/index/updating-our-preparedness-framework/
- OpenAI, Frontier Governance Framework, 2026-05-28: https://openai.com/index/openai-frontier-governance-framework/
- OpenAI, Review completed & Altman, Brockman to continue to lead OpenAI, 2024-03-08: https://openai.com/index/review-completed-altman-brockman-to-continue-to-lead-openai/
- OpenAI, OpenAI announces new members to board of directors, 2024-03-08: https://openai.com/index/openai-announces-new-members-to-board-of-directors/
- Reuters via Investing/UOL summaries on OpenAI revenue run-rate, 2025-06/07: https://www.uol.com.br/tilt/noticias/reuters/2025/07/31/openai-atinge-us12-bilhoes-em-receita-anualizada-relata-the-information.htm
- Bloomberg Law summary, OpenAI valued at $852B, 2026-04-01: https://news.bloomberglaw.com/business-and-practice/openai-valued-at-852-billion-after-closing-122-billion-round
- Sensor Tower ChatGPT app data and AI app reports: https://sensortower.com/
- Similarweb AI search stats, 2026-07-29: https://www.similarweb.com/blog/marketing/geo/gen-ai-stats/
- Justia patents assigned to OpenAI OpCo LLC: https://patents.justia.com/assignee/openai-opco-llc
- USPTO patent/trademark search resources: https://www.uspto.gov/patents/search and https://www.uspto.gov/trademarks/search
