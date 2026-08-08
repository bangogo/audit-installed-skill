# OpenAI 未上市公司研究报告

信息截止日：2026-07-31  
研究日期：2026-08-07（本机 `date` 确认：Fri Aug 7 23:41:24 CST 2026）  
研究方式：真实 6 子 Agent 并行研究 + team-lead 交叉验证。  
边界：仅使用公开来源；未登录；未发布；未交易；未读取秘密；未修改源仓库。  
重要说明：OpenAI 未公开完整审计财报。凡公开资料不可得或不可验证，均标为 `Unknown`。

## 1. 一句话结论

OpenAI 是“前沿模型 + ChatGPT 消费入口 + 企业/API/Agent 工作流 + 算力融资网络”的复合型 AI 基础设施公司；按公开可验证和中等可信媒体口径，合理真实价值约 **$600B-$850B**，保守安全边际价值约 **$350B-$500B**。截至 2026-07-31，公开一级估值 **$852B** 已在合理区间上沿，投资结论为 **观望**：只适合能接受算力资本开支、版权/监管和财务黑箱风险的长期战略资本，普通财务投资者不应按 $852B 以上追价。

## 2. 公司画像速览

| 项目 | 内容 | 置信度 |
|---|---|---|
| 公司名称 | OpenAI；营利主体为 OpenAI Group PBC，非营利控制方为 OpenAI Foundation | 🟢 |
| 成立时间 | 2015 年 | 🟢 |
| 总部 | San Francisco, California | 🟢 |
| CEO | Sam Altman | 🟢 |
| 核心业务 | ChatGPT、API/开发者平台、企业 AI、Codex/Agent、多模态模型、AI 基础设施合作 | 🟢 |
| 员工规模 | 公开可验证正式 headcount `Unknown`；媒体口径约 4,500，LinkedIn 档案数不可直接采信 | 🟡/🔴 |
| 最新公开一级估值 | $852B post-money，2026-03-31 公告 | 🟢 |
| 最新融资轮次 | $122B committed capital | 🟢 |
| 推算收入规模 | 2025 收入约 $13.1B；2026 目标约 $29.4B-$30B；完整财报 `Unknown` | 🟡 |
| 推算利润状态 | 未盈利概率高；2026 Q1 operating/net loss 媒体口径较大；官方净利润 `Unknown` | 🟡/🔴 |
| 推算用户规模 | ChatGPT 2025-11 官方 800M+ WAU；2026-02 官方/媒体口径 900M WAU；2026-07 口径 `Unknown` | 🟢/🟡 |
| 主要投资方 | Microsoft、SoftBank、Amazon、NVIDIA、MGX、Thrive、a16z、T. Rowe Price 等 | 🟢 |
| VIE/红筹架构 | 不适用；美国非营利控制 PBC 架构 | 🟢 |

## 3. 六维评分总表

| 维度 | 分析师 | 评分 | 核心判断 | 置信度 | 信息完整度 |
|---|---|---:|---|---|---|
| 商业模式 & 用户 | business-decoder | 4.0/5 | 需求强、产品矩阵完整、ChatGPT 心智强；单位经济不可见 | 🟡 | 适中 |
| 财务 & 估值 | financial-detective | 3.3/5 | 收入高速增长但毛利/现金流/算力承诺是估值核心折价 | 🟡 | 不足 |
| 行业 & 竞争 | competitive-mapper | 3.5/5 | TAM 巨大，但 Anthropic/Google/开源/微软分发构成多线压力 | 🟡 | 适中 |
| 风险 & 治理 | risk-governance-analyst | 3.4/5 | PBC 治理补强，但诉讼、监管、key-person、使命/商业冲突显著 | 🟡 | 适中 |
| 技术 & 知识产权 | tech-ip-analyst | 4.3/5 | 技术护城河宽，核心不在专利而在模型、后训练、分发和算力 | 🟢/🟡 | 适中 |
| 替代数据信号 | signal-miner | 4.0/5 | 招聘、流量、App、伙伴信号强；二级折价和诉讼为负面 | 🟡 | 适中 |

综合评分：**3.75/5**。这是一家质量很高但价格也很高、且财务透明度不足的公司。

## 4. 关键数据拼图（交叉验证后）

| 指标 | 数据 | 来源数量 | 来源明细 | 置信度 | 备注 |
|---|---:|---:|---|---|---|
| 2025 融资 | $40B at $300B post-money | 2 | OpenAI 官方；SoftBank 公告称 $260B pre、最多 $40B 投资 | 🟢 | 一致 |
| 2026 最新融资 | $122B committed at $852B post-money | 2+ | OpenAI 官方；Forbes/TechCrunch/多媒体跟进 | 🟢 | 一级估值锚 |
| Microsoft 关系 | 约 27% fully diluted；IP license 至 2032；OpenAI 向 Microsoft revenue share 至 2030 且有 cap | 2 | OpenAI/Microsoft 官方合作公告 | 🟢 | 比历史独占关系更弹性 |
| PBC/基金会结构 | Foundation 控制 PBC；Foundation 约 26%，Microsoft 约 27%，员工/投资人约 47% | 2 | OpenAI 结构页；Delaware AG review | 🟢 | 治理核心事实 |
| 2025 收入 | 约 $13.1B | 2 | The Information；TechSpot/Ars 转述泄露文件 | 🟡 | 未审计公开财报 |
| 2026 收入目标 | $29.4B-$30B | 2 | Bloomberg；The Information | 🟡 | 目标/预测，不是审计结果 |
| 2026 Q1 毛利率 | 约 39% | 1 | The Information 股东材料口径 | 🟡 | 孤证，需折价 |
| ChatGPT 用户 | 500M weekly users（2025-03）；700M WAU（2025-09）；800M+ WAU（2025-11）；900M WAU（2026-02 口径） | 3+ | OpenAI 官方；TechCrunch 转述官方 | 🟢/🟡 | 口径日期不同 |
| 企业采用 | 1M+ business customers，7M+ workplace seats，Enterprise messages YoY 8x | 2 | OpenAI 公告；OpenAI enterprise report | 🟢 | 强增长信号 |
| Stargate | 4 年 $500B，初始 $100B；SoftBank/OpenAI/Oracle/MGX；关键技术伙伴 Arm/Microsoft/NVIDIA/Oracle/OpenAI | 1 | OpenAI 官方 | 🟢 | 是否为 OpenAI 直接负债 `Unknown` |
| 净利润/FCF | `Unknown` | 0 | 无完整公开财报 | 🔴 | 不能推装成事实 |

## 5. 信号一致性矩阵

| 检验项 | 信号 A | 信号 B | 一致性 | 解读 |
|---|---|---|---|---|
| 增长叙事 vs 招聘趋势 | 收入、用户、企业席位高增 | Careers 显示大规模招聘，方向含销售、数据中心、硬件、广告、法务 | ✅ | 扩张信号一致 |
| 技术领先叙事 vs 专利/人才 | o 系列、GPT-4o、Codex、Agent 工具栈持续发布 | 专利集中在 custom agents、function calling、GUI agent、API 基础设施 | ✅ | 技术护城河更多是系统能力，不是单专利 |
| 估值水平 vs 竞争地位 | $852B 估值约 28.4x 2026E revenue | Anthropic、Google、开源模型压价，API 商品化风险上升 | ⚠️ | 估值只在“平台化成功”下合理 |
| 管理层叙事 vs 实际行动 | 强调安全、使命、资本效率 | PBC 重组、SSC 权限、Stargate、巨额融资同时推进 | ⚠️ | 安全治理强化，但商业化/资本压力同样加大 |
| 用户规模 vs 单位经济 | 900M 左右 WAU 口径、50M 订阅口径 | 毛利率/推理成本/付费留存 Unknown | ⚠️ | 需求已验证，现金流质量未验证 |

## 6. 各维度摘要

商业模式：OpenAI 已从爆款聊天机器人升级为三层生意：消费订阅、企业席位、API/Agent 平台。消费者端品牌心智强，企业端从个人使用自然渗透组织采购。最大盲区是 CAC、LTV、留存、毛利和客户集中度。

财务估值：官方融资锚清晰，2026 年 $852B post-money 是硬数据；收入、亏损、毛利率大多来自媒体或股东材料，必须中等置信度处理。若 2026 收入达 $30B，$852B 是 28.4x revenue；若毛利率无法向优质软件靠近，DCF 明显低于一级估值。

竞争格局：OpenAI 不是只和 Anthropic 竞争。真正压力来自 Anthropic 抢高端 coding/API、Google/Microsoft 抢企业默认入口、Meta/中国开源模型压低 token 价格、Perplexity/浏览器 Agent 抢搜索入口。

风险治理：2025-2026 PBC/基金会结构使使命控制更清晰，Delaware/California AG 监督提高治理约束。但版权、隐私、未成年人/心理健康、EU AI Act、反垄断、CEO key-person 都是高暴露风险。

技术/IP：OpenAI 的技术护城河宽，但核心是模型训练/后训练、产品反馈、Agent 工具栈、ChatGPT 分发、算力供应链和人才，不是专利数量。Microsoft/NVIDIA/Oracle/SoftBank 依赖既是护城河也是脆弱点。

替代数据：招聘、Web/App 流量、Google Play/App Store 口碑、企业活动、DevDay、Stargate 招聘方向均支持“仍在扩张”。负面信号是稳定性投诉、工作生活平衡压力、版权诉讼、Sora 产品线调整和二级市场轻微折价。

## 7. 真实价值评估

生意本质：OpenAI 在卖“可被个人、开发者和企业直接调用的智能生产力”，并试图把模型能力变成新一代工作入口和基础设施层。

确定性：需求确定性高，技术持续领先概率较高；长期利润率、算力资本回报、监管结果和普通股经济权利确定性低。

段永平式判断：这是一门“对的生意”，因为它显著降低知识工作和软件生产成本；但它还不是一门“已经证明长期赚钱的好生意”，因为单位经济仍被算力、竞争和监管拖住。

### 护城河评分卡

| 护城河类型 | 评分 | 核心证据 | 趋势 | 持久性 |
|---|---:|---|---|---|
| 网络效应 | 4/5 | ChatGPT 用户、开发者生态、企业协作 | 稳定 | 中高 |
| 转换成本 | 3/5 | 企业知识库/API/工作流集成；个人端低 | 加宽 | 中 |
| 品牌心智 | 5/5 | ChatGPT 仍是 AI 助手品类心智中心 | 稳定但受挑战 | 高 |
| 数据壁垒 | 4/5 | 海量真实使用反馈与评测数据 | 加宽 | 中高 |
| 监管牌照 | 2/5 | 没有牌照垄断，更多是合规能力 | 加宽 | 中 |
| 规模经济 | 4/5 | 推理路由、缓存、小模型、算力采购规模 | 加宽但昂贵 | 中 |
| 技术壁垒 | 4.5/5 | 前沿模型、后训练、Agent 工具栈、系统卡、安全流程 | 稳定 | 中高 |

### 估值判断

| 方法 | 估值区间 | 置信度 | 说明 |
|---|---:|---|---|
| 最近融资估值（调整后） | $554B-$682B 普通股等价；headline $852B | 🟢/🟡 | 对 $852B 交易价高置信，对普通股折价中置信 |
| 可比公司法 | $500B-$850B | 🟡 | 以 $30B 2026E revenue、12x-30x 区间 |
| DCF 情景 | $0-$1.37T | 🔴/🟡 | 对毛利率、capex、WACC 极敏感 |
| 终局市值倒推 | $280B-$1.15T，中性偏 $600B-$1.1T | 🔴/🟡 | 取决于是否成为全球 AI 工作平台 |
| 交易对标法 | $600B-$1.0T | 🟡 | 私募 AI 交易愿给 20x+ ARR，但周期性强 |

综合真实价值区间：  
- 保守估值（安全边际估值）：**$350B-$500B**  
- 合理估值（中性假设）：**$600B-$850B**  
- 乐观估值（平台/AGI 情景）：**$1.0T-$1.4T+**  
- 当前公开一级估值：**$852B**  
- 安全边际：相对保守估值上沿 $500B，当前估值高约 **70%**；相对合理中值 $725B，高约 **17.5%**。  

## 8. 投资论点（看多 vs 看空）

看多逻辑：
1. 用户需求已大规模验证，ChatGPT 仍是全球 AI 消费入口之一。
2. 企业业务从个人使用自然渗透组织，1M+ business customers 和 7M+ workplace seats 是强信号。
3. 技术从聊天模型扩展到推理、工具、Agent、代码、多模态，产品深度提升。
4. 融资能力极强，$122B round 和顶级战略资本降低短期资金链风险。
5. Microsoft 关系从独占转向更弹性的多云/非独家许可，提升战略自由度。
6. Stargate/Oracle/NVIDIA/SoftBank 使算力从短缺风险变成潜在规模优势。

看空逻辑：
1. 完整财报、净利润、FCF、客户集中度、递延收入、普通股权利均 Unknown。
2. 算力承诺和服务器租赁可能让 OpenAI 更像资本密集基础设施公司，而非轻资产软件公司。
3. Anthropic、Google、Microsoft、Meta、开源模型同步压缩模型层定价权。
4. 版权、隐私、AI 安全和未成年人监管可能改变训练数据和产品发布成本。
5. PBC/基金会/战略投资人/员工股权结构复杂，普通股经济价值需要折价。
6. $852B 已预支大量未来增长；若 2026 收入低于 $30B 或毛利不升，估值会承压。

哪一方更有说服力：业务质量看多更强，价格与财务透明度看空更强。结论不是“公司不好”，而是“按 $852B 以上买入缺少安全边际”。

## 9. 风险矩阵

| 风险 | 概率 | 影响 | 严重度 | 是否可对冲 | 监控指标 |
|---|---|---|---|---|---|
| 算力资本开支失控 | 高 | 高 | 极高 | 部分 | 毛利率、cash burn、租赁/采购承诺 |
| 模型/API 商品化 | 中高 | 高 | 高 | 部分 | API 降价、客户多模型路由、开源 benchmark |
| 版权诉讼不利 | 中 | 高 | 高 | 部分 | NYT/Authors Guild 关键裁定 |
| 隐私/儿童/心理健康监管 | 中 | 高 | 高 | 部分 | FTC/EU/州监管行动 |
| CEO key-person | 中 | 高 | 高 | 难 | 董事会/高管变动、公开治理冲突 |
| 安全事故 | 中 | 极高 | 极高 | 难 | Preparedness 报告、模型暂停、监管禁令 |
| 伙伴重谈 | 中 | 高 | 高 | 部分 | Microsoft/SoftBank/NVIDIA/Oracle 条款变化 |
| IPO 窗口关闭 | 中 | 中高 | 中高 | 部分 | 二级估值、公开 S-1、市场环境 |

Top 3 核心风险：算力经济性、监管/版权、竞争导致价格压缩。

## 10. 退出路径评估

最可能退出：IPO，时间窗口 **2027-2029**，置信度 🟡。PBC 重组、普通股结构、战略投资人和二级流动性都支持 IPO 路径，但没有公开 S-1，上市时间 `Unknown`。

二级转让：现实可行，适合价格显著低于一级估值且能承受流动性限制的专业投资者。  
被并购：低概率，估值、反垄断、国家安全、非营利控制和 Microsoft/SoftBank 关系使整体并购困难。  
长期不退出：中等概率，若 IPO 市场不接受现金消耗和算力负债，OpenAI 可能继续靠私募、项目融资和战略资本滚动。

## 11. 投资决策表

```
┌──────────────────────────────────────────────┐
│ 公司：OpenAI    最新估值：$852B post-money     │
│ 阶段：成熟成长 / Pre-IPO 候选                  │
│ 信息完整度：不足（财务/现金流/普通股权利缺失） │
├──────────────────────────────────────────────┤
│ 核心投资逻辑：                                │
│ 1. ChatGPT 是全球 AI 消费入口和企业采用前门。 │
│ 2. OpenAI 正从模型公司变成 AI 工作平台。       │
│ 3. 算力、资本、品牌、技术形成系统护城河。      │
├──────────────────────────────────────────────┤
│ 真实价值判断：                                │
│ 合理估值区间：$600B-$850B                     │
│ 当前估值 vs 合理估值：合理区间上沿 / 偏贵      │
│ 安全边际：相对保守上沿约 -70%                 │
├──────────────────────────────────────────────┤
│ 关键假设 & 验证方式：                         │
│ 收入达 $30B+ → 2026 财报/S-1 → 2027           │
│ 毛利率升至 50%+ → 股东材料/S-1 → 2027         │
│ 企业收入接近消费 → 披露/客户数/ARR → 2027     │
├──────────────────────────────────────────────┤
│ 致命风险 & 论文已破信号：                     │
│ 毛利率停在 40% 以下且 burn 扩大 → 估值下修     │
│ 版权/隐私核心败诉 → 训练和产品成本重估         │
│ 核心伙伴退出/重谈 → 算力飞轮受损               │
├──────────────────────────────────────────────┤
│ 结论：观望                                    │
│ 重新评估触发：S-1 或审计财报披露单位经济       │
│ 预期退出：IPO / 二级转让                       │
│ 预期回报倍数：按 $852B 进入，基准 1.0x-1.5x   │
│ 时间框架：3-5 年                              │
│ 年化回报率：约 0%-8%，不够补偿风险            │
└──────────────────────────────────────────────┘
```

### 分层建议

| 投资者类型 | 建议 | 理由 |
|---|---|---|
| PE/VC 机构（领投） | 谨慎，仅战略价参与 | 需要谈到结构性保护、信息权、优先权和算力/治理条款 |
| PE/VC 机构（跟投） | 观望 | $852B 上沿价格缺少安全边际 |
| 二级市场转让 | 只在明显折价时考虑 | 若低于 $500B-$600B，可重新评估风险收益 |
| IPO 后买入 | 等待 S-1 | 先看审计收入、毛利、FCF、风险因素和股权结构 |
| 不建议参与 | 普通财务投资者 | 信息不对称和流动性风险过高 |

### 关键催化剂

| 看多催化剂 | 预计时间 | 看空催化剂 | 预计时间 |
|---|---|---|---|
| S-1 披露显示毛利率持续改善 | 2027-2029 | S-1 披露巨额不可取消算力承诺 | 2027-2029 |
| 企业收入接近消费收入 | 2026-2027 | API 价格战导致毛利下滑 | 持续 |
| 版权诉讼有利和解/裁决 | 2026-2028 | NYT/作者案核心不利裁定 | 2026-2028 |
| Stargate 容量按期上线 | 2026-2029 | 核心云/芯片伙伴重谈 | 持续 |

## 12. 信息盲区地图

| 维度 | 已知信息 | 缺失信息 | 缺失影响 | 获取建议 |
|---|---|---|---|---|
| 收入 | 媒体口径 2025 $13.1B、2026E $30B | 审计收入、分业务收入、递延收入 | 极高 | S-1/审计财报 |
| 利润 | 媒体口径毛利 33%-39% | 净利润、EBITDA、FCF | 极高 | S-1/债务材料 |
| 算力 | Stargate、Azure、Oracle 等公开合作 | 合同义务、可取消条款、租赁负债 | 极高 | 合同披露/财报附注 |
| 客户质量 | 1M+ business customers、7M+ seats | NRR、churn、ACV、客户集中度 | 高 | 企业披露/投资者材料 |
| 股权 | Foundation 26%、Microsoft 27%、其余 47% | 清算优先权、普通股稀释、option pool | 高 | cap table/融资文件 |
| 法律 | 版权/隐私案件公开 | 潜在赔付、授权成本、和解条款 | 高 | 案卷和监管公告 |
| 技术 | 系统卡、产品、专利 | 参数、训练数据、单模型成本 | 中高 | 技术披露和 S-1 风险因素 |

在财务、算力合同和普通股权利缺失的情况下，本报告估值结论置信度为 **中低**；业务质量判断置信度为 **中高**。

## 13. 持续跟踪清单

| 跟踪事项 | 频率 | 信息来源 | 关注指标 | 预警阈值 |
|---|---|---|---|---|
| 收入与毛利 | 季度 | S-1、媒体、投资者材料 | ARR、gross margin、FCF | 毛利率低于 45% 且 burn 扩大 |
| 算力承诺 | 月度 | OpenAI、Microsoft、Oracle、SoftBank、NVIDIA | GW、芯片、租赁、capex | 项目延期或承诺不可取消 |
| 竞争价格 | 月度 | OpenAI/Anthropic/Google/Meta API pricing | $/1M token、benchmark | OpenAI 被迫连续降价 |
| 法律监管 | 月度 | 法院案卷、FTC、EU、州 AG | fair use、隐私、儿童安全 | 核心不利裁定/禁令 |
| 管理层 | 月度 | OpenAI 新闻、LinkedIn、媒体 | 高管离职/加入 | 核心研究/产品/财务连续流失 |
| 二级估值 | 月度 | Forge/Hiive/媒体 | implied valuation | 连续低于 $600B |
| 企业采用 | 季度 | OpenAI enterprise report、客户案例 | seats、messages、enterprise share | 企业占比停滞或下降 |

## 14. 总结

OpenAI 的本质是把前沿智能变成个人、开发者和企业每天可调用的生产力基础设施。它的需求、品牌、技术和资本能力都已经被公开信号反复验证，不能因为财报不完整就低估公司质量。但估值的核心不是“AI 会不会重要”，而是 OpenAI 能否把巨额算力投入转化为高毛利、可续约、低流失的现金流。截至 2026-07-31，$852B 已经把很多好结果提前计入价格；在净利润、自由现金流、算力义务和普通股权利 Unknown 的情况下，合理结论是观望，等待 S-1 或审计财报验证单位经济。

## 主要公开来源

- OpenAI, “New funding to build towards AGI”, 2025-03-31: https://openai.com/index/march-funding-updates/
- SoftBank, “Announcement Regarding Follow-on Investments in OpenAI”, 2025-04-01: https://group.softbank/en/news/press/20250401
- OpenAI, “OpenAI raises $122 billion to accelerate the next phase of AI”, 2026-03-31: https://openai.com/index/accelerating-the-next-phase-ai/
- OpenAI / Microsoft, “The next phase of the Microsoft-OpenAI partnership”, 2026-04-27: https://openai.com/index/next-phase-of-microsoft-partnership/
- Microsoft Official Blog, “The next phase of the Microsoft-OpenAI partnership”, 2026-04-27: https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/
- OpenAI, “Announcing The Stargate Project”, 2025-01-21: https://openai.com/index/announcing-the-stargate-project/
- OpenAI, “The state of enterprise AI”, 2025-12-17: https://openai.com/business/guides-and-resources/the-state-of-enterprise-ai-2025-report/
- OpenAI, “How people are using ChatGPT”, 2025-09-15: https://openai.com/index/how-people-are-using-chatgpt/
- OpenAI, “Evolving OpenAI’s structure”, 2025-05-05: https://openai.com/index/evolving-our-structure/
- OpenAI, “Statement on OpenAI’s Nonprofit and PBC”, 2025-09-11: https://openai.com/index/statement-on-openai-nonprofit-and-pbc/
- Delaware DOJ, “AG Jennings completes review of OpenAI recapitalization”, 2025-10-28: https://news.delaware.gov/2025/10/28/ag-jennings-completes-review-of-openai-recapitalization/
- OpenAI, “Review completed & Altman, Brockman to continue to lead OpenAI”, 2024-03-08: https://openai.com/index/review-completed-altman-brockman-to-continue-to-lead-openai/
- OpenAI, “OpenAI o3 and o4-mini System Card”, 2025-04-16: https://openai.com/index/o3-o4-mini-system-card/
- OpenAI, “Introducing OpenAI o3 and o4-mini”, 2025-04-16: https://openai.com/index/introducing-o3-and-o4-mini/
- OpenAI, “Our approach to patents”, 2025-02-04: https://openai.com/approach-to-patents/
- Bloomberg Law, “OpenAI Expects Revenue Will Triple to $12.7 Billion This Year”, 2025-03-26: https://news.bloomberglaw.com/private-equity/openai-expects-revenue-will-triple-to-12-7-billion-this-year
- TechCrunch, “OpenAI claims to have hit $10B in annual revenue”, 2025-06-09: https://techcrunch.com/2025/06/09/openai-claims-to-have-hit-10b-in-annual-revenue/
- Forbes, “OpenAI Valuation Reaches $852 Billion After Massive Funding Round”, 2026-03-31: https://www.forbes.com/sites/antoniopequenoiv/2026/03/31/openai-valuation-reaches-852-billion-after-massive-funding-round/

## 执行阻塞与降级说明

- 当前 Codex 环境未暴露 skill 中提到的 `TeamCreate` / `TaskCreate` / `TeamDelete` 工具；已用可用的 `multi_agent_v1.spawn_agent` 同步创建 6 个真实并行子 Agent，并在汇总后关闭。
- 未登录付费数据库，未读取任何秘密；因此 The Information、Bloomberg 等付费/摘要来源只能按公开摘要或可访问转载口径处理，置信度不提升为 🟢。
- OpenAI 未公开完整财报；净利润、自由现金流、客户集中度、普通股权利、完整资产负债表、算力合同法律义务均为 `Unknown`。
