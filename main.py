import csv
from pathlib import Path

data_path = Path("data/expenses.csv")


def load_expenses(path):
    expenses = []
    with open(path, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            expenses.append({
                "date": row["date"].strip(),
                "category": row["category"].strip(),
                "description": row["description"].strip(),
                "amount": float(row["amount"]),
            })
    return expenses


def total_spent(expenses):
    return sum(item["amount"] for item in expenses)


def totals_by_category(expenses):
    totals = {}
    for item in expenses:
        cat = item["category"]
        totals[cat] = totals.get(cat, 0.0) + item["amount"]
    return totals


def biggest_expense(expenses):
    if not expenses:
        return None
    return max(expenses, key=lambda item: item["amount"])


def show_all_expenses(expenses):
    print("\nAll Expenses:")
    print(f"{'Date':<12} {'Category':<15} {'Description':<30} {'Amount':>10}")
    print("-" * 71)
    for item in expenses:
        print(f"{item['date']:<12} {item['category']:<15} {item['description']:<30} ${item['amount']:>9.2f}")
    print("-" * 71)
    print(f"{'Total spent:':<59} ${total_spent(expenses):>9.2f}")


def show_totals_by_category(expenses):
    totals = totals_by_category(expenses)
    print("\nTotals by Category:")
    print(f"{'Category':<15} {'Total Amount':>12}")
    print("-" * 29)
    for category, total in totals.items():
        print(f"{category:<15} ${total:>11.2f}")
    print("-" * 29)
    print(f"{'Total spent:':<15} ${total_spent(expenses):>11.2f}")


def show_biggest_expense(expenses):
    top = biggest_expense(expenses)
    print("\nBiggest Expense")
    if not top:
        print("No expenses found.")
        return
    print(f"Date        : {top['date']}")
    print(f"Category    : {top['category']}")
    print(f"Description : {top['description']}")
    print(f"Amount      : ${top['amount']:.2f}")


def main():
    expenses = load_expenses(data_path)
    while True:
        print("\n=== PyAnalytics Expense Tracker (Week 1) ===")
        print("1) Show all")
        print("2) Totals by category")
        print("3) Biggest expense")
        print("4) Quit")

        choice = input("Choose the option (1-4): ").strip()
        if choice == "1":
            show_all_expenses(expenses)
        elif choice == "2":
            show_totals_by_category(expenses)
        elif choice == "3":
            show_biggest_expense(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose a valid option (1-4).")


if __name__ == "__main__":
    main()