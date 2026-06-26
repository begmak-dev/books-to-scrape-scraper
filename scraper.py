import requests
from lxml import html
from urllib.parse import urljoin

from config import BASE_URL, LINKS_FILE, HEADERS
import logging


def parsing_urls():

    n_page = 1
    n_books = 1

    with open(LINKS_FILE, "w", encoding="utf-8") as file:

        while True:

            url = f"{BASE_URL}page-{n_page}.html"

            response = requests.get(url, headers=HEADERS)

            if response.status_code != 200:
                logging.info(f"Page {n_page} has ended")
                print(f"Page {n_page} has ended")
                break

            logging.info(f"Parsing page {n_page}")
            print(f"Parsing page {n_page}")

            tree = html.fromstring(response.content)

            elements = tree.xpath("//article//h3/a")

            for el in elements:

                link = el.get("href")

                full_url = urljoin(BASE_URL, link)

                file.write(full_url + "\n")

                logging.info(f"Book {n_books}: {full_url}")
                print(f"Book {n_books}: {full_url}")

                n_books += 1

            n_page += 1

