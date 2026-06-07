import pandas as pd
import matplotlib.pyplot as plt


def show_conversion_chart():

    try:

        df = pd.read_csv("data/history.csv")

        if df.empty:
            print("No data available")
            return

        plt.figure(figsize=(10, 5))

        plt.plot(df.index, df["Result"])

        plt.title(
            "Currency Conversion Trend"
        )

        plt.xlabel("Conversion Number")
        plt.ylabel("Result")

        plt.grid(True)

        plt.show()

    except Exception as e:
        print(e)