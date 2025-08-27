import pandas as pd
import matplotlib.pyplot as plt
import json

# Load your JSON file
with open("00_data/enriched/tagged_reviews.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Normalize nested JSON into flat DataFrame
df = pd.json_normalize(data)

# Inspect columns once (optional, helps debugging)
print(df.columns)

# Filter positive sentiment
positive_df = df[df['analysis.sentiment_type'].str.lower() == 'positive']

# Count positives per app version
positive_counts = positive_df['metadata.app_version'].value_counts().sort_index()

# Display table
print("Positive Sentiment by App Version:")
print(positive_counts)

# Plot bar chart
plt.figure(figsize=(10, 5))
positive_counts.plot(kind="bar", color="green", edgecolor="black")
plt.title("Positive Reviews by App Version")
plt.xlabel("App Version")
plt.ylabel("Number of Positive Reviews")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
