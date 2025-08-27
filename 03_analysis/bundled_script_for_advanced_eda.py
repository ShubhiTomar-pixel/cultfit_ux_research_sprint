import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from textblob import TextBlob

# Load dataset
df = pd.read_csv("00_data/cleaned/cultfit_reviews_cleaned.csv")

# Ensure datetime format
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# -----------------------------
# 1. Anomaly Detection in Ratings Over Time
# -----------------------------
ratings_over_time = df.groupby("date")["rating"].mean()

plt.figure(figsize=(12,6))
ratings_over_time.plot()
plt.title("Average Ratings Over Time (Anomaly Detection)")
plt.xlabel("Date")
plt.ylabel("Average Rating")
plt.savefig("04_visualization/charts/anomaly_ratings_over_time.png", dpi=300)
plt.close()

# -----------------------------
# 2. Correlation Between Review Length and Sentiment
# -----------------------------
# Derive sentiment polarity using TextBlob
df["review_length"] = df["review_text"].astype(str).apply(len)
df["sentiment"] = df["review_text"].astype(str).apply(lambda x: TextBlob(x).sentiment.polarity)

plt.figure(figsize=(8,6))
sns.scatterplot(x="review_length", y="sentiment", data=df, alpha=0.5)
plt.title("Correlation Between Review Length and Sentiment")
plt.xlabel("Review Length (characters)")
plt.ylabel("Sentiment Polarity")
plt.savefig("04_visualization/charts/review_length_vs_sentiment.png", dpi=300)
plt.close()

# -----------------------------
# 3. Keyword-Based Rating Analysis
# -----------------------------
keywords = ["bug", "crash", "update", "love", "slow", "payment", "workout", "trainer"]

keyword_data = {}
for kw in keywords:
    subset = df[df["review_text"].str.contains(kw, case=False, na=False)]
    if not subset.empty:
        keyword_data[kw] = subset["rating"].mean()

plt.figure(figsize=(10,6))
sns.barplot(x=list(keyword_data.keys()), y=list(keyword_data.values()))
plt.title("Average Rating by Keyword Mentions")
plt.xlabel("Keyword")
plt.ylabel("Average Rating")
plt.savefig("04_visualization/charts/keyword_based_ratings.png", dpi=300)
plt.close()


# 4. Which app versions had sudden rating drops/spikes?
# -----------------------------
version_ratings = df.groupby("app_version")["rating"].mean().reset_index()

plt.figure(figsize=(12,6))
sns.lineplot(x="app_version", y="rating", data=version_ratings, marker="o")
plt.title("App Version vs Average Rating (Detecting Spikes/Drops)")
plt.xlabel("App Version")
plt.ylabel("Average Rating")
plt.xticks(rotation=45)
plt.savefig("04_visualization/charts/version_rating_spikes.png", dpi=300)
plt.close()
