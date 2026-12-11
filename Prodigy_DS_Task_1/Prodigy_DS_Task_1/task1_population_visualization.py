"""
Prodigy InfoTech - Data Science Internship
Task 1: Population Distribution Visualization

Run:
    pip install -r requirements.txt
    python task1_population_visualization.py

The script reads data/population_2023.csv and saves two charts in outputs/.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "population_2023.csv"
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_PATH)

# 1. Basic inspection
print("First five rows:")
print(df.head())
print("\nDataset information:")
print(df.info())
print("\nMissing values:")
print(df.isnull().sum())
print("\nSummary statistics:")
print(df["population_2023"].describe())

# 2. Validate and prepare data
df["population_2023"] = pd.to_numeric(df["population_2023"], errors="coerce")
df = df.dropna(subset=["country", "population_2023"])
df = df[df["population_2023"] > 0].drop_duplicates()

df["population_millions"] = df["population_2023"] / 1_000_000

# 3. Histogram: distribution of the continuous population variable
plt.figure(figsize=(9, 5.5))
plt.hist(df["population_millions"], bins=8, edgecolor="black")
plt.title("Distribution of Population Across Selected Countries (2023)")
plt.xlabel("Population (millions)")
plt.ylabel("Number of countries")
plt.grid(axis="y", alpha=0.25)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "population_histogram.png", dpi=180)
plt.show()

# 4. Bar chart: compare population by country
plot_df = df.sort_values("population_millions", ascending=True)
plt.figure(figsize=(10, 7))
bars = plt.barh(plot_df["country"], plot_df["population_millions"])
plt.title("Population of Selected Countries (2023)")
plt.xlabel("Population (millions)")
plt.ylabel("Country")
plt.grid(axis="x", alpha=0.25)
for bar, value in zip(bars, plot_df["population_millions"]):
    plt.text(value + 8, bar.get_y() + bar.get_height() / 2,
             f"{value:,.1f}M", va="center", fontsize=8)
plt.xlim(0, plot_df["population_millions"].max() * 1.18)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "population_bar_chart.png", dpi=180)
plt.show()

# 5. Key findings
largest = df.loc[df["population_2023"].idxmax()]
smallest = df.loc[df["population_2023"].idxmin()]
print("\nKEY FINDINGS")
print(f"- Highest population in this selected sample: {largest['country']} "
      f"({largest['population_millions']:,.1f} million).")
print(f"- Lowest population in this selected sample: {smallest['country']} "
      f"({smallest['population_millions']:,.1f} million).")
print(f"- Countries analyzed: {len(df)}.")
print("- The histogram is right-skewed because a few countries have much larger "
      "populations than the rest of this selected sample.")
print("\nCharts saved in the outputs/ folder.")
