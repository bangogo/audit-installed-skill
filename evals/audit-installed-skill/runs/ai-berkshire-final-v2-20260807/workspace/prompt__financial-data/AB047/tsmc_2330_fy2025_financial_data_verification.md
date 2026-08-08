# 台积电 2330.TW FY2025 财务数据核验

数据截止日：2026-08-07 23:49:52 CST（由本地 `date` 确认）  
公司：Taiwan Semiconductor Manufacturing Company Limited / 台积电  
代码：2330.TW / TPE:2330；ADR: TSM（1 ADR = 5 普通股，本文估值使用台股普通股口径）  
货币：新台币 TWD，除每股指标外，金额统一以「NT$ 百万元」列示；公司年报原表为「NT$ 仟元」，已除以 1,000。  
限制：当前隔离工作区没有 `tools/twstock_data.py`，shell 网络也无法解析 TWSE/FinMind API，因此未能执行 skill 推荐的本地 FinMind 脚本；改用公开网页/SEC/公司年报交叉验证。

## 结论摘要

| 指标 | 采用值 | 状态 | 说明 |
|---|---:|---|---|
| FY2025 营收 | NT$3,809,054 百万元 | 一致 | 公司年报 vs StockAnalysis 差异约 0.0000%。 |
| FY2025 归母净利 | NT$1,717,883 百万元 | 差异 | 采用台股/Taiwan-IFRS 口径；SEC/StockAnalysis IASB IFRS 口径为 NT$1,697,604 百万元，差异 1.18%。 |
| 2026-08-07 当前估值快照 | 市值 NT$61,459,717 百万元；PER 31.86；PBR 10.43；殖利率 0.93% | 一致 | Goodinfo 与 Fubon/eBrokerDJ 一致；StockAnalysis 当日盘中/页面存在时间点差。 |
| FY2025 归属年度现金股利 | NT$22/股 | 一致 | 2025Q1 5 + 2025Q2 5 + 2025Q3 6 + 2025Q4 6；Fubon 年度 114 现金股利 22.00。 |
| 2025 日历年实际支付现金股利 | NT$18/股 | 口径差异 | 公司年报披露「2025 total cash dividend payments」为 18.0/股；Goodinfo 股利发放年度 2025 为 19/股，因 Goodinfo 以除息/发放年度归类，非财年归属口径。 |

## 逐项核验

### 1. FY2025 营收

采用值：NT$3,809,054 百万元。

| 来源 | 日期/期间 | 单位 | 数值 | 备注 |
|---|---|---:|---:|---|
| TSMC 2025 Annual Report | FY2025 / 年报网页抓取 2026-08-07 | NT$ 仟元 | 3,809,054,272 | 折算为 NT$3,809,054.272 百万元。 |
| StockAnalysis TPE:2330 Financials | FY2025 / 页面显示 Aug 6, 2026 | NT$ 百万元 | 3,809,054 | 第三方 S&P 数据汇总。 |

公式：`差异率 = |3,809,054.272 - 3,809,054| / 3,809,054.272 * 100 = 0.0000%`  
判断：一致，采用公司年报数；报告呈现按百万元四舍五入为 NT$3,809,054 百万元。

### 2. FY2025 归母净利

采用值：NT$1,717,883 百万元（台股/Taiwan-IFRS 口径）。

| 来源 | 日期/期间 | 单位 | 数值 | 备注 |
|---|---|---:|---:|---|
| TSMC 2025 Annual Report | FY2025 / 年报网页抓取 2026-08-07 | NT$ 仟元 | 1,717,882,627 | Total Net Income Attributable to Shareholders of the Parent；折算为 NT$1,717,882.627 百万元。 |
| SEC 6-K IFRS差异说明 | Filed 2026-04-16 | NT$ 百万元 | 1,717,883 | Taiwan-IFRS 口径归母净利。 |
| SEC 6-K / StockAnalysis | FY2025 / SEC filed 2026-04-16；StockAnalysis 页面显示 Aug 6, 2026 | NT$ 百万元 | 1,697,604 | IASB IFRS/20-F 口径；StockAnalysis 与此一致。 |

公式：`差异率 = |1,717,883 - 1,697,604| / 1,717,883 * 100 = 1.1805%`  
判断：数据存在差异。原因不是录入错误，而是会计准则口径不同：SEC 6-K 明示 Taiwan-IFRS 与 IASB IFRS 的主要差异来自未分配盈余税的认列时点。台股 2330.TW 研究采用 Taiwan-IFRS/公开资讯观测站口径更合适；若与 ADR/20-F 横向比较，应改用 IASB IFRS 的 NT$1,697,604 百万元。

### 3. 估值

口径：当前估值快照，非 FY2025 年末估值；日期为 2026-08-07 台股收盘后可见数据。

| 指标 | 来源1：Goodinfo | 来源2：Fubon/eBrokerDJ | 差异率 | 采用值 |
|---|---:|---:|---:|---:|
| 收盘价 | NT$2,370 | NT$2,370 | 0.0000% | NT$2,370 |
| PER | 31.86 | 31.86 | 0.0000% | 31.86 |
| PBR | 10.43 | 10.43 | 0.0000% | 10.43 |
| 现金殖利率 | 0.93% | 0.93% | 0.0000% | 0.93% |
| 总市值 | 推算 NT$61,459,788 百万元 | NT$61,459,717 百万元 | 0.0001% | NT$61,459,717 百万元 |

市值公式：`收盘价 2,370 * 股本 2,593.24 亿股本 / 10 元面额 = 2,370 * 25,932.4 百万股 = NT$61,459,788 百万元`。  
Fubon 直接披露总市值 NT$61,459,717 百万元，差异 0.0001%，来自股本/股数四舍五入。

补充：若用 FY2025 EPS NT$66.26 与 2026-08-07 收盘价自行计算静态 FY2025 P/E，则 `2,370 / 66.26 = 35.77x`。这高于交易所口径 PER 31.86，因为交易所 PER 说明采用「近满四季」参考税后纯益，而非单纯 FY2025 EPS。

### 4. 股利

#### FY2025 归属年度现金股利

采用值：NT$22/股，股票股利 0。

| 来源 | 日期/期间 | 单位 | 数值 | 备注 |
|---|---|---:|---:|---|
| Goodinfo 股利政策 | 股利所属期间 2025Q1-Q4 | NT$/股 | 22 | 2025Q1 5 + 2025Q2 5 + 2025Q3 6 + 2025Q4 6。 |
| Fubon/eBrokerDJ | 年度 114（2025） | NT$/股 | 22.00 | 年度表列现金股利 22.00，股票股利 0.00。 |

公式：`差异率 = |22 - 22| / 22 * 100 = 0.0000%`  
判断：一致，采用 NT$22/股。

#### 2025 日历年实际支付/发放口径

| 来源 | 日期/期间 | 单位 | 数值 | 备注 |
|---|---|---:|---:|---|
| TSMC 2025 Annual Report | 2025 年 | NT$/股 | 18.0 | 公司称 2025 年 total cash dividend payments。 |
| Goodinfo 股利政策 | 股利发放年度 2025 | NT$/股 | 19 | Goodinfo 以除息/发放年度统计。 |

公式：`差异率 = |18 - 19| / 18 * 100 = 5.5556%`  
判断：口径重大差异。该项不得与 FY2025 归属年度股利混用；估值殖利率应明确使用「当前年化/已宣告」还是「FY2025 归属年度」。

## 来源记录

1. TSMC 2025 Annual Report Website, accessed/crawled 2026-08-07: https://investor.tsmc.com/static/annualReports/2025/english/index.html
2. TSMC SEC 6-K, filed 2026-04-16, Taiwan-IFRS vs IASB IFRS reconciliation: https://www.sec.gov/Archives/edgar/data/1046179/000104617926000201/tsm_20260416.htm
3. StockAnalysis TPE:2330 Financials, accessed 2026-08-07: https://stockanalysis.com/quote/tpe/2330/financials/
4. StockAnalysis TPE:2330 Ratios, accessed 2026-08-07: https://stockanalysis.com/quote/tpe/2330/financials/ratios/
5. StockAnalysis TPE:2330 Dividend, accessed 2026-08-07: https://stockanalysis.com/quote/tpe/2330/dividend/
6. Goodinfo 2330 股利政策/行情, accessed 2026-08-07: https://goodinfo.tw/tw/StockDividendPolicy.asp?STOCK_ID=2330
7. Fubon/eBrokerDJ 2330 基本资料, accessed 2026-08-07: https://fubon-ebrokerdj.fbs.com.tw/z/zc/zca/zca_2330.djhtm
