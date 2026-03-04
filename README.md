# 📚 Book Scraper

A Python web scraper that extracts book titles and prices from 
[books.toscrape.com](http://books.toscrape.com/) using BeautifulSoup.

## Features
- Scrapes all 1000 books across 50 pages
- Displays data in a clean, readable table format
- Option to save scraped data to a CSV file
- Error handling for HTTP requests and connection issues

## Libraries Used
- `requests` - To make HTTP requests to the website
- `beautifulsoup4` - To parse and extract data from HTML

## How to Run

1. Install dependencies:
   pip install requests beautifulsoup4

2. Run the script:
   python3 scraper.py

3. View the results and choose to save as CSV when prompted
