#!/usr/bin/env python3
"""Working Capital Optimisation (Days Analysis)

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python working_capital_optimisation_analysis.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Working Capital Optimisation (Days Analysis)", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_working_capital_optimisation_analysis():
    df = load_data()

    df["working_capital_days"] = df["net_working_capital_aed"] / df["daily_revenue_aed"] * 1
    if "inventory_aed" in df.columns:
        df["inventory_days"] = df["inventory_aed"] / df["daily_revenue_aed"]
    df = df.sort_values("working_capital_days", ascending=False)
    weighted = df["net_working_capital_aed"].sum() / df["daily_revenue_aed"].sum() * 1
    best, worst = df.iloc[0], df.iloc[-1]
    metrics = {
        "Segments compared": int(len(df)),
        "Weighted-average Working-capital days": round(float(weighted), 4),
        "Best segment": str(best["division"]),
        "Highest Working-capital days": round(float(best["working_capital_days"]), 4),
        "Weakest segment": str(worst["division"]),
        "Lowest Working-capital days": round(float(worst["working_capital_days"]), 4),
        "Working-capital days range": round(float(best["working_capital_days"] - worst["working_capital_days"]), 4),
        "Segments above weighted average": int((df["working_capital_days"] > weighted).sum()),
        "Total net_working_capital_aed": round(float(df["net_working_capital_aed"].sum()), 2),
        "Total daily_revenue_aed": round(float(df["daily_revenue_aed"].sum()), 2),
    }
    cols = ["division", "net_working_capital_aed", "daily_revenue_aed", "working_capital_days"] + (["inventory_days"] if "inventory_days" in df.columns else [])
    summary = df[cols].round(4)
    notes = [
        f"{best['division']} leads at {best['working_capital_days']:.2f} vs a weighted average of {weighted:.2f}; {worst['division']} trails at {worst['working_capital_days']:.2f}.",
        "Weighted average (totals ratio) is used instead of a simple mean so large segments carry their proper weight.",
        "Next step in practice: split the gap into price/rate, volume/mix and cost effects before setting targets.",
    ]

    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_working_capital_optimisation_analysis()
    write_outputs(_metrics, _summary, _notes)
