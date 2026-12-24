"""
Partial-Equilibrium Regional Carbon Market Simulation:
Comparing Baseline ETS, Uncapped Forestry Offsets, Fiscal PES, and Capped Offsets (10%).

Author: Qianlin Yin
Model basis: Extended from Lin & Ge (2019) regional carbon trading cost-minimization framework.
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def solve_carbon_market(a, b, Y, A, s=0.0, allow_offsets=True, offset_cap_ratio=None):
    """
    Solve closed regional carbon market equilibrium under quadratic abatement costs:
      min_{R_i, F_i, Q_i}  a_i * R_i^2 * Y_i + b_i * F_i^2 * Y_i - s * F_i + P * Q_i
      s.t. R_i + F_i + Q_i = A_i,  sum(Q_i) = 0
    """
    alpha_i = 1.0 / (a * Y)
    beta_i = 1.0 / (b * Y)
    alpha = np.sum(alpha_i)
    beta = np.sum(beta_i)
    A_tot = np.sum(A)

    if not allow_offsets:
        P = (2.0 * A_tot) / alpha
        R = (P / 2.0) * alpha_i
        F = np.zeros_like(A)
    else:
        # Uncapped interior solution
        P_uncapped = (2.0 * A_tot - s * beta) / (alpha + beta)
        F_uncapped = ((P_uncapped + s) / 2.0) * beta_i
        F_tot_uncapped = np.sum(F_uncapped)

        if offset_cap_ratio is not None and F_tot_uncapped > offset_cap_ratio * A_tot:
            # Binding aggregate offset cap: sum(F_i) = cap * A_tot
            F_cap = offset_cap_ratio * A_tot
            R_tot = A_tot - F_cap
            P = (2.0 * R_tot) / alpha
            R = (P / 2.0) * alpha_i
            # Efficient allocation of forestry sinks across regions under binding cap (shadow price mu)
            # 2 b_i Y_i F_i = P_f_eff => F_i proportional to beta_i
            F = F_cap * (beta_i / beta)
        else:
            P = P_uncapped
            R = (P / 2.0) * alpha_i
            F = F_uncapped

    Q = A - R - F  # Net permit purchases (>0 buyer, <0 seller)
    direct_cost = np.sum(a * (R ** 2) * Y)
    sink_cost = np.sum(b * (F ** 2) * Y)
    fiscal_pes = np.sum(s * F)
    net_private_cost = direct_cost + sink_cost - fiscal_pes
    social_resource_cost = direct_cost + sink_cost

    return {
        "P": P,
        "R": R,
        "F": F,
        "Q": Q,
        "R_tot": np.sum(R),
        "F_tot": np.sum(F),
        "direct_share_pct": 100.0 * np.sum(R) / A_tot,
        "net_private_cost": net_private_cost,
        "social_resource_cost": social_resource_cost,
    }


def main():
    # Stylized 3-region calibration mirroring Guangdong's "One Core, One Belt, One Zone"
    # Regions: [Pearl River Delta (PRD), Coastal Economic Belt, Northern Ecological Zone]
    regions = ["Pearl River Delta", "Coastal Belt", "Northern Eco-Zone"]
    Y = np.array([10.0, 3.0, 1.0])       # Relative economic scale (GDP)
    A = np.array([50.0, 20.0, 10.0])     # Mandatory abatement quotas
    a = np.array([0.20, 0.35, 0.60])     # Direct abatement cost coefficients
    b = np.array([2.50, 1.20, 0.50])     # Forestry sink marginal cost coefficients (lowest in North)

    scenarios = {
        "S1: Baseline\n(No Offsets)": solve_carbon_market(a, b, Y, A, s=0.0, allow_offsets=False),
        "S2: Uncapped\nOffsets": solve_carbon_market(a, b, Y, A, s=0.0, allow_offsets=True),
        "S3: Uncapped\nOffsets + PES": solve_carbon_market(a, b, Y, A, s=10.0, allow_offsets=True),
        "S4: 10% Cap\nOffsets + PES": solve_carbon_market(a, b, Y, A, s=10.0, allow_offsets=True, offset_cap_ratio=0.10),
    }

    summary_rows = []
    for name, res in scenarios.items():
        summary_rows.append({
            "Scenario": name.replace("\n", " "),
            "Equilibrium Price (P)": round(res["P"], 2),
            "Direct Abatement (sum R)": round(res["R_tot"], 2),
            "Forestry Sinks (sum F)": round(res["F_tot"], 2),
            "Direct Abatement Share (%)": round(res["direct_share_pct"], 1),
            "Net Compliance Cost": round(res["net_private_cost"], 1),
        })

    df = pd.DataFrame(summary_rows)
    print("\n=== Carbon Market Equilibrium Comparison ===")
    print(df.to_string(index=False))

    # Visualization
    os.makedirs("figures", exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5), dpi=300)

    labels = list(scenarios.keys())
    prices = [res["P"] for res in scenarios.values()]
    direct_shares = [res["direct_share_pct"] for res in scenarios.values()]
    sink_shares = [100.0 - s for s in direct_shares]

    colors_p = ["#2b5c8f", "#5b9bd5", "#8ab8e6", "#2e7d32"]
    bars = axes[0].bar(labels, prices, color=colors_p, width=0.55, edgecolor="black", linewidth=0.6)
    axes[0].set_title("Equilibrium Carbon Permit Price ($P^*$)", fontsize=11, fontweight="bold")
    axes[0].set_ylabel("Price (Stylized RMB / tCO$_2$e)", fontsize=10)
    axes[0].set_ylim(0, max(prices) * 1.18)
    axes[0].grid(axis="y", linestyle="--", alpha=0.4)
    for bar, val in zip(bars, prices):
        axes[0].text(bar.get_x() + bar.get_width() / 2, val + 1.2, f"{val:.1f}", ha="center", va="bottom", fontsize=9, fontweight="bold")

    x = np.arange(len(labels))
    axes[1].bar(x, direct_shares, width=0.55, label="Direct Industrial Abatement ($R^*$)", color="#34495e", edgecolor="black", linewidth=0.6)
    axes[1].bar(x, sink_shares, width=0.55, bottom=direct_shares, label="Forestry Carbon Offsets ($F^*$)", color="#52be80", edgecolor="black", linewidth=0.6)
    axes[1].set_title("Abatement Composition & Crowding-Out Effect", fontsize=11, fontweight="bold")
    axes[1].set_ylabel("Share of Total Abatement Mandate (%)", fontsize=10)
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(labels)
    axes[1].set_ylim(0, 115)
    axes[1].legend(loc="upper right", fontsize=8.5, frameon=True)
    axes[1].grid(axis="y", linestyle="--", alpha=0.4)
    for idx, val in enumerate(direct_shares):
        axes[1].text(idx, val / 2, f"{val:.1f}%", ha="center", va="center", color="white", fontsize=9, fontweight="bold")

    plt.tight_layout()
    out_path = os.path.join("figures", "equilibrium_crowding_out.png")
    plt.savefig(out_path, dpi=300)
    print(f"\nSaved figure to {out_path}")


if __name__ == "__main__":
    main()
