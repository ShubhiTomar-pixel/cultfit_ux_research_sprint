# 03_analysis/time-trend-of-ratings.py

import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned reviews
df = pd.read_csv("00_data/cleaned/cultfit_reviews_cleaned.csv")

# Convert date column to datetime
df['date'] = pd.to_datetime(df['date'], errors='coerce')

# Drop rows without valid date
df = df.dropna(subset=['date'])

# Create a Year-Month column
df['year_month'] = df['date'].dt.to_period('M')

# Group by year-month
trend = df.groupby('year_month').agg(
    avg_rating=('rating', 'mean'),
    review_count=('rating', 'count')
).reset_index()

# Convert Period to string for plotting
trend['year_month'] = trend['year_month'].astype(str)

# Plot
fig, ax1 = plt.subplots(figsize=(10,6))

# Plot avg rating (line)
ax1.plot(trend['year_month'], trend['avg_rating'], color='blue', marker='o', label='Average Rating')
ax1.set_ylabel('Average Rating', color='blue')
ax1.set_ylim(0, 5)

# Secondary y-axis for review count
ax2 = ax1.twinx()
ax2.bar(trend['year_month'], trend['review_count'], color='gray', alpha=0.3, label='Review Count')
ax2.set_ylabel('Number of Reviews', color='gray')

# Title & formatting
plt.title("CultFit Reviews: Time Trend of Ratings & Volume")
plt.xticks(rotation=45)
fig.tight_layout()

# Save & show
plt.savefig("04_visualization/charts/Count of reviews per month.png", dpi=300)
plt.show()
