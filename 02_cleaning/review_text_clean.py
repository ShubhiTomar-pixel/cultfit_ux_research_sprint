import pandas as pd
import re

# Load
df = pd.read_csv("00_data/raw/cultfit_reviews_last6months_2025.csv")

# --- Cleaning ---
# Drop rows where review_text is NaN
df = df.dropna(subset=['review_text'])

# Normalize: remove extra spaces, newlines, tabs
df['review_text'] = df['review_text'].astype(str).str.replace(r'\s+', ' ', regex=True).str.strip()

# Remove reviews that are empty or only emojis/punctuation
def is_meaningful(text):
    if not text or len(text.strip()) == 0:
        return False
    # Remove emojis/punctuation and see if anything is left
    cleaned = re.sub(r'[^\w\s]', '', text)  # remove non-alphanumeric
    return len(cleaned.strip()) > 2

df = df[df['review_text'].apply(is_meaningful)]

# Remove duplicates (exact text + user)
df = df.drop_duplicates(subset=['user', 'review_text'])

# Keep only valid ratings
df = df[df['rating'].between(1, 5)]

# Save
df.to_csv("00_data/cleaned/cultfit_reviews_cleaned.csv", index=False)

print(f"✅ Cleaned reviews saved. Remaining reviews: {len(df)}")
