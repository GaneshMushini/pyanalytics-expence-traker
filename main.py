from storage import DATA_PATH, REPORT_PATH, append_expense, export_report, load_expenses
from tracker import Expense, ExpenseTracker


def print_table_header():
    print(f"{'Date':<12} {'Category':<15} {'Description':<30} {'Amount':>10}")
    print("-" * 70)


def show_all_expenses(tracker):
    print("\nAll Expenses:")
    if not tracker.expenses:
        print("No expenses found.")
        return

    print_table_header()
    for item in tracker.expenses:
        print(item)
    print("-" * 70)
    print(f"{'Total spent:':<59} ${tracker.total_spent():>9.2f}")


def show_totals_by_category(tracker):
    totals = tracker.totals_by_category()
    print("\nTotals by Category:")
    if not totals:
        print("No expenses found.")
        return

    print(f"{'Category':<15} {'Total Amount':>12}")
    print("-" * 28)
    for category, total in totals.items():
        print(f"{category:<15} ${total:>11.2f}")
    print("-" * 28)
    print(f"{'Total spent:':<15} ${tracker.total_spent():>11.2f}")


def show_biggest_expense(tracker):
    top = tracker.biggest_expense()
    print("\nBiggest Expense")
    if not top:
        print("No expenses found.")
        return

    print(f"Date        : {top.date}")
    print(f"Category    : {top.category}")
    print(f"Description : {top.description}")
    print(f"Amount      : ${top.amount:.2f}")


def prompt_non_empty(prompt_text):
    while True:
        value = input(prompt_text).strip()
        if value:
            return value
        print("This field cannot be blank. Please try again.")


def prompt_amount():
    while True:
        raw_amount = input("Amount: ").strip()
        try:
            amount = float(raw_amount)
        except ValueError:
            print("Invalid amount. Please enter a number (for example, 12.50).")
            continue

        if amount <= 0:
            print("Amount must be greater than 0.")
            continue

        return amount


def handle_add_expense(tracker):
    print("\nAdd New Expense:")
    date = prompt_non_empty("Date (YYYY-MM-DD): ")
    category = prompt_non_empty("Category: ")
    description = prompt_non_empty("Description: ")
    amount = prompt_amount()

    expense = Expense(date, category, description, amount)
    tracker.add_expense(expense)
    append_expense(expense, DATA_PATH)

    print("\nExpense saved:")
    print(expense)


def handle_search(tracker):
    keyword = input("\nSearch keyword in description: ").strip()
    if not keyword:
        print("Please enter a keyword to search.")
        return

    matches = tracker.search(keyword)
    if not matches:
        print(f"No expenses found matching '{keyword}'.")
        return

    print(f"\nSearch Results for '{keyword}' ({len(matches)} found):")
    print_table_header()
    for item in matches:
        print(item)


def handle_export_report(tracker):
    totals = tracker.totals_by_category()
    output_path = export_report(totals, REPORT_PATH)
    print(f"\nReport exported to {output_path.name} ({len(totals)} categories).")


def main():
    expenses, skipped = load_expenses(DATA_PATH)
    tracker = ExpenseTracker(expenses)
    print(f"Loaded {len(tracker.expenses)} expenses ({skipped} invalid rows skipped).")

    while True:
        print("\n=== PyAnalytics Expense Tracker (Week 2) ===")
        print("1) Show all")
        print("2) Totals by category")
        print("3) Biggest expense")
        print("4) Add expense")
        print("5) Search expenses")
        print("6) Export report (JSON)")
        print("7) Quit")

        choice = input("Choose the option (1-7): ").strip()
        if choice == "1":
            show_all_expenses(tracker)
        elif choice == "2":
            show_totals_by_category(tracker)
        elif choice == "3":
            show_biggest_expense(tracker)
        elif choice == "4":
            handle_add_expense(tracker)
        elif choice == "5":
            handle_search(tracker)
        elif choice == "6":
            handle_export_report(tracker)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose a valid option (1-7).")


if __name__ == "__main__":
    main()