import requests
from lxml import html
import re

from config import LINKS_FILE, HEADERS
from storage import load_existing_books, save_books
import logging


def get_last_processed_url(existing_books):

    if not existing_books:
        return None

    return existing_books[-1]["url"]


def parsing_info():

    books_data = load_existing_books()

    last_url = get_last_processed_url(books_data)

    logging.info(f"Last processed link: {last_url}")
    print(f"Last processed link: {last_url}")

    with open(LINKS_FILE, "r", encoding="utf-8") as file:
        links = [line.strip() for line in file]

    start_index = 0

    if last_url and last_url in links:
        start_index = links.index(last_url) + 1

    logging.info(f"Continue from index: {start_index}")
    print(f"Continue from index: {start_index}")

    for n, link in enumerate(links[start_index:], start=start_index + 1):

        logging.info(f"Processing book {n}")
        print(f"Processing book {n}")

        response = requests.get(link, headers=HEADERS)

        if response.status_code != 200:
            logging.error(f"Error {response.status_code}: {link}")
            print(f"Error {response.status_code}: {link}")
            continue

        tree = html.fromstring(response.content)

        title = tree.xpath(
            "//div[contains(@class, 'product_main')]/h1/text()"
        )[0]

        price = tree.xpath(
            "//p[@class='price_color']/text()"
        )[0]
        price = float(price.replace("£", ""))

        rating_class = tree.xpath(
            "//p[contains(@class, 'star-rating')]/@class"
        )[0]

        rating_word = rating_class.split()[-1]

        ratings = {
            "One": 1,
            "Two": 2,
            "Three": 3,
            "Four": 4,
            "Five": 5
        }

        rating = ratings[rating_word]

        category = tree.xpath(
            "//ul[@class='breadcrumb']/li[3]/a/text()"
        )[0]

        upc = tree.xpath(
            "//table//tr[1]/td/text()"
        )[0]

        availability = tree.xpath(
            "normalize-space(//p[contains(@class, 'availability')])"
        )
        match = re.search(r"\((\d+) available\)", availability)

        stock_count = int(match.group(1)) if match else 0

        book_data = {
            "title": title,
            "price (£)": price,
            "rating": rating,
            "category": category,
            "upc": upc,
            "stock_count": stock_count,
            "url": link
        }

        books_data.append(book_data)

        save_books(books_data)

        logging.info(f"Book saved: {title}\n")
        print(f"Book saved: {title}\n")

