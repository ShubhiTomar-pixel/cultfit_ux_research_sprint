# 03_analysis/wordcloud_reviews.py

import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import os

# 1. Load data
df = pd.read_csv("00_data/cleaned/cultfit_reviews_cleaned.csv")

# 2. Create text for positive and negative reviews
positive_text = " ".join(df[df['rating'] >= 4]['review_text'])
negative_text = " ".join(df[df['rating'] <= 2]['review_text'])

# 3. Generate word clouds
wc_pos = WordCloud(width=800, height=400, background_color="white").generate(positive_text)
wc_neg = WordCloud(width=800, height=400, background_color="black").generate(negative_text)

# Ensure output directory exists
os.makedirs("04_visualization/charts", exist_ok=True)

# 4. Save Positive Word Cloud
plt.figure(figsize=(10, 5))
plt.imshow(wc_pos, interpolation="bilinear")
plt.axis("off")
plt.title("Positive Reviews Word Cloud")
plt.tight_layout()
plt.savefig("04_visualization/charts/positive_reviews_wordcloud.png", dpi=300)
plt.close()

# 5. Save Negative Word Cloud
plt.figure(figsize=(10, 5))
plt.imshow(wc_neg, interpolation="bilinear")
plt.axis("off")
plt.title("Negative Reviews Word Cloud")
plt.tight_layout()
plt.savefig("04_visualization/charts/negative_reviews_wordcloud.png", dpi=300)
plt.close()

print("✅ Word clouds saved in 04_visualization/charts/")
plt.show()
