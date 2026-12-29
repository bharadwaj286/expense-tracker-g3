import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"

def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

def add_expense(expenses):
    title = input("Enter expense name (e.g., Coffee, Groceries): ").strip()
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    category = input("Enter category (e.g., Food, Travel, Bills): ").strip() or "General"
    date = datetime.now().strftime("%Y-%m-%d %H:%M")

    expenses.append({
        "title": title,
        "amount": amount,
        "category": category,
        "date": date
    })
    save_expenses(expenses)
    print(f"Added: {title} (${amount:.2f}) under {category}.\n")

def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.\n")
        return

    print("\n--- Your Expenses ---")
    total = 0
    for idx, item in enumerate(expenses, start=1):
        print(f"{idx}. {item['date']} | {item['title']} ({item['category']}) - ${item['amount']:.2f}")
        total += item['amount']
    print(f"---------------------\nTotal Spent: ${total:.2f}\n")

def main():
    expenses = load_expenses()
    while True:
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.\n")

if __name__ == "__main__":
    main()
