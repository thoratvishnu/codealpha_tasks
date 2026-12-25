# CodeAlpha Data Analytics Internship – Book Analysis Project

## Project Overview

This project was developed as part of the CodeAlpha Data Analytics Internship.

It demonstrates a complete data analytics workflow using Python, starting with web scraping and data collection, followed by data cleaning, exploratory data analysis (EDA), and data visualization.

The dataset was collected from [Books to Scrape](https://books.toscrape.com/), a website designed for web scraping practice.

## Project Objectives

- Collect book information through web scraping.
- Extract data from multiple website pages.
- Clean and validate the collected dataset.
- Perform exploratory data analysis.
- Identify patterns in book prices and ratings.
- Create meaningful statistical visualizations.

## Tasks Completed

### Task 1 – Web Scraping

- Scraped book information from 50 pages.
- Collected 1,000 book records.
- Extracted book names, prices, ratings, availability, and URLs.
- Saved the collected data into CSV format.

### Task 2 – Exploratory Data Analysis (EDA)

- Examined dataset structure and data types.
- Checked missing values and duplicate records.
- Analyzed book price statistics.
- Investigated rating distributions.
- Compared average prices across rating categories.
- Identified potential price outliers using the IQR method.

### Task 3 – Data Visualization

Created five visualizations:

1. Book price distribution.
2. Book rating distribution.
3. Average price by rating.
4. Price distribution by rating.
5. Price outlier detection.

## Dataset Information

| Feature | Description |
|---|---|
| Book_Name | Title of the book |
| Price | Book price in pounds (£) |
| Rating | Book rating from 1 to 5 |
| Availability | Stock availability |
| Book_URL | Individual book webpage |

- Total records: 1,000
- Total columns: 5
- Missing values: 0
- Duplicate rows: 0

## Key Findings

- Average book price: £35.07.
- Average book rating: 2.923 stars.
- Most common rating: 1 star (226 books).
- Books rated 4 or 5 stars: 375 (37.5%).
- Highest average price: £36.09 for four-star books.
- No price outliers detected using the 1.5 × IQR method.

## Technologies Used

- Python 3.13
- Requests
- BeautifulSoup
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Project Structure

```text
CodeAlpha_Web_Scraping_analysis/
│
├── visualizations/
│   ├── price_distribution.png
│   ├── rating_distribution.png
│   ├── average_price_by_rating.png
│   ├── price_by_rating.png
│   └── price_outliers.png
│
├── reports/
│   └── eda_report.md
│
├── all_books.csv
├── books_cleaned.csv
├── books.csv
│
├── first_scraper.py
├── save_books.py
├── scrape_all_books.py
├── inspect_data.py
├── validate_data.py
├── clean_data.py
├── eda_analysis.py
├── visualization.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/thoratvishnu/codealpha_tasks.git
```

### 2. Navigate to the project folder

```bash
cd codealpha_tasks
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment (Windows)

```powershell
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the analysis

```bash
python validate_data.py
python clean_data.py
python eda_analysis.py
python visualization.py
```

The visualization images will be saved in the `visualizations/` folder.

## Project Conclusion

This project demonstrates practical experience in web scraping, data collection, data cleaning, exploratory data analysis, and data visualization using Python.

It provides hands-on experience with commonly used data analytics libraries and demonstrates how raw web data can be transformed into meaningful insights.

**Developed as part of the CodeAlpha Data Analytics Internship – December Batch.**
