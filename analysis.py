"""Project 8: In Rwanda, the wallet is the bank.

Source: Rwanda FinScope Survey 2024 (NISR, Access to Finance Rwanda),
comparing 2020 and 2024 shares of adults. Figures transcribed from the
official NISR FinScope 2024 page and the AFR launch summary, checked
27 December 2026. See README.md for links and limits.
"""
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = Path(__file__).parent
rows = list(csv.DictReader(open(BASE / "data" / "finscope_rwanda.csv")))
for r in rows:
    r["share_2020_pct"] = float(r["share_2020_pct"])
    r["share_2024_pct"] = float(r["share_2024_pct"])
    r["change_pp"] = r["share_2024_pct"] - r["share_2020_pct"]

by_name = {r["indicator"]: r for r in rows}
wallet = by_name["Registered mobile money wallet"]["share_2024_pct"]
banked = by_name["Banked"]["share_2024_pct"]
summary = {
    "wallet_2024_pct": wallet,
    "banked_2024_pct": banked,
    "wallet_to_banked_ratio": round(wallet / banked, 2),
    "wallet_banked_gap_pp": wallet - banked,
    "daily_use_multiple": round(
        by_name["Uses mobile money daily"]["share_2024_pct"]
        / by_name["Uses mobile money daily"]["share_2020_pct"], 2),
    "indicators": rows,
}
(BASE / "data" / "summary.json").write_text(json.dumps(summary, indent=2))
print(json.dumps(summary, indent=2))

plot_rows = [r for r in rows if r["indicator"] !=
             "Financially included (formal or informal)"]
labels = ["Registered mobile money wallet", "Banked", "Formally included",
          "Uses digital financial services", "Uses mobile money daily",
          "Uses mobile money weekly"]
y = range(len(labels))
fig, ax = plt.subplots(figsize=(10, 5.5))
ax.barh([i + 0.2 for i in y], [r["share_2020_pct"] for r in plot_rows],
        height=0.4, color="#9db8dd", label="2020")
ax.barh([i - 0.2 for i in y], [r["share_2024_pct"] for r in plot_rows],
        height=0.4, color="#1e3a8a", label="2024")
for i, r in enumerate(plot_rows):
    ax.text(r["share_2020_pct"] + 1, i + 0.2, f'{r["share_2020_pct"]:.0f}%',
            va="center", fontsize=9)
    ax.text(r["share_2024_pct"] + 1, i - 0.2, f'{r["share_2024_pct"]:.0f}%',
            va="center", fontsize=9, fontweight="bold")
ax.set_yticks(list(y), labels)
ax.invert_yaxis()
ax.set_xlim(0, 105)
ax.set_xlabel("Share of adults (%)")
ax.set_title("In Rwanda, the wallet is the bank\nFinScope 2020 vs 2024",
             loc="left", fontweight="bold")
ax.legend(frameon=False)
for spine in ("top", "right"):
    ax.spines[spine].set_visible(False)
fig.tight_layout()
fig.savefig(BASE / "charts" / "rwanda_wallet_vs_bank.png", dpi=200)
print("chart saved")
