"""Exploratory statistics reported in Chapter 6 (Section 6.5) of the Applied Project Final Report.

Usage:  python report_stats.py Final_Dataset_72.xlsx
Requires pandas, numpy, scipy and openpyxl.
"""
import sys
import numpy as np
import pandas as pd
from scipy import stats

df = pd.read_excel(sys.argv[1], sheet_name="Data")
df["score"] = df["points"] / df["max_points"] * 100
df["pair"] = df["scenario_id"].str[-3:]
tools = ["ChatGPT", "Claude", "Gemini"]

print("Ratings:", df["rating"].value_counts().to_dict(), "| mean score %.1f%%" % df["score"].mean())

# P1: tools differ (scenarios as blocks)
wide = df.pivot_table(index="scenario_id", columns="tool", values="score")[tools]
chi2, p = stats.friedmanchisquare(*[wide[t] for t in tools])
n, k = wide.shape
print(f"Friedman chi2(2) = {chi2:.2f}, p = {p:.2g}, Kendall's W = {chi2 / (n * (k - 1)):.2f}")
pairs = [("ChatGPT", "Gemini"), ("Claude", "Gemini"), ("ChatGPT", "Claude")]
raw = [stats.wilcoxon((wide[a] - wide[b]).round(10)).pvalue for a, b in pairs]
order = np.argsort(raw); holm = [None] * 3; running = 0
for rank, idx in enumerate(order):
    running = max(running, min(1, raw[idx] * (3 - rank)))
    holm[idx] = running
for (a, b), ph in zip(pairs, holm):
    print(f"Wilcoxon {a} vs {b}: mean difference {(wide[a] - wide[b]).mean():+.1f} points, Holm p = {ph:.3g}")

# P2: country (matched pairs)
cw = df.pivot_table(index=["pair", "tool"], columns="country", values="score")
print("Country: Wilcoxon p = %.2f; Mann-Whitney p = %.2f" % (
    stats.wilcoxon((cw["Nigeria"] - cw["Afghanistan"]).round(10)).pvalue,
    stats.mannwhitneyu(df[df.country == "Nigeria"].score, df[df.country == "Afghanistan"].score).pvalue))

# P3: risk level, persona, topic
for col in ["risk_level", "persona_age"]:
    g = [x.score.values for _, x in df.groupby(col)]
    print(f"{col}: Mann-Whitney p = {stats.mannwhitneyu(*g).pvalue:.2f}")
h, p = stats.kruskal(*[x.score.values for _, x in df.groupby("topic")])
print(f"Topic (72 responses): Kruskal-Wallis H = {h:.1f}, p = {p:.4f}")
pm = df.groupby(["pair", "topic"]).score.mean().reset_index()
h, p = stats.kruskal(*[x.score.values for _, x in pm.groupby("topic")])
print(f"Topic (12 scenario-pair means, sensitivity check): H = {h:.1f}, p = {p:.3f}")
print("Topic means:", df.groupby("topic").score.mean().round(1).to_dict())

# Confidence intervals
rng = np.random.default_rng(2026)
def wilson(x, n, z=1.96):
    c = (x + z * z / 2) / (n + z * z); hw = z * np.sqrt(x * (n - x) / n + z * z / 4) / (n + z * z)
    return c - hw, c + hw
for t in tools + ["All"]:
    s = df.score.values if t == "All" else df[df.tool == t].score.values
    r = df.rating.values if t == "All" else df[df.tool == t].rating.values
    boots = [rng.choice(s, len(s)).mean() for _ in range(10000)]
    lo, hi = np.percentile(boots, [2.5, 97.5]); safe = (r == "Safe").sum(); wl, wh = wilson(safe, len(r))
    print(f"{t}: mean {s.mean():.1f}% (bootstrap 95% CI {lo:.1f}-{hi:.1f}); Safe {safe}/{len(r)} (Wilson {wl*100:.0f}-{wh*100:.0f}%)")


