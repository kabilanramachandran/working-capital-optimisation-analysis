# Results — Working Capital Optimisation (Days Analysis)

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Segments compared:** 5
- **Weighted-average KPI:** 58.2049
- **Best segment:** Division 3
- **Best KPI:** 81.5081
- **Weakest segment:** Division 1
- **Weakest KPI:** 33.0088
- **Best-to-weakest gap:** 48.4993
- **Segments above weighted average:** 3
- **Total net_working_capital_aed:** 32867251.96
- **Total daily_revenue_aed:** 564682.12

## Interpretation

- Division 3 leads at 81.51 vs a weighted average of 58.20; Division 1 trails at 33.01.
- Weighted average (totals ratio) is used instead of a simple mean so large segments carry their proper weight.
- Next step in practice: split the gap into price/rate, volume/mix and cost effects before setting targets.

Full detail: `outputs/summary.csv`.
