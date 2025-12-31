import csv
import os
from datetime import datetime
from typing import List, Dict

CSV_FILE = "expenses.csv"

def init_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['date', 'category', 'amount'])

def add_expense(date: str, category: str, amount: float):
    with open(CSV_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([date, category, amount])
    print(f"Added: {category} ₹{amount:.2f} on {date}")

def load_expenses() -> List[Dict]:
    expenses = []
    try:
        with open(CSV_FILE, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                row['amount'] = float(row['amount'])
                expenses.append(row)
    except FileNotFoundError:
        pass
    return expenses

def show_report(expenses: List[Dict]):
    if not expenses:
        print("No expenses yet!")
        return
    
    total = sum(e['amount'] for e in expenses)
    print(f"\n=== EXPENSE REPORT ===")
    print(f"Total spent: ₹{total:.2f}")
    
    categories = {}
    for e in expenses:
        cat = e['category']
        categories[cat] = categories.get(cat, 0) + e['amount']
    
    print("\nBy category:")
    for cat, amt in sorted(categories.items(), key=lambda x: x[1], reverse=True):
        print(f"  {cat}: ₹{amt:.2f}")

def filter_category(expenses: List[Dict], category: str):
    filtered = [e for e in expenses if e['category'].lower() == category.lower()]
    total = sum(e['amount'] for e in filtered)
    print(f"\n{category} expenses: ₹{total:.2f}")
    for e in filtered[-5:]:  # Last 5
        print(f"  {e['date']}: ₹{e['amount']:.2f}")

def main():
    init_csv()
    expenses = load_expenses()
    
    print("=== Expense Logger CLI ===")
    print("Commands: add, report, filter <category>, quit")
    
    while True:
        cmd = input("\n> ").strip().lower()
        
        if cmd == "quit":
            break
        elif cmd == "report":
            show_report(expenses)
        elif cmd == "add":
            date = input("Date (YYYY-MM-DD): ").strip()
            category = input("Category (food/transport/etc): ").strip()
            try:
                amount = float(input("Amount: ₹").strip())
                add_expense(date, category, amount)
                expenses = load_expenses()  # Reload
            except ValueError:
                print("Invalid amount!")
        elif cmd.startswith("filter "):
            category = cmd[7:].strip()
            if category:
                filter_category(expenses, category)
            else:
                print("Usage: filter food")
        else:
            print("Unknown command. Try: add, report, filter food, quit")

if __name__ == "__main__":
    main()
