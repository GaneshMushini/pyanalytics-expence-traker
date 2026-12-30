import math
import sqlite3
from pathlib import Path

from storage import load_expenses

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "expenses.db"


def get_connection(db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path=DB_PATH):
    conn = get_connection(db_path)
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT NOT NULL,
                amount REAL NOT NULL,
                UNIQUE(date, category, description, amount)
            )
            """
        )
        conn.commit()
    finally:
        conn.close()


def add_expense(date, category, description, amount, db_path=DB_PATH):
    clean_date = date.strip()
    clean_category = category.strip().title()
    clean_description = description.strip()
    clean_amount = round(float(amount), 2)

    if not math.isfinite(clean_amount) or clean_amount <= 0:
        raise ValueError("Amount must be a number greater than 0.")

    init_db(db_path)
    conn = get_connection(db_path)
    try:
        cursor = conn.execute(
            """
            INSERT OR IGNORE INTO expenses (date, category, description, amount)
            VALUES (?, ?, ?, ?)
            """,
            (clean_date, clean_category, clean_description, clean_amount),
        )
        conn.commit()
        return cursor.rowcount == 1
    finally:
        conn.close()


def get_all(db_path=DB_PATH, month=None):
    init_db(db_path)
    conn = get_connection(db_path)
    try:
        if month:
            cursor = conn.execute(
                """
                SELECT id, date, category, description, amount
                FROM expenses
                WHERE date LIKE ?
                ORDER BY date, id
                """,
                (f"{month}-%",),
            )
        else:
            cursor = conn.execute(
                """
                SELECT id, date, category, description, amount
                FROM expenses
                ORDER BY date, id
                """
            )
        return [dict(row) for row in cursor.fetchall()]
    finally:
        conn.close()


def totals_by_category(db_path=DB_PATH, month=None):
    init_db(db_path)
    conn = get_connection(db_path)
    try:
        if month:
            cursor = conn.execute(
                """
                SELECT category, SUM(amount) AS total
                FROM expenses
                WHERE date LIKE ?
                GROUP BY category
                ORDER BY category
                """,
                (f"{month}-%",),
            )
        else:
            cursor = conn.execute(
                """
                SELECT category, SUM(amount) AS total
                FROM expenses
                GROUP BY category
                ORDER BY category
                """
            )
        return {
            row["category"]: round(float(row["total"]), 2)
            for row in cursor.fetchall()
        }
    finally:
        conn.close()


def search_expenses(keyword, db_path=DB_PATH, month=None):
    term = keyword.strip().lower()
    if not term:
        return []

    init_db(db_path)
    conn = get_connection(db_path)
    try:
        pattern = f"%{term}%"
        if month:
            cursor = conn.execute(
                """
                SELECT id, date, category, description, amount
                FROM expenses
                WHERE LOWER(description) LIKE ? AND date LIKE ?
                ORDER BY date, id
                """,
                (pattern, f"{month}-%"),
            )
        else:
            cursor = conn.execute(
                """
                SELECT id, date, category, description, amount
                FROM expenses
                WHERE LOWER(description) LIKE ?
                ORDER BY date, id
                """,
                (pattern,),
            )
        return [dict(row) for row in cursor.fetchall()]
    finally:
        conn.close()


def import_csv(csv_path, db_path=DB_PATH):
    rows, invalid_skipped = load_expenses(csv_path)
    init_db(db_path)

    inserted = 0
    duplicates = 0

    conn = get_connection(db_path)
    try:
        for row in rows:
            cursor = conn.execute(
                """
                INSERT OR IGNORE INTO expenses (date, category, description, amount)
                VALUES (?, ?, ?, ?)
                """,
                (row["date"], row["category"], row["description"], row["amount"]),
            )
            if cursor.rowcount == 1:
                inserted += 1
            else:
                duplicates += 1
        conn.commit()
    finally:
        conn.close()

    return {
        "inserted": inserted,
        "duplicates": duplicates,
        "invalid": invalid_skipped,
    }