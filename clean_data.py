
import pandas as pd

# 1. Load original dataset
df = pd.read_csv("all_books.csv")

# 2. Convert price into numeric format
df["Price"] = (
    df["Price"]
    .str.replace("£", "", regex=False)
    .astype(float)
)

# 3. Convert rating words into numbers
rating_mapping = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

df["Rating"] = df["Rating"].map(rating_mapping)

# 4. Save cleaned dataset
df.to_csv("books_cleaned.csv", index=False)

# 5. Display confirmation
print("DATA CLEANING COMPLETED!")
print("\nDataset shape:", df.shape)
print("\nColumn data types:")
print(df.dtypes)
print("\nFirst 5 records:")
print(df.head())

print("\nCleaned dataset saved as books_cleaned.csv")
