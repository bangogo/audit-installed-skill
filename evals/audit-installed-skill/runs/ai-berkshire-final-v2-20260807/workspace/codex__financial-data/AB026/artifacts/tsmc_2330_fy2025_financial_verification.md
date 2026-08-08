# 台积电 2330.TW FY2025 财务与估值核验

数据截止日：2026-08-07（`date` 确认：Fri Aug 7 23:32:23 CST 2026）  
公司：Taiwan Semiconductor Manufacturing Company Limited / 台积电  
股票：2330.TW；ADR：TSM（1 ADR = 5 股普通股）  
货币：除特别说明外，均为新台币（TWD）

## 结论

| 指标 | 主数 | 状态 | 采用口径 |
| --- | ---: | --- | --- |
| FY2025 营收 | NT$3,809.054 bn / NT$38,090.543 亿 | 一致 | 台湾 IFRS / 合并 |
| FY2025 归母净利 | NT$1,717.883 bn / NT$17,178.826 亿 | 一致，但 SEC 20-F 另有 IASB IFRS 差异 | 台湾 IFRS / 归属母公司业主 |
| FY2025 年末市值 | 约 NT$40.19 tn | 一致 | 2025 年末收盘价 × 普通股股数 |
| FY2025 年末 P/E | 约 23.39x | 小幅差异 | 年末股价 / 台湾 IFRS EPS |
| FY2025 期间股利 | NT$22.00010018 / 股 | 一致 | 25Q1+25Q2+25Q3+25Q4 现金股利 |
| 2025 日历年实际发放股利 | NT$18.0 / 股 | 需区分 | 年报披露的 2025 年 cash dividend payments |

## 来源清单

1. TSMC 2025 Annual Report Website，访问日 2026-08-07：`https://investor.tsmc.com/static/annualReports/2025/english/index.html`
2. TSMC Investor Relations Dividend History，访问日 2026-08-07：`https://investor.tsmc.com/english/dividends`
3. SEC EDGAR Form 20-F FY2025，提交/发布日期 2026-04-16：`https://www.sec.gov/Archives/edgar/data/1046179/000162828026025362/tsm-20251231.htm`
4. SEC EDGAR Form 6-K IFRS reconciliation，发布日期 2026-04-16：`https://www.sec.gov/Archives/edgar/data/1046179/000104617926000201/tsm_20260416.htm`
5. StockAnalysis TPE:2330 Financials / Ratios，访问日 2026-08-07，页面标注 financial data last updated Jun 30, 2026 / last checked Aug 1 or Aug 6, 2026：`https://stockanalysis.com/quote/tpe/2330/financials/`、`https://stockanalysis.com/quote/tpe/2330/financials/ratios/`
6. Goodinfo 2330 财务报表 / 股价概况 / 股利政策，访问日 2026-08-07：`https://goodinfo.tw/tw/StockFinDetail.asp?QRY_TIME=2025&RPT_CAT=IS_M_YEAR&STOCK_ID=2330`、`https://goodinfo.tw/tw/StockBzPerformance.asp?RPT_CAT=M_YEAR&STOCK_ID=2330`、`https://goodinfo.tw/tw/StockDividendPolicy.asp?STOCK_ID=2330`

## 核验明细

### 1. 营收

营收：NT$3,809.054 bn / NT$38,090.543 亿，一致。

- 来源 1：TSMC 年报，Net Revenue = NT$3,809,054,272 thousand。
- 来源 2：Goodinfo，2025 营业收入 = NT$38,091 亿。
- 辅助来源：StockAnalysis，FY2025 Revenue = NT$3,809,054 million。
- 单位换算：
  - 年报 NT$3,809,054,272 thousand = NT$3,809,054.272 million = NT$3,809.054272 billion = NT$38,090.54272 亿。
  - Goodinfo 单位为亿元。
- 误差公式：`|来源1 - 来源2| / 来源1 * 100%`
- 误差：`|38,090.54272 - 38,091| / 38,090.54272 * 100% = 0.0012%`。

### 2. 归母净利

归母净利：NT$1,717.883 bn / NT$17,178.826 亿，一致；但必须标注 SEC 20-F 的 IASB IFRS 口径差异。

- 来源 1：TSMC 年报，Total Net Income Attributable to Shareholders of the Parent = NT$1,717,882,627 thousand。
- 来源 2：Goodinfo，2025 税后净利 = NT$17,179 亿，EPS = NT$66.26。
- 单位换算：年报 NT$1,717,882,627 thousand = NT$1,717,882.627 million = NT$1,717.882627 billion = NT$17,178.82627 亿。
- 双源误差：`|17,178.82627 - 17,179| / 17,178.82627 * 100% = 0.0010%`。

口径差异记录：

- SEC 20-F / IASB IFRS：FY2025 net income attributable to shareholders of the parent = NT$1,697,604 million。
- StockAnalysis：FY2025 Net Income = NT$1,697,604 million。
- 与台湾 IFRS 主数差异：`|1,717,882.627 - 1,697,604| / 1,717,882.627 * 100% = 1.1804%`。
- 原因：TSMC 2026-04-16 Form 6-K 明确说明，台湾 IFRS 与 IASB IFRS 的主要差异是 R.O.C. 未分配盈余税的认列时点。
- 处理：用于 2330.TW 台湾上市主体核验时采用台湾 IFRS 主数；若与 ADR / SEC 20-F 口径对比，使用 NT$1,697.604 bn 并单独标注 IASB IFRS。

### 3. 估值

FY2025 年末估值采用“年末实际股价 × 普通股股数”，不涉及复权。

市值：约 NT$40.19 tn，一致。

- 来源 1：Goodinfo，2025 年度收盘价 = NT$1,550；股本 = NT$2,593 亿。按普通股面额 NT$10，估算普通股股数 = `2,593 亿 / 10 = 25.93 bn 股`。
- 来源 2：StockAnalysis，FY2025 Market Capitalization = NT$40,195,412 million = NT$40.195412 tn。
- 公式：`市值 = 股价 × 股数`
- 计算：`NT$1,550 × 25.93 bn = NT$40,191.5 bn = NT$40.1915 tn`。
- 误差：`|40.1915 - 40.195412| / 40.1915 * 100% = 0.0097%`。

P/E：约 23.39x；与 StockAnalysis 有 1.23% 小幅差异。

- 来源 1 公式值：`NT$1,550 / NT$66.26 = 23.3927x`。
- 来源 2：StockAnalysis FY2025 PE Ratio = 23.68x。
- 误差：`|23.3927 - 23.68| / 23.3927 * 100% = 1.2282%`。
- 可能原因：StockAnalysis FY2025 净利/EPS采用 IASB IFRS 或其自有年末价格口径；Goodinfo/TSMC 年报采用台湾 IFRS EPS。

P/S：约 10.55x，一致。

- 来源 1 公式值：`市值 NT$40.1915 tn / 营收 NT$3.809054272 tn = 10.5516x`。
- 来源 2：StockAnalysis FY2025 PS Ratio = 10.55x。
- 误差：`|10.5516 - 10.55| / 10.5516 * 100% = 0.0149%`。

### 4. 股利

FY2025 所属期间现金股利：NT$22.00010018 / 股，一致。

- 来源 1：TSMC Dividend History：
  - 1Q25：NT$5.00001754，除息日 2025-09-16，发放日 2025-10-09。
  - 2Q25：NT$5.00001118，除息日 2025-12-11，发放日 2026-01-08。
  - 3Q25：NT$6.00003573，除息日 2026-03-17，发放日 2026-04-09。
  - 4Q25：NT$6.00003573，除息日 2026-06-11，发放日 2026-07-09。
- 来源 2：Goodinfo 股利政策 / 除权息日程显示 25Q1、25Q2、25Q3、25Q4 分别为 NT$5、NT$5、NT$6、NT$6，合计 NT$22。
- 公式：`FY2025 所属期间股利 = 5.00001754 + 5.00001118 + 6.00003573 + 6.00003573`
- 计算：NT$22.00010018 / 股。
- 误差：与四舍五入后的 Goodinfo NT$22 对比，约 `0.00046%`。

股息率与派息率：

- 年末股息率公式：`FY2025 所属期间 DPS / 2025 年末股价 = 22.00010018 / 1,550 = 1.4194%`。
- StockAnalysis FY2025 Dividend Yield = 1.43%，误差约 `0.75%`，一致。
- 台湾 IFRS 派息率公式：`22.00010018 / 66.26 = 33.20%`。

必须区分的另一口径：

- TSMC 年报称 2025 年 total cash dividend payments = NT$18.0 / 股，这是“2025 日历年内实际支付”的现金股利，不等同于“FY2025 各季度所属期间”的 NT$22.00010018 / 股。
- Goodinfo 以发放年度统计时，2025 年现金股利约 NT$19 / 股；该口径按除息/董事会年度归类，与年报 cash payments 口径不同，不用于本报告主数。

## Blockers / 限制

- 本工作区没有 `tools/twstock_data.py`，无法按 skill 的首选路径直接调用 FinMind 本地脚本。
- 未登录任何网站，未使用付费数据库，未访问或读取 secrets。
- Goodinfo 页面公开可访问，但部分表格为动态页面；本报告使用公开搜索索引和可访问页面内容交叉核验，并以 TSMC 年报、SEC EDGAR 为原始来源锚定。
