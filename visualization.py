
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load cleaned dataset
df = pd.read_csv("books_cleaned.csv")

# Create output folder
os.makedirs("visualizations", exist_ok=True)

# Set visual style
sns.set_theme(style="whitegrid")

# 1. Price Distribution
plt.figure(figsize=(10, 6))
sns.histplot(df["Price"], bins=20, kde=True)
plt.title("Distribution of Book Prices")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("visualizations/price_distribution.png")
plt.show()
plt.close()

# 2. Rating Distribution
plt.figure(figsize=(10, 6))
sns.countplot(data=df, x="Rating")
plt.title("Distribution of Book Ratings")
plt.xlabel("Rating (Stars)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("visualizations/rating_distribution.png")
plt.show()
plt.close()

# 3. Average Price by Rating
plt.figure(figsize=(10, 6))
sns.barplot(data=df, x="Rating", y="Price", errorbar=None)
plt.title("Average Book Price by Rating")
plt.xlabel("Rating (Stars)")
plt.ylabel("Average Price (£)")
plt.tight_layout()
plt.savefig("visualizations/average_price_by_rating.png")
plt.show()
plt.close()

# 4. Price by Rating
plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x="Rating", y="Price")
plt.title("Book Price Distribution by Rating")
plt.xlabel("Rating (Stars)")
plt.ylabel("Price (£)")
plt.tight_layout()
plt.savefig("visualizations/price_by_rating.png")
plt.show()
plt.close()

# 5. Overall Price Outliers
plt.figure(figsize=(10, 6))
sns.boxplot(x=df["Price"])
plt.title("Book Price Outlier Detection")
plt.xlabel("Price (£)")
plt.tight_layout()
plt.savefig("visualizations/price_outliers.png")
plt.show()
plt.close()

print("ALL VISUALIZATIONS CREATED SUCCESSFULLY!")
print("Check the visualizations folder.")
