import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "http://books.toscrape.com/catalogue/page-{}.html"
books_data = []

for page in range(1,6):
    url = base_url.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text,"html.parser")

    for book in soup.find_all("article", class_="product_pod"):
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        availability = book.find("p", class_="instock availability").text.strip()
        rating = book.p["class"][1]

        books_data.append({
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating
        })

df = pd.DataFrame(books_data)
df.to_csv("books_dataset.csv", index=False)
print(df.head())
print("Total Books Scraped:", len(df))
