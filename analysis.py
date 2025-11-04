import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = "expenses.csv"

def load_data():
    df = pd.read_csv(DATA_FILE, parse_dates=["date"])
    return df

def summary_with_pandas():
    df = load_data()
    total = df["amount"].sum()
    by_cat = df.groupby("category")["amount"].sum().sort_values(ascending=False)
    print(f"Total spent: {total:.2f}")
    print("By category:")
    print(by_cat)

def plot_by_category():
    df = load_data()
    by_cat = df.groupby("category")["amount"].sum()
    if by_cat.empty:
        print("No data to plot.")
        return
    by_cat.plot(kind="bar", title="Expenses by Category")
    plt.ylabel("Amount")
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    summary_with_pandas()
    plot_by_category()
