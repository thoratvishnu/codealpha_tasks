
import pandas as pd

# Load CSV dataset
df = pd.read_csv("books.csv")

# Display first 5 records
print("\nFIRST 5 RECORDS")
print(df.head())

# Display last 5 records
print("\nLAST 5 RECORDS")
print(df.tail())

# Display dataset shape
print("\nDATASET SHAPE")
print(df.shape)

# Display column names
print("\nCOLUMN NAMES")
print(df.columns)

# Display dataset information
print("\nDATASET INFORMATION")
df.info()

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())
