# BooksToScrape Scraper

This project scrapes book information from BooksToScrape, collects all product URLs, extracts detailed information about each book, and exports the data to JSON and Excel formats. The scraper also supports automatic resume after interruption and includes logging and CLI support.

## Project Preview

### Project Structure

* scraper.py — collects book URLs
* parser.py — extracts book data
* storage.py — saves data
* config.py — project settings
* logger_config.py — logging configuration
* main.py — entry point

![Project Structure](screenshots/project_structure.png)

### Excel Output

![Excel Output](screenshots/excel_result.png)

## Features

* URL collection from all catalogue pages
* Book data extraction
* Incremental saving
* Resume after interruption
* JSON export
* Excel export
* Logging system
* CLI support
* Separate scraping and parsing modes

## Technologies

* Python
* Requests
* lxml
* Pandas
* OpenPyXL
* Logging
* Argparse (CLI)

## Output

The scraper generates:

* data/links.txt — all collected book URLs
* data/books.json — parsed book data in JSON format
* data/books.xlsx — parsed book data in Excel format
* logs/scarper.log — execution log

## Example JSON

```json
    {
        "title": "1,000 Places to See Before You Die",
        "price (£)": 26.08,
        "rating": 5,
        "category": "Travel",
        "upc": "228ba5e7577e1d49",
        "stock_count": 1,
        "url": "https://books.toscrape.com/catalogue/1000-places-to-see-before-you-die_1/index.html"
    }
```
## Installation

pip install -r requirements.txt

## Usage

* Run the full scraping process: python main.py --mode full

* Collect book URLs only: python main.py --mode scrape

* Parse book information from existing links: python main.py --mode parse

## Resume Support

If the scraper is interrupted, it can continue from the last processed book without losing previously collected data.
