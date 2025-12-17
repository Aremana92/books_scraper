from bs4 import BeautifulSoup
import requests
import csv
import pandas as pd 
from urllib.parse import urljoin

base_url = "https://books.toscrape.com"
url = base_url
page = 1

with open("books_scraped_sample.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f, delimiter=",")
    writer.writerow(["Title", "Price", "Page", "Availability", "Rating"])

    while True:
        response = requests.get(url)
        response.encoding = ("utf-8")
        print(f"\nPage: {page}")
        
        if response.status_code != 200:
            print("Failure to load Page!")
            break

        soup = BeautifulSoup(response.text, "html.parser")
        books = soup.find_all("article", class_="product_pod")

        for book in books:

            h3 = book.find("h3")
            a = h3.find("a") if h3 else None

            title = a.get("title") 

            price_tag = book.find("p", class_="price_color")
            price = price_tag.get_text(strip=True) if price_tag else "N/A"
            price_clean = price.replace("£", "")
            

            stocks = book.find("p", "instock availability")
            if stocks:
                stock = stocks.get_text(strip=True)
            else:
                stock = "X"

            ratings = book.find("p", class_="star-rating")
            rating = "N/A"
            if ratings and ratings.has_attr("class"):
                classes = ratings["class"]
                for c in classes:
                    if c != "star-rating":
                        rating = c
                        break

            print(title, price_clean, page, stock, rating)

            writer.writerow([title, price_clean, page, stock, rating])  

        next_link = soup.select_one("li.next a")
        if next_link:
            link = next_link.get("href")
            url = urljoin(url, link)
            page += 1
        else:
            break

excel = pd.read_csv("books_scraped_sample.csv")
excel["Price"] = excel["Price"].astype(float)
excel.to_excel("books_scraped_sample.xlsx")