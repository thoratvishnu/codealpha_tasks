
import requests
import pandas as pd
import time
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

url = "https://books.toscrape.com/"

all_books = []

# Configure automatic retries
session = requests.Session()

retry_strategy = Retry(
    total=5,
    connect=5,
    read=5,
    backoff_factor=2,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"]
)

adapter = HTTPAdapter(max_retries=retry_strategy)
session.mount("https://", adapter)

session.headers.update({
    "User-Agent": "Mozilla/5.0"
})

page_number = 1

print("Starting Web Scraping...\n")

try:
    while url:

        print(f"Scraping Page {page_number}...")

        response = session.get(url, timeout=30)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, "html.parser")

        books = soup.find_all("article", class_="product_pod")

        for book in books:
            title = book.h3.a["title"]

            price = book.find(
                "p", class_="price_color"
            ).get_text(strip=True)

            rating = book.find(
                "p", class_="star-rating"
            )["class"][1]

            availability = book.find(
                "p", class_="instock availability"
            ).get_text(strip=True)

            book_link = book.h3.a["href"]
            book_url = urljoin(url, book_link)

            all_books.append({
                "Book_Name": title,
                "Price": price,
                "Rating": rating,
                "Availability": availability,
                "Book_URL": book_url
            })

        # Save progress after every page
        df = pd.DataFrame(all_books)
        df.to_csv(
            "all_books.csv",
            index=False,
            encoding="utf-8-sig"
        )

        print(f"Page {page_number} completed. Books collected: {len(all_books)}")

        next_page = soup.find("li", class_="next")

        if next_page:
            next_link = next_page.a["href"]
            url = urljoin(url, next_link)
            page_number += 1
            time.sleep(2)
        else:
            url = None

    print("\nSCRAPING COMPLETED!")
    print("Total Pages Scraped:", page_number)
    print("Total Books Collected:", len(all_books))
    print("\nFirst 5 Records:")
    print(df.head())
    print("\nDataset Shape:", df.shape)

except requests.exceptions.RequestException as error:
    print("\nA network error occurred:", error)
    print("Collected data has been saved in all_books.csv")
    print("You can run the scraper again.")

finally:
    session.close()
