import json
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load JSON file
with open("00_data/enriched/tagged_reviews.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# 2. Convert into DataFrame
df = pd.DataFrame(data)

# Preview structure
print(df.head())

# --- Example 1: Count themes ---
if "theme" in df.columns:
    theme_counts = df["theme"].value_counts()

    plt.figure(figsize=(10,6))
    theme_counts.plot(kind="bar")
    plt.title("Top Themes in Reviews")
    plt.xlabel("Theme")
    plt.ylabel("Count")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()

# --- Example 2: Count emotions ---
if "emotion" in df.columns:
    emotion_counts = df["emotion"].value_counts()

    plt.figure(figsize=(8,6))
    emotion_counts.plot(kind="pie", autopct='%1.1f%%')
    plt.title("Distribution of Emotions in Reviews")
    plt.ylabel("")
    plt.show()

# --- Example 3: Review length distribution ---
if "review_text" in df.columns:
    df["review_length"] = df["review_text"].str.len()
    
    plt.figure(figsize=(8,5))
    df["review_length"].hist(bins=30)
    plt.title("Review Length Distribution")
    plt.xlabel("Characters")
    plt.ylabel("Number of Reviews")
    plt.show()
