import csv
import pandas as pd
from datetime import datetime

FILE = "data/expenses.csv"

def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category (Food, Travel, etc): ")
    amount = float(input("Enter amount: "))

    with open(FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount])

    print("Expense added successfully!")

def view_expenses():
    df = pd.read_csv(FILE)
    print("\nAll Expenses:\n", df)

def total_expense():
    df = pd.read_csv(FILE)
    print("\nTotal Expense:", df["amount"].sum())

def category_analysis():
    df = pd.read_csv(FILE)
    print("\nCategory-wise Spending:")
    print(df.groupby("category")["amount"].sum())

def menu():
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Category Analysis")
    print("0. Exit")

while True:
    menu()
    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        category_analysis()
    elif choice == "0":
        break
    else:
        print("Invalid choice")