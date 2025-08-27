import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned reviews
df = pd.read_csv("00_data//cleaned/cultfit_reviews_cleaned.csv")

# Plot ratings distribution
df['rating'].value_counts().sort_index().plot(kind='bar')

plt.title("Ratings Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Reviews")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()
