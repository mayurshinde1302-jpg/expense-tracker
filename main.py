import csv
from pathlib import Path
from collections import defaultdict
from datetime import date

DATA_FILE = Path("data/expenses.csv")
FIELDS = ["date", "category", "description", "amount"]


def ensure_data_file():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
            csv.DictWriter(file, fieldnames=FIELDS).writeheader()


def load_expenses():
    ensure_data_file()
    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def add_expense():
    category = input("Category: ").strip()
    description = input("Description: ").strip()
    try:
        amount = float(input("Amount: "))
        if amount <= 0:
            raise ValueError
    except ValueError:
        print("Enter an amount greater than zero.")
        return

    row = {
        "date": date.today().isoformat(),
        "category": category,
        "description": description,
        "amount": f"{amount:.2f}",
    }
    with DATA_FILE.open("a", newline="", encoding="utf-8") as file:
        csv.DictWriter(file, fieldnames=FIELDS).writerow(row)
    print("Expense saved.")


def list_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses recorded.")
        return
    for item in expenses:
        print(
            f'{item["date"]} | {item["category"]} | '
            f'{item["description"]} | Rs. {float(item["amount"]):.2f}'
        )


def show_summary():
    totals = defaultdict(float)
    for item in load_expenses():
        totals[item["category"]] += float(item["amount"])

    if not totals:
        print("No expenses to summarize.")
        return

    print("\nSpending by category:")
    for category, total in sorted(totals.items()):
        print(f"{category}: Rs. {total:.2f}")
    print(f"Total: Rs. {sum(totals.values()):.2f}")


def main():
    ensure_data_file()
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add expense")
        print("2. List expenses")
        print("3. Show summary")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            list_expenses()
        elif choice == "3":
            show_summary()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
