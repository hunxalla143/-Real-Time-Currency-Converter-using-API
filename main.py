from datetime import datetime

from services.api_service import CurrencyAPI
from services.converter import CurrencyConverter
from services.storage import Storage

from utils.validator import (
    validate_currency,
    validate_amount
)

from utils.display import (
    show_rates,
    show_history
)

from utils.charts import show_conversion_chart


def convert_currency():

    try:

        base = validate_currency(
            input("Base Currency: ")
        )

        target = validate_currency(
            input("Target Currency: ")
        )

        amount = validate_amount(
            input("Amount: ")
        )

        data = CurrencyAPI.fetch_rates(base)

        rate, result = CurrencyConverter.convert(
            data,
            target,
            amount
        )

        print("\n===== RESULT =====")
        print(f"Rate : {rate}")
        print(f"{amount} {base}")
        print(f"= {result:.2f} {target}")

        record = {
            "Timestamp":
                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
            "From": base,
            "To": target,
            "Amount": amount,
            "Rate": rate,
            "Result": round(result, 2)
        }

        Storage.save_history(record)

    except Exception as e:
        print(f"Error: {e}")


def multi_currency():

    try:

        base = input(
            "Base Currency: "
        ).upper()

        amount = float(
            input("Amount: ")
        )

        data = CurrencyAPI.fetch_rates(base)

        targets = input(
            "Currencies (EUR,PKR,GBP): "
        ).split(",")

        print()

        for cur in targets:

            cur = cur.strip().upper()

            rate, result = (
                CurrencyConverter.convert(
                    data,
                    cur,
                    amount
                )
            )

            print(
                f"{amount} {base}"
                f" = {result:.2f} {cur}"
            )

    except Exception as e:
        print(e)


def view_rates():

    try:

        base = input(
            "Base Currency: "
        ).upper()

        data = CurrencyAPI.fetch_rates(base)

        show_rates(data["rates"])

    except Exception as e:
        print(e)


def favorites_menu():

    print("\n1. Add Favorite")
    print("2. View Favorites")

    choice = input("Choice: ")

    if choice == "1":

        cur = input(
            "Currency: "
        ).upper()

        Storage.add_favorite(cur)

        print("Added")

    elif choice == "2":

        print(
            Storage.load_favorites()
        )


def menu():

    while True:

        print("\n" + "=" * 50)

        print("REAL-TIME CURRENCY CONVERTER")

        print("=" * 50)

        print("1. Convert Currency")
        print("2. Multi Currency Convert")
        print("3. View Exchange Rates")
        print("4. View History")
        print("5. Favorites")
        print("6. Conversion Chart")
        print("7. Exit")

        choice = input("\nSelect: ")

        if choice == "1":
            convert_currency()

        elif choice == "2":
            multi_currency()

        elif choice == "3":
            view_rates()

        elif choice == "4":
            show_history(
                Storage.load_history()
            )

        elif choice == "5":
            favorites_menu()

        elif choice == "6":
            show_conversion_chart()

        elif choice == "7":
            print("Goodbye")
            break

        else:
            print("Invalid Choice")


if __name__ == "__main__":
    menu()