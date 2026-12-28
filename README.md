# Working Capital Optimisation (Days Analysis)

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** AP/AR, Working Capital & Treasury · **Tools:** Python, pandas

## Problem
Profitable divisions still consume cash when receivables and inventory days drift upward unnoticed.

## What this project does
Net working-capital days by division, benchmarked against the weighted average.

## Method
1. Define the KPI as a ratio of two auditable totals.
2. Rank segments and compare with the weighted average.
3. Quantify the best-to-weakest gap for follow-up.

## How to run
```bash
pip install -r requirements.txt
python working_capital_optimisation_analysis.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (5 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `working_capital_optimisation_analysis.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail

## Skills shown
Working capital, AP/AR management, Treasury, Cash-flow management · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Segments compared: 5
- Weighted-average KPI: 58.2049
- Best segment: Division 3
- Best KPI: 81.5081
- Weakest segment: Division 1
- Weakest KPI: 33.0088

Full results: `outputs/results.md`.
