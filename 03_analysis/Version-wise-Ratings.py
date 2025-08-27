# 03_analysis/version-wise-ratings.py

import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the cleaned reviews
df = pd.read_csv("00_data/cleaned/cultfit_reviews_cleaned.csv")

# 2. Drop rows where app_version or rating is missing
df = df.dropna(subset=['app_version', 'rating'])

# 3. Group by version and calculate average rating
version_ratings = df.groupby('app_version')['rating'].mean().dropna()

# 4. Sort by version (optional: depending on how versions look)
version_ratings = version_ratings.sort_index()

# 5. Plot
plt.figure(figsize=(10, 5))
version_ratings.plot(kind='bar', color='skyblue')
plt.title("Average Rating by App Version")
plt.xlabel("App Version")
plt.ylabel("Average Rating")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()

# 6. Save the plot
plt.savefig("version_ratings.png")
plt.show()
