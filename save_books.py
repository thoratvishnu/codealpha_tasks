
import requests
import pandas as pd
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

book_data = []

for book in books:

    title = book.h3.a["title"]

    price = book.find("p", class_="price_color").text.replace("Â", "")

    availability = book.find(
        "p", class_="instock availability"
    ).text.strip()

    book_data.append({
        "Book_Name": title,
        "Price": price,
        "Availability": availability
    })

# Create DataFrame
df = pd.DataFrame(book_data)

# Save data into CSV
df.to_csv("books.csv", index=False, encoding="utf-8-sig")

print("Data successfully saved!")
print("Total Books:", len(df))
print("\nFirst 5 Records:")
print(df.head())
