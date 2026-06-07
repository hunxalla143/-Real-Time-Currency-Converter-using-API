import json
import csv
import os

from config import (
    HISTORY_JSON,
    HISTORY_CSV,
    FAVORITES_FILE
)


class Storage:

    @staticmethod
    def save_history(record):

        history = Storage.load_history()

        history.append(record)

        with open(HISTORY_JSON, "w") as f:
            json.dump(history, f, indent=4)

        file_exists = os.path.isfile(HISTORY_CSV)

        with open(HISTORY_CSV, "a", newline="") as f:

            writer = csv.DictWriter(
                f,
                fieldnames=record.keys()
            )

            if not file_exists:
                writer.writeheader()

            writer.writerow(record)

    @staticmethod
    def load_history():

        if not os.path.exists(HISTORY_JSON):
            return []

        try:
            with open(HISTORY_JSON, "r") as f:

                content = f.read().strip()

                if not content:
                    return []

                return json.loads(content)

        except Exception:
            return []

    @staticmethod
    def add_favorite(currency):

        currency = currency.upper()

        favorites = Storage.load_favorites()

        if currency not in favorites:
            favorites.append(currency)

        with open(FAVORITES_FILE, "w") as f:
            json.dump(favorites, f, indent=4)

        print(f"{currency} added to favorites.")

    @staticmethod
    def load_favorites():

        if not os.path.exists(FAVORITES_FILE):
            return []

        try:
            with open(FAVORITES_FILE, "r") as f:

                content = f.read().strip()

                if not content:
                    return []

                return json.loads(content)

        except Exception:
            return []