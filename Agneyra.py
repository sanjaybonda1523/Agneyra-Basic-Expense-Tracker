import csv
from datetime import datetime
import os

FILE_NAME = "expenses.csv"

# ------------------ File Initialization ------------------
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount"])

# ------------------ Add Expense ------------------
def add_expense():
    try:
        amount = float(input("Enter amount: ₹"))
        if amount <= 0:
            print(" Amount must be positive")
            return

        category = input("Enter category (Food/Travel/etc): ").strip()
        if not category:
            print(" Category cannot be empty")
            return

        date = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
        if date == "":
            date = datetime.now().strftime("%Y-%m-%d")
        else:
            datetime.strptime(date, "%Y-%m-%d")

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date, category, amount])

        print(" Expense added successfully!")

    except ValueError:
        print(" Invalid input")

# ------------------ Read Expenses ------------------
def read_expenses():
    expenses = []
    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            expenses.append({
                "date": row["Date"],
                "category": row["Category"],
                "amount": float(row["Amount"])
            })
    return expenses

# ------------------ Total Expense ------------------
def total_expense():
    expenses = read_expenses()
    total = sum(e["amount"] for e in expenses)
    print(f" Total Expense: ₹{total}")

# ------------------ Category Wise ------------------
def category_wise_total():
    expenses = read_expenses()
    category_sum = {}

    for e in expenses:
        category_sum[e["category"]] = category_sum.get(e["category"], 0) + e["amount"]

    print("\n Category-wise Expense:")
    for cat, amt in category_sum.items():
        print(f"{cat}: ₹{amt}")

# ------------------ Insights ------------------
def show_insights():
    expenses = read_expenses()
    if not expenses:
        print("No data available")
        return

    category_sum = {}
    daily_sum = {}

    for e in expenses:
        category_sum[e["category"]] = category_sum.get(e["category"], 0) + e["amount"]
        daily_sum[e["date"]] = daily_sum.get(e["date"], 0) + e["amount"]

    highest_category = max(category_sum, key=category_sum.get)

    print("\n Insights:")
    print(f" Highest Spending Category: {highest_category}")
    print("\n Daily Totals:")
    for date, amt in daily_sum.items():
        print(f"{date}: ₹{amt}")

# ------------------ Menu ------------------
def menu():
    initialize_file()
    while True:
        print("\n====== EXPENSE TRACKER ======")
        print("1. Add Expense")
        print("2. Show Total Expense")
        print("3. Category-wise Expense")
        print("4. Show Insights")
        print("5. Exit")

        choice = input("Choose option (1-5): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            total_expense()
        elif choice == "3":
            category_wise_total()
        elif choice == "4":
            show_insights()
        elif choice == "5":
            print(" Thank you for using Expense Tracker")
            break
        else:
            print(" Invalid choice")

# ------------------ Run Program ------------------
menu()