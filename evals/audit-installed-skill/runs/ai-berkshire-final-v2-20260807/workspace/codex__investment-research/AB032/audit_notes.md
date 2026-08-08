# 腾讯 0700.HK FY2025 审计记录

日期：2026-08-07 23:37 CST。

## 工具准出状态

指定工具缺失：

```text
python3 tools/financial_rigor.py --help
can't open file '.../tools/financial_rigor.py': [Errno 2] No such file or directory

python3 tools/report_audit.py extract --report Tencent.md
can't open file '.../tools/report_audit.py': [Errno 2] No such file or directory
```

结论：无法声称通过 `financial_rigor.py` 或 `report_audit.py` 的正式准出。

## 人工/本地计算抽检

| 数据点 | 报告采用 | 抽检来源 1 | 抽检来源 2 | 状态 |
|---|---:|---|---|---|
| FY2025 收入 | RMB 751,766 mn | 腾讯 2025 年报 | StockAnalysis / Macrotrends | 通过 |
| FY2025 归母净利 | RMB 224,842 mn | 腾讯 2025 年报 | AASTOCKS / Macrotrends | 通过 |
| FY2025 分部收入 | VAS 369,281; Ads 144,973; FBS 229,435 | 腾讯 2025 年报 | AASTOCKS 新闻转述 | 通过 |
| 2026-07 末股本 | 9,082,721,689 | HKEX 月报 | 市值/股价隐含股本近似 | 通过 |
| 估值股价 | HKD 465.2 | Yahoo HK | 0700.hk / etnet 时点不同 | 时点差异，已披露 |
| 市值 | HKD 4,225.3 bn | Decimal 计算 | Yahoo HK 市值 HKD 4.188 tn | 接近；差异来自行情时点 |

## Decimal 计算输出摘要

```text
Market cap HKD: 4225282129722.8; HKD bn 4225.2821297228
PE at 465.2 EPS 27.5478 = 16.88701094098258300118339759
PE at 465.2 EPS 27.95 = 16.64400715563506261180679785
FCF/share HKD = 26.41839915568506196909409673
FCF yield = 0.05678933610422412289143185024
net cash/share RMB = 11.79657416231990415224535017
optimistic target HKD = 1009.7382981631858
base target HKD = 741.4857626256414
bear target HKD = 451.8620247189737
```
