import csv
import json
from pathlib import Path

from tracker import Expense

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "expenses.csv"
REPORT_PATH = BASE_DIR / "report.json"
FIELDNAMES = ["date", "category", "description", "amount"]



def load_expenses(path=DATA_PATH):
    expenses = []
    skipped = 0

    if not path.exists():
        return expenses, skipped

    with open(path, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            return expenses, skipped

        for row in reader:
            date = (row.get("date") or "").strip()
            category = (row.get("category") or "").strip()
            description = (row.get("description") or "").strip()
            raw_amount = (row.get("amount") or "").strip()

            if not date or not category or not description or not raw_amount:
                skipped += 1
                continue

            try:
                amount = float(raw_amount)
            except ValueError:
                skipped += 1
                continue

            if amount <= 0:
                skipped += 1
                continue

            expenses.append(Expense(date, category, description, amount))

    return expenses, skipped


def append_expense(expense, path=DATA_PATH):
    path.parent.mkdir(parents=True, exist_ok=True)
    file_exists = path.exists() and path.stat().st_size > 0

    needs_newline = False
    if file_exists:
        with open(path, mode="rb") as check_file:
            check_file.seek(-1, 2)
            needs_newline = check_file.read(1) != b"\n"

    with open(path, mode="a", encoding="utf-8", newline="") as file:
        if needs_newline:
            file.write("\n")

        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "date": expense.date,
            "category": expense.category,
            "description": expense.description,
            "amount": f"{expense.amount:.2f}",
        })


def export_report(totals, path=REPORT_PATH):
    rounded_totals = {
        category: round(amount, 2)
        for category, amount in totals.items()
    }
    with open(path, mode="w", encoding="utf-8") as file:
        json.dump(rounded_totals, file, indent=2)
    return path