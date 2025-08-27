import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("00_data/cleaned/cultfit_reviews_cleaned.csv")

# Calculate review length
df["review_length"] = df["review_text"].astype(str).apply(len)

# Plot scatter plot
plt.figure(figsize=(6,4))
plt.scatter(df["review_length"], df["rating"], alpha=0.5)
plt.title("Review Length vs Rating")
plt.xlabel("Review Length (characters)")
plt.ylabel("Rating")
plt.savefig("04_visualization/review_length_vs_rating.png", dpi=300, bbox_inches="tight")
plt.show()
