# Books to Scrape – Web Scraper

This project collects book data from the demo website https://books.toscrape.com.  
The scraper iterates through all pages and stores the data in a CSV file that can be opened in Excel or further processed programmatically.

## Features

- Handles pagination across all book pages
- Extracts the following fields for each book:
  - **Title**
  - **Price** (numeric, without currency symbol)
  - **Page** (page number where the book was found)
  - **Availability** (e.g. `In stock`)
  - **Rating** (`One`–`Five`, based on the star rating on the website)
- Writes the results to a UTF‑8 encoded CSV file in the `data/` folder
- Converts the CSV to an Excel file for convenient use in Excel

## How it works

- Sends HTTP requests to `books.toscrape.com` using the `requests` library.
- Parses the HTML responses with `BeautifulSoup` and locates each book inside `article.product_pod` elements.
- For each book it extracts:
  - the title from the `<h3><a title="...">` attribute
  - the price from `<p class="price_color">`, then removes the `£` symbol so that `Price` can be handled as a numeric value
  - the availability from `<p class="instock availability">`
  - the rating from the CSS class on `<p class="star-rating">` (e.g. `star-rating Three`)
- Follows the “Next” link (`<li class="next"><a ...>`) using `urljoin` to handle pagination across all pages.[web:298]
- Writes all collected records into `data/books_scraped_sample.csv` using Python’s built‑in `csv` module.
- After scraping, reads the CSV with `pandas`, converts the `Price` column to `float`, and writes an Excel file `data/books_scraped_sample.xlsx` so the data can be sorted, filtered and formatted easily in Excel.

## Project structure

Example structure of the project folder:

books_scraper/
├─ data/
│ ├─ books_scraped_sample.csv
│ └─ books_scraped_sample.xlsx
├─ screenshots/
│ ├─ books_excel_view.png
| └─books_csv_view.png
├─ scraper.py
└─ README.md

*(File and folder names can be adjusted to your own setup, but this is what the current script uses.)*

## Requirements

- Python 3.x

Python packages:

- `requests`
- `beautifulsoup4`
- `pandas`
- `openpyxl` (Excel writer engine used by pandas)

Install the required packages:

pip install requests beautifulsoup4 pandas openpyxl

## Usage

Run the scraper from the project folder:

scraper.py

This will:

1. Scrape all books from `https://books.toscrape.com` across all pages.
2. Create `data/books_scraped_sample.csv` with columns:  
   `Title, Price, Page, Availability, Rating`.  
3. Convert the CSV to `data/books_scraped_sample.xlsx` so that the `Price` column is directly recognized as numeric and can be formatted, filtered and sorted in Excel.

You can then:

- open `data/books_scraped_sample.xlsx` directly in Excel, or  
- import `data/books_scraped_sample.csv` into other tools for further analysis.

## Excel output

The raw data is stored as a CSV file (`data/books_scraped_sample.csv`).  
For convenient use in Excel, the script automatically generates an `.xlsx` file (`data/books_scraped_sample.xlsx`) so that the `Price` column is treated as numeric and the data can be filtered, sorted and aggregated without extra steps.

## Possible use cases

- Demonstrating basic web scraping skills (requests + BeautifulSoup + pagination) to potential clients or employers
- Creating product or price lists from simple e‑commerce sites
- Providing clients with ready‑to‑use CSV/Excel files for further analysis
- Serving as a starting point for more advanced scraping and data analysis projects.