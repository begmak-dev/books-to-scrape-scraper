import json
import os
import pandas as pd

from config import BOOKS_FILE, EXCEL_FILE


def load_existing_books():

    if not os.path.exists(BOOKS_FILE):
        return []

    if os.path.getsize(BOOKS_FILE) == 0:
        return []

    with open(BOOKS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_books(books_data):


    with open(BOOKS_FILE, "w", encoding="utf-8") as json_file:

        json.dump(
            books_data,
            json_file,
            indent=4,
            ensure_ascii=False
        )

    df = pd.DataFrame(books_data)

    df.to_excel(
        EXCEL_FILE,
        index=False
    )