import json
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load JSON
with open("00_data/enriched/tagged_reviews.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# 2. Flatten JSON into DataFrame
df = pd.json_normalize(data)

# Quick peek
print(df.head())

# -----------------------------
# BASIC STATS
# -----------------------------
print("\nTotal reviews:", len(df))
print("\nAverage rating:", df["metadata.rating"].mean())

# -----------------------------
# FREQUENCIES
# -----------------------------

# Sentiment distribution
sentiment_counts = df["analysis.sentiment_type"].value_counts()
print("\nSentiment distribution:\n", sentiment_counts)

# Severity distribution
severity_counts = df["analysis.severity"].value_counts()
print("\nSeverity distribution:\n", severity_counts)

# Review type distribution
review_type_counts = df["analysis.review_type"].value_counts()
print("\nReview type distribution:\n", review_type_counts)

# Themes frequency (explode list column)
themes_exploded = df.explode("analysis.themes")
theme_counts = themes_exploded["analysis.themes"].value_counts()
print("\nTheme distribution:\n", theme_counts)

# Feature areas frequency
features_exploded = df.explode("analysis.feature_areas")
feature_counts = features_exploded["analysis.feature_areas"].value_counts()
print("\nFeature area distribution:\n", feature_counts)

# -----------------------------
# VISUALIZATIONS
# -----------------------------

# 1. Sentiment distribution
sentiment_counts.plot(kind="bar", figsize=(7,4), title="Sentiment Distribution")
plt.xlabel("Sentiment Type")
plt.ylabel("Count")
plt.show()

# 2. Severity distribution
severity_counts.plot(kind="bar", figsize=(7,4), title="Severity Levels")
plt.xlabel("Severity")
plt.ylabel("Count")
plt.show()

# 3. Themes frequency
theme_counts.head(15).plot(kind="barh", figsize=(8,6), title="Top Themes")
plt.xlabel("Count")
plt.ylabel("Theme")
plt.gca().invert_yaxis()
plt.show()

# 4. Feature areas frequency
feature_counts.head(15).plot(kind="barh", figsize=(8,6), title="Top Feature Areas")
plt.xlabel("Count")
plt.ylabel("Feature Area")
plt.gca().invert_yaxis()
plt.show()

# 5. Sentiment by app version
sentiment_version = pd.crosstab(df["metadata.app_version"], df["analysis.sentiment_type"])
sentiment_version.plot(kind="bar", stacked=True, figsize=(10,5), title="Sentiment by App Version")
plt.xlabel("App Version")
plt.ylabel("Review Count")
plt.show()

# 6. Monthly trend (review volume)
monthly_counts = df["metadata.month"].value_counts().sort_index()
monthly_counts.plot(kind="line", marker="o", figsize=(8,5), title="Reviews Over Time")
plt.xlabel("Month")
plt.ylabel("Review Count")
plt.show()
