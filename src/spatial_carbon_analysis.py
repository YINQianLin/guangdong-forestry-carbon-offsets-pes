"""
Empirical Spatial Analysis of Guangdong's Forestry Carbon Stock (2005-2030)
and Resource-Market Mismatch across 21 Prefecture-Level Cities.

Data sources:
- data/guangdong_21cities_carbon_2005_2030.csv (PLUS-InVEST spatial accounting outputs)
- data/guangdong_forestry_carbon_transactions.csv (15 verified ETS/PES transactions)
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def main():
    carbon_df = pd.read_csv("data/guangdong_21cities_carbon_2005_2030.csv")
    tx_df = pd.read_csv("data/guangdong_forestry_carbon_transactions.csv")

    # Convert metric tons to Million Metric Tons (Mt C = Tg C)
    for col in ["carbon_2005_t", "carbon_2023_t", "carbon_2030_t", "change_05_23_t", "change_23_30_t", "change_05_30_t"]:
        carbon_df[col.replace("_t", "_mt")] = carbon_df[col] / 1e6

    # 1. Macro-region accounting summary
    region_summary = (
        carbon_df.groupby("macro_region")[["carbon_2005_mt", "carbon_2023_mt", "carbon_2030_mt", "change_05_30_mt"]]
        .sum()
        .reset_index()
    )
    region_summary["stock_share_2023_pct"] = 100.0 * region_summary["carbon_2023_mt"] / region_summary["carbon_2023_mt"].sum()

    # Merge with verified market transactions by city
    tx_city = (
        tx_df.groupby("city")
        .agg(
            tx_count=("turnover_10k_rmb", "count"),
            total_turnover_10k_rmb=("turnover_10k_rmb", "sum"),
            total_volume_10k_t=("volume_10k_tco2e", "sum"),
            weighted_avg_price=("avg_price_rmb_per_t", "mean"),
        )
        .reset_index()
    )
    merged = carbon_df.merge(tx_city, on="city", how="left").fillna(0)

    print("\n=== Guangdong Macro-Region Carbon Stock Accounting (Mt C) ===")
    print(region_summary.round(2).to_string(index=False))
    print(f"\nTotal 21-City Net Change (2005-2030): {carbon_df['change_05_30_mt'].sum():.2f} Mt C")

    # 2. Publication-grade 2-panel visualization
    os.makedirs("figures", exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.8), dpi=300)

    # Panel A: 21-City Net Carbon Change (2005-2030) ranked
    plot_df = carbon_df.sort_values("change_05_30_mt", ascending=True)
    bar_colors = ["#2e7d32" if v >= 0 else "#c0392b" for v in plot_df["change_05_30_mt"]]
    axes[0].barh(plot_df["city"], plot_df["change_05_30_mt"], color=bar_colors, edgecolor="black", linewidth=0.4)
    axes[0].axvline(0, color="black", linewidth=0.8)
    axes[0].set_title("A. Projected Net Carbon Stock Change (2005–2030, PLUS–InVEST)", fontsize=10.5, fontweight="bold")
    axes[0].set_xlabel("Net Carbon Stock Change (Mt C)", fontsize=9.5)
    axes[0].grid(axis="x", linestyle="--", alpha=0.4)

    # Panel B: Resource Endowment vs. Market Realization (Bubble Scatter)
    region_palette = {
        "Northern Eco-Zone": "#1b5e20",
        "Coastal Belt": "#1565c0",
        "Pearl River Delta": "#e65100",
    }
    for reg, grp in merged.groupby("macro_region"):
        sizes = np.where(grp["tx_count"] > 0, 50 + grp["total_volume_10k_t"] * 6, 35)
        alphas = np.where(grp["tx_count"] > 0, 0.85, 0.35)
        axes[1].scatter(
            grp["carbon_2023_mt"],
            grp["total_turnover_10k_rmb"],
            s=sizes,
            c=region_palette[reg],
            alpha=0.8,
            edgecolors="black",
            linewidth=0.6,
            label=reg,
        )

    # Annotate key illustrative cities
    for _, row in merged.iterrows():
        if row["city"] in ["Shaoguan", "Heyuan", "Meizhou", "Qingyuan", "Zhaoqing", "Huizhou", "Shenzhen", "Jiangmen", "Zhanjiang"]:
            axes[1].annotate(
                row["city"],
                (row["carbon_2023_mt"], row["total_turnover_10k_rmb"]),
                xytext=(4, 4),
                textcoords="offset points",
                fontsize=8,
            )

    axes[1].set_title("B. Resource–Market Mismatch: 2023 Carbon Stock vs. ETS Turnover", fontsize=10.5, fontweight="bold")
    axes[1].set_xlabel("2023 Terrestrial Carbon Stock (Mt C, InVEST)", fontsize=9.5)
    axes[1].set_ylabel("Cumulative Verified Carbon Turnover (10k RMB, 2019–2024)", fontsize=9.5)
    axes[1].legend(title="Macro-Region", fontsize=8.5, title_fontsize=8.5, frameon=True)
    axes[1].grid(True, linestyle="--", alpha=0.4)

    plt.tight_layout()
    out_path = os.path.join("figures", "guangdong_21cities_carbon_dynamics.png")
    plt.savefig(out_path, dpi=300)
    print(f"\nSaved figure to {out_path}")


if __name__ == "__main__":
    main()