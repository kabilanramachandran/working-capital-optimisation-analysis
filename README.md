# Working Capital Optimisation (Days Analysis)

**Net working-capital days by division, benchmarked against the weighted average.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: AP/AR, Working Capital & Treasury · Tools: Python, pandas

> One view: headline numbers, chart, insight. Code below.

![Working Capital Optimisation (Days Analysis) — dashboard summary from sample data](outputs/dashboard.png)
*Sample data only: every figure above was computed by running this project.*

![Working Capital Optimisation (Days Analysis) — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Headline results (sample data)

| Metric | Sample value |
|---|---:|
| Segments compared | 5 |
| Weighted-average Working-capital days | 58.2049 |
| Best segment | Division 3 |
| Highest Working-capital days | 81.5081 |
| Weakest segment | Division 1 |
| Lowest Working-capital days | 33.0088 |

> **Insight:** Division 3 leads at 81.51 vs a weighted average of 58.20; Division 1 trails at 33.01.

## The business problem
Profitable divisions still consume cash when receivables and inventory days drift upward unnoticed.

## How it works
1. Compute the headline ratio from two auditable totals — numerator and denominator are both in `outputs/summary.csv`.
2. Rank segments and compare with the weighted average.
3. Quantify the highest-to-lowest gap for follow-up.

## What this shows — hire me for
This project demonstrates cash-conversion-cycle reporting for management — and receivables provision estimates grounded in ageing. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

Want this built on your data? See my services and contact options: **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python working_capital_optimisation_analysis.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (5 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `working_capital_optimisation_analysis.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
Working capital, AP/AR management, Treasury, Cash-flow management · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented in the code and must be replaced with live policy/ERP data before any real decision. Tax projects are estimators, not tax advice.

---
Related projects: [accounts-payable-ageing-automation](https://github.com/kabilanramachandran/accounts-payable-ageing-automation) · [accounts-receivable-collections-prioritiser](https://github.com/kabilanramachandran/accounts-receivable-collections-prioritiser)
