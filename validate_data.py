
import pandas as pd

# Load scraped dataset
df = pd.read_csv("all_books.csv")
# Convert price to numeric
df["Price"] = (
    df["Price"]
    .str.replace("£", "", regex=False)
    .astype(float)
)


print("=" * 50)
print("DATASET VALIDATION REPORT")
print("=" * 50)

# Dataset dimensions
print("\n1. DATASET SHAPE")
print(df.shape)

# Column information
print("\n2. COLUMN INFORMATION")
print(df.info())

# Missing values
print("\n3. MISSING VALUES")
print(df.isnull().sum())

# Duplicate rows
print("\n4. DUPLICATE ROWS")
print(df.duplicated().sum())

# Unique book titles
print("\n5. UNIQUE BOOK TITLES")
print(df["Book_Name"].nunique())

# Rating distribution
print("\n6. RATING DISTRIBUTION")
print(df["Rating"].value_counts())

# Availability distribution
print("\n7. AVAILABILITY")
print(df["Availability"].value_counts())


# Price statistics
print("\n8. PRICE STATISTICS")
print(df["Price"].describe())

# Invalid URLs
print("\n9. MISSING BOOK URLS")
print(df["Book_URL"].isna().sum())

print("\nDATA VALIDATION COMPLETED!")
print("\n10. REPEATED BOOK TITLES")

repeated_titles = df[
    df["Book_Name"].duplicated(keep=False)
].sort_values("Book_Name")

print(repeated_titles)

print("\n11. COMPARISON OF REPEATED TITLES")

duplicate_records = df[
    df["Book_Name"] == "The Star-Touched Queen"
]

print(duplicate_records.to_string(index=False))

print("\nCHECKING UNIQUE BOOK URLS")

print("Total URLs:", df["Book_URL"].count())
print("Unique URLs:", df["Book_URL"].nunique())
