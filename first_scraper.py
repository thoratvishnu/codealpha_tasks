
import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

# Find all book containers
books = soup.find_all("article", class_="product_pod")

print("Total Books Found:", len(books))
print("\nBOOK DETAILS")
print("-" * 50)

# Extract details from each book
for book in books:

    # Extract book title
    title = book.h3.a["title"]

    # Extract book price
    price = book.find("p", class_="price_color").text.replace("Â", "")

    # Extract availability
    availability = book.find(
        "p", class_="instock availability"
    ).text.strip()

    print("Book Name:", title)
    print("Price:", price)
    print("Availability:", availability)
    print("-" * 50)
