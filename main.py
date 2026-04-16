import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("🚀 Poll Results Visualizer Running...")

# -----------------------------
# CREATE REQUIRED FOLDERS
# -----------------------------
os.makedirs("data", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

# -----------------------------
# STEP 1: GENERATE SYNTHETIC DATA
# -----------------------------
np.random.seed(42)
n = 500

df = pd.DataFrame({
    "Respondent_ID": range(1, n + 1),
    "Age_Group": np.random.choice(["18-25", "26-35", "36-50"], n),
    "Region": np.random.choice(["North", "South", "East", "West"], n),
    "Question": "Which product do you prefer?",
    "Option_Selected": np.random.choice(["Product A", "Product B", "Product C"], n),
    "Date": pd.date_range(start="2024-01-01", periods=n, freq="D")
})

# Save dataset
df.to_csv("data/poll_data.csv", index=False)
print("✅ Dataset created at data/poll_data.csv")

# -----------------------------
# STEP 2: LOAD DATA
# -----------------------------
df = pd.read_csv("data/poll_data.csv")

# -----------------------------
# STEP 3: CLEAN DATA
# -----------------------------
df.dropna(inplace=True)

# -----------------------------
# STEP 4: ANALYSIS
# -----------------------------
vote_counts = df["Option_Selected"].value_counts()
vote_percent = df["Option_Selected"].value_counts(normalize=True) * 100

summary = pd.DataFrame({
    "Votes": vote_counts,
    "Percentage": vote_percent
})

print("\n📊 Vote Summary:")
print(summary)

# -----------------------------
# STEP 5: REGION ANALYSIS
# -----------------------------
region_analysis = pd.crosstab(df["Region"], df["Option_Selected"])

print("\n🌍 Region-wise Analysis:")
print(region_analysis)

# -----------------------------
# STEP 6: VISUALIZATION
# -----------------------------
sns.set(style="whitegrid")

# Bar Chart
plt.figure()
vote_counts.plot(kind="bar")
plt.title("Vote Count by Option")
plt.xlabel("Options")
plt.ylabel("Votes")
plt.tight_layout()
plt.savefig("outputs/bar_chart.png")

# Pie Chart
plt.figure()
vote_counts.plot(kind="pie", autopct="%1.1f%%")
plt.title("Vote Share")
plt.ylabel("")
plt.tight_layout()
plt.savefig("outputs/pie_chart.png")

# Region-wise Stacked Chart
region_analysis.plot(kind="bar", stacked=True)
plt.title("Region-wise Preferences")
plt.xlabel("Region")
plt.ylabel("Votes")
plt.tight_layout()
plt.savefig("outputs/region_chart.png")

print("\n📈 Charts saved in 'outputs' folder")

# -----------------------------
# STEP 7: INSIGHTS
# -----------------------------
top_option = vote_counts.idxmax()
top_percentage = vote_percent.max()

print(f"\n🏆 Most Preferred Option: {top_option} ({top_percentage:.2f}%)")

print("\n✅ Project Execution Completed Successfully!")