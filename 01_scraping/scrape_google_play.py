from google_play_scraper import reviews, Sort
import pandas as pd
from datetime import datetime
import os

# --------------------------
# Config
# --------------------------
app_id = 'fit.cure.android'
start_date = datetime(2025, 3, 1)   # 6 months ago
end_date = datetime(2025, 8, 15)    # today
max_reviews = 1000                  # optional limit
output_file = '00_data/raw/cultfit_reviews_last6months_2025.csv'
interim_file = '00_data/raw/temp_reviews.csv'

all_reviews = []
continuation_token = None
batch = 0

# Make sure data folder exists
os.makedirs(os.path.dirname(output_file), exist_ok=True)

# --------------------------
# Scraping loop
# --------------------------
while True:
    result, continuation_token = reviews(
        app_id,
        lang='en',
        country='IN',
        sort=Sort.NEWEST,
        count=100,
        continuation_token=continuation_token
    )

    if not result:
        break

    # Filter 6-month reviews in this batch
    batch_reviews = []
    for r in result:
        if start_date <= r['at'] <= end_date:
            batch_reviews.append({
                'user': r.get('userName', None),
                'review_text': r.get('content', None),
                'rating': r.get('score', None),
                'date': r.get('at', None),
                'app_version': r.get('reviewCreatedVersion', None),
                'device_info': r.get('device', None)
            })
    all_reviews.extend(batch_reviews)

    batch += 1
    print(f"Fetched batch {batch}, total reviews so far: {len(all_reviews)}")

    # Save interim CSV every 5 batches
    if batch % 5 == 0:
        pd.DataFrame(all_reviews).to_csv(interim_file, index=False)
        print(f"Interim CSV saved: {interim_file}")

    # Stop conditions
    last_review_date = result[-1]['at']
    if last_review_date < start_date:
        print("Reached reviews older than 6 months window. Stopping scrape.")
        break
    if len(all_reviews) >= max_reviews:
        print(f"Reached max reviews limit ({max_reviews}). Stopping scrape.")
        break

# --------------------------
# Convert to DataFrame
# --------------------------
df = pd.DataFrame(all_reviews)

# Convert timestamp to datetime
df['date'] = pd.to_datetime(df['date'])

# --------------------------
# Save final CSV
# --------------------------
df.to_csv(output_file, index=False)
print(f"Scraping complete! {len(df)} reviews saved to {output_file}")
