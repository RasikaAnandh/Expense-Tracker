import csv
import os
from datetime import datetime

DATA_FILE = "expenses.csv"
HEADER = ["date", "category", "amount", "notes"]

def ensure_datafile():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(HEADER)

def add_expense():
    date_str = input("Date (YYYY-MM-DD) [leave empty for today]: ").strip()
    if not date_str:
        date_str = datetime.today().strftime("%Y-%m-%d")
    else:
        # basic validation
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD.")
            return

    category = input("Category (e.g. Food, Travel): ").strip()
    amount_str = input("Amount: ").strip()
    try:
        amount = float(amount_str)
    except ValueError:
        print("Amount should be a number.")
        return
    notes = input("Notes (optional): ").strip()

    with open(DATA_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date_str, category, amount, notes])
    print("Expense added.")

def view_expenses():
    with open(DATA_FILE, newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        if not rows:
            print("No expenses yet.")
            return
        print(f"{'Date':12} {'Category':12} {'Amount':>8}  Notes")
        print("-"*50)
        for r in rows:
            print(f"{r['date']:12} {r['category']:12} {float(r['amount']):8.2f}  {r['notes']}")
        print("-"*50)

def summary_total_and_by_category():
    totals = {}
    total = 0.0
    with open(DATA_FILE, newline="") as f:
        reader = csv.DictReader(f)
        for r in reader:
            amt = float(r["amount"])
            cat = r["category"] or "Uncategorized"
            total += amt
            totals[cat] = totals.get(cat, 0.0) + amt
    print(f"Total spent: {total:.2f}")
    print("By category:")
    for c, a in totals.items():
        print(f"  {c:12} : {a:.2f}")

def search_by_month():
    month = input("Enter month (YYYY-MM): ").strip()
    try:
        datetime.strptime(month + "-01", "%Y-%m-%d")
    except ValueError:
        print("Invalid month format. Use YYYY-MM")
        return
    found = False
    with open(DATA_FILE, newline="") as f:
        reader = csv.DictReader(f)
        for r in reader:
            if r["date"].startswith(month):
                if not found:
                    print(f"{'Date':12} {'Category':12} {'Amount':>8}  Notes")
                    print("-"*50)
                found = True
                print(f"{r['date']:12} {r['category']:12} {float(r['amount']):8.2f}  {r['notes']}")
    if not found:
        print("No expenses in that month.")

def menu():
    ensure_datafile()
    while True:
        print("\nExpense Tracker - Menu")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Summary (total & by category)")
        print("4. Search by month")
        print("5. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            summary_total_and_by_category()
        elif choice == "4":
            search_by_month()
        elif choice == "5":
            print("Bye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    menu()

