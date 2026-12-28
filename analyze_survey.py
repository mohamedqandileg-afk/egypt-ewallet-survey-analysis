import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the anonymized pilot survey dataset
df = pd.read_csv("survey_data.csv")
n = len(df)

print(f"Total respondents (n): {n}\n")

# 2. Overall usage summary
print("=== Usage Status ===")
status_counts = df["usage_status"].value_counts()
status_pcts = (status_counts / n) * 100
for label in status_counts.index:
    print(f"- {label}: {status_counts[label]} ({status_pcts[label]:.1f}%)")

# 3. Breakdown by respondent group
print("\n=== Usage by Group ===")
group_summary = pd.crosstab(df["group"], df["usage_status"])
print(group_summary)

# 4. Chart 1: Overall Electronic Transfer Usage
plt.figure(figsize=(6.5, 4.2))
colors_status = ["#004494", "#c0392b"]
bars = plt.bar(status_counts.index, status_pcts.values, color=colors_status, width=0.52)

for bar, count, pct in zip(bars, status_counts.values, status_pcts.values):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        pct + 1.5,
        f"{count} ({pct:.1f}%)",
        ha="center",
        fontsize=11,
        fontweight="bold",
        color="#1f2937",
    )

plt.ylim(0, 72)
plt.ylabel("Percentage of Respondents (%)")
plt.title(f"Electronic Transfer Usage (Exploratory Pilot Survey, n={n})", fontsize=11.5, fontweight="bold")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("usage_overview_chart.png", dpi=150)
plt.close()

# 5. Chart 2: Usage Breakdown by Group
ax = group_summary.plot(
    kind="bar",
    stacked=True,
    figsize=(6.8, 4.4),
    color=["#c0392b", "#004494"],
    width=0.55,
)
plt.title(f"Electronic Transfer Usage by Group (n={n})", fontsize=11.5, fontweight="bold")
plt.xlabel("Respondent Group")
plt.ylabel("Number of Respondents")
plt.xticks(rotation=0)
plt.legend(title="Usage Status")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("usage_by_group_chart.png", dpi=150)
plt.close()

print("\nCharts saved: usage_overview_chart.png, usage_by_group_chart.png")
