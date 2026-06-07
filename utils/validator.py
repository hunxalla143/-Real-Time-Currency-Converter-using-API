def validate_currency(code):

    if len(code) != 3:
        raise ValueError(
            "Currency code must be 3 letters"
        )

    return code.upper()


def validate_amount(amount):

    amount = float(amount)

    if amount <= 0:
        raise ValueError(
            "Amount must be positive"
        )

    return amount