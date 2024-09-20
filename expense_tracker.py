# Simple Expense Tracker with Tkinter
# Chunmay Aditya

import tkinter as tk
from tkinter import messagebox

expenses = []

def add_expense():
    item = entry_item.get()
    cost = entry_cost.get()

    if item and cost:
        try:
            cost = float(cost)
            expenses.append((item, cost))
            update_listbox()
            entry_item.delete(0, tk.END)
            entry_cost.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Invalid Input", "Cost must be a number")
    else:
        messagebox.showerror("Input Error", "Please fill both fields")

def update_listbox():
    listbox.delete(0, tk.END)
    total = 0
    for item, cost in expenses:
        listbox.insert(tk.END, f"{item} - ₹{cost}")
        total += cost
    label_total.config(text=f"Total: ₹{total}")

# Tkinter setup
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("300x400")

label_item = tk.Label(root, text="Item:")
label_item.pack()
entry_item = tk.Entry(root)
entry_item.pack()

label_cost = tk.Label(root, text="Cost (₹):")
label_cost.pack()
entry_cost = tk.Entry(root)
entry_cost.pack()

btn_add = tk.Button(root, text="Add Expense", command=add_expense)
btn_add.pack()

listbox = tk.Listbox(root)
listbox.pack(fill=tk.BOTH, expand=True)

label_total = tk.Label(root, text="Total: ₹0", font=("Arial", 12, "bold"))
label_total.pack()

root.mainloop()
