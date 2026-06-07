from tabulate import tabulate


def show_rates(rates):

    table = []

    for code, value in sorted(rates.items()):
        table.append([code, value])

    print(
        tabulate(
            table,
            headers=["Currency", "Rate"],
            tablefmt="grid"
        )
    )


def show_history(history):

    if not history:
        print("\nNo History Available")
        return

    table = []

    for item in history:
        table.append(list(item.values()))

    print(
        tabulate(
            table,
            headers=history[0].keys(),
            tablefmt="fancy_grid"
        )
    )