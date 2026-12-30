import csv
import json
import math
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "expenses.csv"
REPORT_PATH = BASE_DIR / "report.json"
FIELDNAMES = ["date", "category", "description", "amount"]


def load_expenses(path=DATA_PATH):
    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    expenses = []
    skipped = 0

    with open(path, mode="r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            raise ValueError("CSV file is empty or missing a header row.")

        headers = {name.strip().lower() for name in reader.fieldnames if name}
        missing = [col for col in FIELDNAMES if col not in headers]
        if missing:
            raise ValueError(
                f"Missing required CSV columns: {', '.join(missing)}."
            )

        for row in reader:
            cleaned = {
                key.strip().lower(): (value or "").strip()
                for key, value in row.items()
                if key is not None
            }

            date = cleaned.get("date", "")
            category = cleaned.get("category", "")
            description = cleaned.get("description", "")
            raw_amount = cleaned.get("amount", "")

            if not date or not category or not description or not raw_amount:
                skipped += 1
                continue

            try:
                amount = float(raw_amount)
            except ValueError:
                skipped += 1
                continue

            if not math.isfinite(amount) or amount <= 0:
                skipped += 1
                continue

            expenses.append({
                "date": date,
                "category": category.title(),
                "description": description,
                "amount": round(amount, 2),
            })

    return expenses, skipped


def export_report(totals, path=REPORT_PATH):
    path = Path(path)
    rounded_totals = {
        category: round(amount, 2)
        for category, amount in totals.items()
    }
    with open(path, mode="w", encoding="utf-8") as file:
        json.dump(rounded_totals, file, indent=2)
    return path