
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("books_cleaned.csv")

print("=" * 50)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 50)

# 1. Dataset overview
print("\n1. DATASET OVERVIEW")
print("Dataset Shape:", df.shape)

# 2. Statistical summary
print("\n2. STATISTICAL SUMMARY")
print(df[["Price", "Rating"]].describe())

# 3. Most common rating
print("\n3. RATING DISTRIBUTION")
print(df["Rating"].value_counts().sort_index())

# 4. Average price by rating
print("\n4. AVERAGE PRICE BY RATING")
print(df.groupby("Rating")["Price"].mean().round(2))

# 5. Percentage of highly rated books
highly_rated = (df["Rating"] >= 4).sum()
percentage = (highly_rated / len(df)) * 100

print("\n5. HIGHLY RATED BOOKS")
print("Books with 4 or 5 stars:", highly_rated)
print("Percentage:", round(percentage, 2), "%")

# 6. Most expensive books
print("\n6. TOP 5 MOST EXPENSIVE BOOKS")
print(
    df[["Book_Name", "Price", "Rating"]]
    .sort_values(by="Price", ascending=False)
    .head(5)
)

print("\nEDA BASIC ANALYSIS COMPLETED!")
