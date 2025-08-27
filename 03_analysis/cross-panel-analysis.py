import json
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load JSON
with open("00_data/enriched/tagged_reviews.json", "r", encoding="utf-8") as f:
    reviews = json.load(f)

# Extract theme + sentiment data
records = []
for r in reviews:
    analysis = r.get("analysis", {})
    themes = analysis.get("themes", [])
    sentiment = analysis.get("sentiment_type")
    if sentiment and themes:
        for t in themes:
            records.append({"theme": t, "sentiment": sentiment})

df = pd.DataFrame(records)

if df.empty:
    raise ValueError("No themes or sentiment data found in JSON.")

# Count table
pivot = df.pivot_table(
    index="theme",
    columns="sentiment",
    aggfunc="size",
    fill_value=0
)

print("\nTheme × Sentiment table:\n")
print(pivot)

# --- Visualisations ---

# Heatmap
plt.figure(figsize=(10, 6))
sns.heatmap(pivot, annot=True, fmt="d", cmap="YlGnBu")
plt.title("Theme × Sentiment Heatmap")
plt.tight_layout()
plt.show()

# Bar plot
plt.figure(figsize=(12, 6))
sns.countplot(data=df, x="theme", hue="sentiment")
plt.title("Theme × Sentiment Distribution")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()
