import tkinter as tk
from tkinter import messagebox
import csv
from datetime import datetime

DATA_FILE = "expenses.csv"

def add_expense_gui():
    date = date_entry.get().strip()
    if not date:
        date = datetime.today().strftime("%Y-%m-%d")
    category = category_entry.get().strip()
    amount = amount_entry.get().strip()
    notes = notes_entry.get().strip()

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Error", "Amount must be numeric.")
        return

    with open(DATA_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, category, amount, notes])

    messagebox.showinfo("Success", "Expense added!")
    date_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    notes_entry.delete(0, tk.END)

root = tk.Tk()
root.title("Expense Tracker")

tk.Label(root, text="Date (YYYY-MM-DD):").grid(row=0, column=0, padx=5, pady=5)
date_entry = tk.Entry(root)
date_entry.grid(row=0, column=1)

tk.Label(root, text="Category:").grid(row=1, column=0)
category_entry = tk.Entry(root)
category_entry.grid(row=1, column=1)

tk.Label(root, text="Amount:").grid(row=2, column=0)
amount_entry = tk.Entry(root)
amount_entry.grid(row=2, column=1)

tk.Label(root, text="Notes:").grid(row=3, column=0)
notes_entry = tk.Entry(root)
notes_entry.grid(row=3, column=1)

add_button = tk.Button(root, text="Add Expense", command=add_expense_gui)
add_button.grid(row=4, column=0, columnspan=2, pady=10)

root.mainloop()

