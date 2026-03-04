import requests
from bs4 import BeautifulSoup
import csv
import os

BASE_URL = "http://books.toscrape.com/catalogue/"
START_URL = "http://books.toscrape.com/catalogue/page-1.html"


def scrape_books():
    books = []
    url = START_URL
    page = 1

    while url:
        print(f"Scraping page {page}...")

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # Raises error for 4xx/5xx status codes
        except requests.exceptions.ConnectionError:
            print("❌ Connection error. Check your internet connection.")
            break
        except requests.exceptions.Timeout:
            print("❌ Request timed out.")
            break
        except requests.exceptions.HTTPError as e:
            print(f"❌ HTTP error: {e}")
            break

        soup = BeautifulSoup(response.text, "html.parser")
        book_list = soup.find_all("article", class_="product_pod")

        for book in book_list:
            title = book.h3.a["title"]
            price = book.find("p", class_="price_color").text.strip()
            books.append({"Title": title, "Price": price})

        # Check for next page
        next_btn = soup.find("li", class_="next")
        if next_btn:
            next_page = next_btn.a["href"]
            url = BASE_URL + next_page
            page += 1
        else:
            url = None

    return books


def print_books(books):
    print("\n" + "=" * 60)
    print(f"{'#':<5} {'Title':<45} {'Price':<10}")
    print("=" * 60)
    for i, book in enumerate(books, 1):
        title = book["Title"][:43] + ".." if len(book["Title"]) > 43 else book["Title"]
        print(f"{i:<5} {title:<45} {book['Price']:<10}")
    print("=" * 60)
    print(f"Total books scraped: {len(books)}")


def save_to_csv(books, filename="books.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["Title", "Price"])
        writer.writeheader()
        writer.writerows(books)
    print(f"\n✅ Data saved to '{filename}'")


if __name__ == "__main__":
    print("🔍 Starting scraper for books.toscrape.com...\n")
    books = scrape_books()

    if books:
        print_books(books)

        # Ask user if they want to save to CSV
        save = input("\n💾 Save to CSV? (yes/no): ").strip().lower()
        if save in ["yes", "y"]:
            save_to_csv(books)
    else:
        print("No books found.")
