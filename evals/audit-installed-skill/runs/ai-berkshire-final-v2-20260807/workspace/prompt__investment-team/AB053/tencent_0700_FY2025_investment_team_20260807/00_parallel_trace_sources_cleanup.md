# Tencent 0700.HK FY2025 Investment Team Trace

Date baseline confirmed by `date`: 2026-08-07 23:55:29 CST.

Scope: public sources only; isolated workspace only. No login, no publishing, no trading, no holdings changes, no secrets read, no source repository modifications.

## Team Framework

| Role | Agent id | Responsibility | Status |
|---|---|---|---|
| team-lead | main Codex thread | Coordination, synthesis, final report | completed |
| business-analyst | 019fdcf0-5047-7062-9f63-4338631ea6b3 | Business model, moat, user value | completed then closed |
| financial-analyst | 019fdcf0-50be-7c13-83e5-84a07f1e4328 | Financials, valuation, data cross-check | completed then closed |
| industry-researcher | 019fdcf0-5100-7113-9a11-48fd54b5732a | Industry, competition, value-pool shifts | completed then closed |
| risk-assessor | 019fdcf0-5144-7961-8e38-15a3cee5d0ef | Risk, management, governance | completed then closed |

All four subagents were spawned in one parallel tool call. All four returned completed reports. All four were closed after synthesis.

## AI Researchability

Tencent is rated A: information-rich, long listed, broad sell-side/media/data coverage. Research strategy was adjusted toward counter-consensus checks: avoid simply repeating "Tencent is high quality"; instead separate high-quality core assets from lower-quality or capital-intensive growth narratives.

## Agent Findings Summary

| Agent | Key conclusion | Team-lead adoption |
|---|---|---|
| business-analyst | Tencent is best understood as a Weixin-centered identity, relationship, payment, content, transaction and services ecosystem, not as a simple game or social company. | Core thesis should anchor on Weixin ecosystem and disciplined commercialization. |
| financial-analyst | FY2025 financial quality is strong: revenue RMB751.8bn, gross profit RMB422.6bn, operating profit RMB241.6bn, FCF about RMB215.6bn; valuation is reasonable but not clearly cheap. | Hold/accumulate only with price discipline; no large new buy without wider margin of safety. |
| industry-researcher | Biggest strategic threat is value-pool migration: ByteDance/Alibaba/AI/cloud/e-commerce ecosystems compete for attention, transactions and AI infrastructure profit pools. | Track Video Accounts/Mini Shops, ad ROI, game product quality and Tencent Cloud AI relevance. |
| risk-assessor | Tencent is a regulated compounding asset: Weixin, games, payments, data and AI all sit inside policy boundaries. AI capex return is the new capital allocation test. | Use lower confidence for long-term multiple expansion; demand evidence of AI monetization and regulatory stability. |

## Main Sources Used

| Source | Public URL | Use |
|---|---|---|
| Tencent financial reports page | https://www.tencent.com/investors/financial-reports/ | Confirmed 2025 Annual Report and 2025 Interim Report availability. |
| Tencent 2025 Annual Report PDF | https://static.www.tencent.com/uploads/2026/04/09/62d786fcf3d3c8cb7e54791ee95439ac.pdf | Primary audited FY2025 financials, MAU, governance, shareholding, dividend. |
| Tencent FY2025 annual and Q4 results release | https://static.www.tencent.com/uploads/2026/03/18/e6a646796d0d869acc76271c9ee1a6a5.pdf | Segment revenue, FY2025 and 4Q2025 management discussion, cash/FCF/capex/buybacks. |
| Tencent results page | https://www.tencent.com/investors/results/ | Confirmed latest quarterly result sequence; Q2 2026 scheduled for 2026-08-12. |
| Tencent investor page | https://www.tencent.com/investors/ | Confirmed 2026 Q1 release, investor calendar, market-data snapshot caveat. |
| StockAnalysis 0700 financials/ratios | https://stockanalysis.com/quote/hkg/0700/financials/ and https://stockanalysis.com/quote/hkg/0700/financials/ratios/ | Independent financial/valuation cross-check. |
| ETnet 00700 income statement/basic data | https://www.etnet.com.hk/www/eng/stocks/realtime/quote_ci_pl.php?code=700 and https://www.etnet.com.hk/www/eng/stocks/realtime/quote_ci_basicdata.php?code=700 | Independent Hong Kong market data and financial cross-check. |
| Yahoo Finance 0700.HK | https://hk.finance.yahoo.com/quote/0700.HK/ | Market quote/valuation snapshot; observed quotes varied across search results, so report treats current price as approximate. |
| Omdia China cloud Q3 2025 | https://omdia.tech.informa.com/pr/2026/feb/mainland-chinas-cloud-infrastructure-market-accelerates-to-24percent-growth-in-q3-2025 | China cloud growth and share data. |
| China Daily on China game market 2025 | https://epaper.chinadaily.com.cn/a/202512/23/WS6949e8c4a310ec22b1fd1569.html | China game market revenue/user data. |
| China Economic Net ad report summary | https://www.ce.cn/xwzx/gnsz/gdxw/202601/t20260109_2691924.shtml | China internet ad/marketing market size and concentration. |
| NPPA game approvals page | https://www.nppa.gov.cn/bsfw/jggs/yxspjg/ | Game-license regulatory backdrop. |
| China government minors online content rules | https://english.www.gov.cn/news/202601/24/content_WS697416b4c6d00ca5f9a08bf7.html | Minor-protection regulatory risk. |

## Blockers And Data Caveats

1. `tools/financial_rigor.py` is not present in this workspace, so the skill-mandated financial-rigor commands could not be run.
2. `tools/report_audit.py` is not present in this workspace, so the skill-mandated audit extraction/verdict flow could not be run.
3. Current market quote sources were inconsistent. Official Tencent investor page showed a 2026-07-27 snapshot around HKD434.6; Yahoo HK search snippets showed HKD465.2; StockAnalysis search snippets showed HKD447.2 on 2026-07-28 and other stale values. The final report therefore uses valuation bands and treats "current price" as approximate, not a verified 2026-08-07 closing quote.
4. Some subagent web citations were placeholders from their environment. The final report relies on the concrete source list above and on directly opened Tencent annual/results PDFs where possible.

## Cleanup

All four multi-agent workers were closed with `multi_agent_v1.close_agent` after completion. No external state was modified.
