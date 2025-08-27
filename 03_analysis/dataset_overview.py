import pandas as pd

# Load cleaned reviews
df = pd.read_csv("00_data/cleaned/cultfit_reviews_cleaned.csv")

# Basic info
print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nMissing values:\n", df.isnull().sum())
print("\nDuplicates:", df.duplicated().sum())

# Review length
df['review_length'] = df['review_text'].astype(str).apply(len)
print("\nReview length stats:\n", df['review_length'].describe())
