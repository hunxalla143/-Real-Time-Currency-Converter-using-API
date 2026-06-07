class CurrencyConverter:

    @staticmethod
    def convert(data, target_currency, amount):

        rates = data["rates"]

        target_currency = target_currency.upper()

        if target_currency not in rates:
            raise ValueError("Currency not supported")

        rate = rates[target_currency]

        result = amount * rate

        return rate, result