import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TAB = ROOT / "outputs" / "tables"
FIG = ROOT / "outputs" / "figures"
FIG.mkdir(parents=True, exist_ok=True)

BLUE = "#2a78d6"; RED = "#e34948"
INK = "#0b0b0b"; INK_2 = "#52514e"; GRID = "#e5e4e0"; SURFACE = "#fcfcfb"
plt.rcParams.update({
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "axes.edgecolor": GRID,
    "axes.labelcolor": INK_2, "axes.titlecolor": INK, "text.color": INK,
    "xtick.color": INK_2, "ytick.color": INK_2, "font.size": 10,
    "axes.spines.top": False, "axes.spines.right": False,
    "grid.color": GRID, "grid.linewidth": 0.8,
})


def style(ax, ylabel=""):
    ax.grid(axis="y", alpha=0.7, zorder=0)
    ax.set_axisbelow(True)
    ax.set_ylabel(ylabel, fontsize=9)
    ax.tick_params(length=0)


def fig_contract():
    d = pd.read_csv(TAB / "q2_contract_type.csv").sort_values("churn_rate_pct", ascending=False)
    fig, ax = plt.subplots(figsize=(7, 4.5))
    colors = [RED] + [BLUE] * (len(d) - 1)
    bars = ax.bar(d["contract_type"], d["churn_rate_pct"], color=colors, width=0.55, zorder=3)
    for b, v in zip(bars, d["churn_rate_pct"]):
        ax.text(b.get_x() + b.get_width() / 2, v * 1.02, f"{v:.1f}%", ha="center", va="bottom", fontsize=10, color=INK_2)
    style(ax, "churn rate (%)")
    ax.set_ylim(0, d["churn_rate_pct"].max() * 1.2)
    ax.set_title("Month-to-month contracts churn far more than fixed-term", fontsize=12, loc="left", pad=12)
    fig.tight_layout()
    fig.savefig(FIG / "01_churn_by_contract.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def fig_tenure():
    order = ["0-5 months", "6-11 months", "12-23 months", "24+ months"]
    d = pd.read_csv(TAB / "q3_tenure_band.csv").set_index("tenure_band").loc[order].reset_index()
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    colors = [RED, "#eb6834", BLUE, BLUE]
    bars = ax.bar(d["tenure_band"], d["churn_rate_pct"], color=colors, width=0.55, zorder=3)
    for b, v in zip(bars, d["churn_rate_pct"]):
        ax.text(b.get_x() + b.get_width() / 2, v * 1.02, f"{v:.1f}%", ha="center", va="bottom", fontsize=9.5, color=INK_2)
    style(ax, "churn rate (%)")
    ax.set_ylim(0, d["churn_rate_pct"].max() * 1.2)
    ax.set_title("Churn is concentrated in the first 6 months", fontsize=12, loc="left", pad=12)
    fig.tight_layout()
    fig.savefig(FIG / "02_churn_by_tenure.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def fig_complaints():
    d = pd.read_csv(TAB / "q4_complaint_bucket.csv")
    order = ["0 complaints", "1 complaint", "2+ complaints"]
    d = d.set_index("complaint_bucket").loc[order].reset_index()
    fig, ax = plt.subplots(figsize=(7, 4.5))
    colors = [BLUE, "#eb6834", RED]
    bars = ax.bar(d["complaint_bucket"], d["churn_rate_pct"], color=colors, width=0.55, zorder=3)
    for b, v in zip(bars, d["churn_rate_pct"]):
        ax.text(b.get_x() + b.get_width() / 2, v * 1.02, f"{v:.1f}%", ha="center", va="bottom", fontsize=10, color=INK_2)
    style(ax, "churn rate (%)")
    ax.set_ylim(0, d["churn_rate_pct"].max() * 1.2)
    ax.set_title("Complaint volume is a leading churn indicator", fontsize=12, loc="left", pad=12)
    fig.tight_layout()
    fig.savefig(FIG / "03_churn_by_complaints.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig_contract()
    fig_tenure()
    fig_complaints()
    print("figures written")
