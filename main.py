import argparse
import math
import sqlite3
import sys
from datetime import datetime

from storage import REPORT_PATH, export_report
from tracker import Expense, ExpenseTracker


def validate_date(value):
    text = value.strip()
    if len(text) != 10 or text[4] != "-" or text[7] != "-":
        raise ValueError(
            f"Invalid date '{text}'. Use YYYY-MM-DD (for example, 2026-12-30)."
        )
    try:
        datetime.strptime(text, "%Y-%m-%d")
    except ValueError as err:
        raise ValueError(
            f"Invalid date '{text}'. Use YYYY-MM-DD (for example, 2026-12-30)."
        ) from err
    return text


def validate_month(value):
    text = value.strip()
    if len(text) != 7 or text[4] != "-":
        raise ValueError(
            f"Invalid month '{text}'. Use YYYY-MM (for example, 2026-12)."
        )
    try:
        datetime.strptime(text, "%Y-%m")
    except ValueError as err:
        raise ValueError(
            f"Invalid month '{text}'. Use YYYY-MM (for example, 2026-12)."
        ) from err
    return text


def parse_amount(raw_value):
    text = str(raw_value).strip()
    try:
        amount = float(text)
    except ValueError as err:
        raise ValueError(
            f"Invalid amount '{text}'. Please enter a number (for example, 12.50)."
        ) from err

    if not math.isfinite(amount) or amount <= 0:
        raise ValueError(
            f"Invalid amount '{text}'. Amount must be greater than 0."
        )
    return round(amount, 2)


def prompt_non_empty(prompt_text):
    while True:
        value = input(prompt_text).strip()
        if value:
            return value
        print("This field cannot be blank. Please try again.")


def prompt_date():
    while True:
        raw = input("Date (YYYY-MM-DD): ")
        try:
            return validate_date(raw)
        except ValueError as err:
            print(err)


def prompt_amount():
    while True:
        raw = input("Amount: ")
        try:
            return parse_amount(raw)
        except ValueError as err:
            print(err)


def print_table_header():
    print(f"{'Date':<12} {'Category':<15} {'Description':<30} {'Amount':>10}")
    print("-" * 70)


def handle_import(tracker, args):
    stats = tracker.import_csv(args.file)
    print(
        f"Import complete: {stats['inserted']} added, "
        f"{stats['duplicates']} duplicates skipped, "
        f"{stats['invalid']} invalid rows skipped."
    )


def handle_summary(tracker, args):
    month = validate_month(args.month) if args.month else None
    totals = tracker.totals_by_category(month=month)
    label = f" ({month})" if month else ""

    print(f"\nTotals by Category{label}:")
    if not totals:
        print(f"No expenses found{label}.")
        return

    print(f"{'Category':<15} {'Total Amount':>12}")
    print("-" * 28)
    for category, total in totals.items():
        print(f"{category:<15} ${total:>11.2f}")
    print("-" * 28)
    grand_total = round(sum(totals.values()), 2)
    print(f"{'Total spent:':<15} ${grand_total:>11.2f}")


def handle_add(tracker, args):
    if args.date is not None:
        date = validate_date(args.date)
    else:
        date = prompt_date()

    if args.category is not None:
        category = args.category.strip()
        if not category:
            raise ValueError("Category cannot be blank.")
    else:
        category = prompt_non_empty("Category: ")

    if args.description is not None:
        description = args.description.strip()
        if not description:
            raise ValueError("Description cannot be blank.")
    else:
        description = prompt_non_empty("Description: ")

    if args.amount is not None:
        amount = parse_amount(args.amount)
    else:
        amount = prompt_amount()

    expense = Expense(date, category, description, amount)
    added = tracker.add_expense(expense)

    if added:
        print("\nExpense saved:")
        print(expense)
    else:
        print("\nSkipped duplicate: this exact expense is already in the database.")


def handle_list(tracker, args):
    month = validate_month(args.month) if args.month else None
    expenses = tracker.get_all(month=month)
    label = f" ({month})" if month else ""

    print(f"\nAll Expenses{label}:")
    if not expenses:
        print(f"No expenses found{label}.")
        return

    print_table_header()
    for item in expenses:
        print(item)
    print("-" * 70)
    grand_total = round(sum(item.amount for item in expenses), 2)
    print(f"{'Total spent:':<59} ${grand_total:>9.2f}")


def handle_search(tracker, args):
    keyword = args.keyword.strip()
    if not keyword:
        raise ValueError("Search keyword cannot be blank.")

    month = validate_month(args.month) if args.month else None
    matches = tracker.search(keyword, month=month)

    if not matches:
        print(f"No expenses found matching '{keyword}'.")
        return

    print(f"\nSearch Results for '{keyword}' ({len(matches)} found):")
    print_table_header()
    for item in matches:
        print(item)


def handle_export(tracker, args):
    month = validate_month(args.month) if args.month else None
    totals = tracker.totals_by_category(month=month)
    output_path = export_report(totals, args.output)
    print(f"Report exported to {output_path.name} ({len(totals)} categories).")


def build_parser():
    parser = argparse.ArgumentParser(
        description="PyAnalytics Expense Tracker (Week 3 - SQLite CLI)"
    )
    subparsers = parser.add_subparsers(dest="command")

    import_parser = subparsers.add_parser(
        "import", help="Import expenses from a CSV file into SQLite"
    )
    import_parser.add_argument("file", help="Path to the CSV file")

    summary_parser = subparsers.add_parser(
        "summary", help="Show totals by category"
    )
    summary_parser.add_argument(
        "--month", help="Filter by month in YYYY-MM format (e.g., 2026-12)"
    )

    add_parser = subparsers.add_parser(
        "add", help="Add a new expense (prompts interactively if flags omitted)"
    )
    add_parser.add_argument("--date", help="Date in YYYY-MM-DD format")
    add_parser.add_argument("--category", help="Expense category")
    add_parser.add_argument("--description", help="Expense description")
    add_parser.add_argument("--amount", help="Positive expense amount")

    list_parser = subparsers.add_parser(
        "list", help="Show all expenses stored in SQLite"
    )
    list_parser.add_argument(
        "--month", help="Filter by month in YYYY-MM format"
    )

    search_parser = subparsers.add_parser(
        "search", help="Search expenses by description keyword"
    )
    search_parser.add_argument("keyword", help="Keyword to search for")
    search_parser.add_argument(
        "--month", help="Filter by month in YYYY-MM format"
    )

    export_parser = subparsers.add_parser(
        "export", help="Export category totals to JSON"
    )
    export_parser.add_argument(
        "--output",
        default=str(REPORT_PATH),
        help="Output JSON file path (default: report.json)",
    )
    export_parser.add_argument(
        "--month", help="Filter by month in YYYY-MM format"
    )

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 0

    handlers = {
        "import": handle_import,
        "summary": handle_summary,
        "add": handle_add,
        "list": handle_list,
        "search": handle_search,
        "export": handle_export,
    }

    try:
        tracker = ExpenseTracker()
        handlers[args.command](tracker, args)
        return 0
    except (FileNotFoundError, ValueError, OSError, sqlite3.Error) as err:
        print(f"Error: {err}")
        return 1
    except KeyboardInterrupt:
        print("\nCancelled.")
        return 1


if __name__ == "__main__":
    sys.exit(main())