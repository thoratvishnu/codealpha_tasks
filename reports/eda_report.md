# Exploratory Data Analysis Report
## CodeAlpha Data Analytics Internship – Book Data Analysis

### 1. Project Overview

This project analyzes book catalogue data collected from [Books to Scrape](https://books.toscrape.com/).

The objective is to collect book information, clean the dataset, perform Exploratory Data Analysis (EDA), identify patterns, and create meaningful visualizations using Python.

### 2. Dataset Information

- **Source:** https://books.toscrape.com/
- **Total records:** 1,000 books
- **Total columns:** 5

| Column | Description |
|---|---|
| Book_Name | Title of the book |
| Price | Book price in pounds (£) |
| Rating | Book rating from 1 to 5 |
| Availability | Stock availability |
| Book_URL | Individual book webpage |

### 3. Tools and Technologies

- Python 3.13
- Pandas – Data manipulation and analysis
- Requests – Website data collection
- BeautifulSoup – HTML parsing
- Matplotlib – Data visualization
- Seaborn – Statistical visualization
- VS Code – Development environment

### 4. Data Cleaning and Validation

The original dataset was checked for missing values, duplicate records, data types, and unique URLs.

The following operations were performed:

1. Converted book prices into numeric values.
2. Converted rating categories into numbers:
   - One = 1
   - Two = 2
   - Three = 3
   - Four = 4
   - Five = 5
3. Checked missing values.
4. Checked duplicate records.
5. Verified unique book URLs.
6. Saved the cleaned dataset as `books_cleaned.csv`.

**Validation results:**

| Check | Result |
|---|---:|
| Total records | 1,000 |
| Missing values | 0 |
| Duplicate rows | 0 |
| Unique book titles | 999 |
| Unique book URLs | 1,000 |

One book title, *The Star-Touched Queen*, appeared twice with different prices and URLs. Both records were retained because they represent distinct catalogue listings.

### 5. Exploratory Data Analysis

#### 5.1 Statistical Summary

| Metric | Price (£) | Rating |
|---|---:|---:|
| Count | 1,000 | 1,000 |
| Mean | 35.07 | 2.923 |
| Standard Deviation | 14.45 | 1.43 |
| Minimum | 10.00 | 1 |
| Median | 35.98 | 3 |
| Maximum | 59.99 | 5 |

The average book price is £35.07, and the average rating is approximately 2.92 stars.

#### 5.2 Rating Distribution

| Rating | Number of Books |
|---|---:|
| 1 Star | 226 |
| 2 Stars | 196 |
| 3 Stars | 203 |
| 4 Stars | 179 |
| 5 Stars | 196 |

**Observation:** One-star books are the most frequent category, with 226 books. Four-star books are the least frequent, with 179 books.

#### 5.3 Average Price by Rating

| Rating | Average Price (£) |
|---|---:|
| 1 Star | 34.56 |
| 2 Stars | 34.81 |
| 3 Stars | 34.69 |
| 4 Stars | 36.09 |
| 5 Stars | 35.37 |

**Observation:** Four-star books have the highest average price at £36.09. However, the price differences between rating categories are relatively small.

#### 5.4 Highly Rated Books

Books with ratings of four or five stars:

- Total highly rated books: 375
- Percentage of dataset: 37.5%

#### 5.5 Most Expensive Books

| Book Name | Price (£) | Rating |
|---|---:|---:|
| The Perfect Play (Play by Play #1) | 59.99 | 3 |
| Last One Home (New Beginnings #1) | 59.98 | 3 |
| Civilization and Its Discontents | 59.95 | 2 |
| The Barefoot Contessa Cookbook | 59.92 | 5 |
| The Diary of a Young Girl | 59.90 | 3 |

### 6. Data Visualization

Five visualizations were generated using Matplotlib and Seaborn.

| Visualization | File |
|---|---|
| Price Distribution | `price_distribution.png` |
| Rating Distribution | `rating_distribution.png` |
| Average Price by Rating | `average_price_by_rating.png` |
| Price Distribution by Rating | `price_by_rating.png` |
| Price Outlier Detection | `price_outliers.png` |

All charts are stored in the `visualizations/` folder.

### 7. Outlier Detection

The Interquartile Range (IQR) method was used to identify potential price outliers.

- Q1: £22.1075
- Q3: £47.4575
- IQR: £25.35
- Lower boundary: -£15.9175
- Upper boundary: £85.4825

The minimum price is £10 and the maximum price is £59.99.

**Result:** No price outliers were detected using the 1.5 × IQR method.

### 8. Key Insights

1. The average book price is £35.07.
2. One-star books represent the largest rating category.
3. Four-star books have the highest average price.
4. Only 37.5% of books have ratings of four or five stars.
5. Book prices are distributed across a broad range.
6. No price outliers were detected using the IQR method.
7. All 1,000 books are listed as in stock in the collected dataset.

### 9. Limitations

- The analysis is based on a snapshot of the Books to Scrape catalogue.
- Availability is identical for all records, so it does not provide useful variation for comparisons.
- The analysis identifies associations and distributions, not causal relationships.
- Ratings represent the catalogue's book ratings; they should not be interpreted as ratings collected directly from individual customers during this project.

### 10. Conclusion

This project successfully demonstrates the complete data analytics workflow, from web scraping and data cleaning to exploratory analysis and visualization.

The analysis of 1,000 book records revealed useful patterns in book prices and ratings. Five visualizations were created to communicate the findings clearly.

The project demonstrates practical experience with Python, Pandas, Requests, BeautifulSoup, Matplotlib, and Seaborn.

**Project completed as part of the CodeAlpha Data Analytics Internship.**