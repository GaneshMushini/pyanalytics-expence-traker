import db
class Expense:
    def __init__(self, date, category, description, amount, expense_id=None):
        self.id = expense_id
        self.date = date.strip()
        self.category = category.strip().title()
        self.description = description.strip()
        self.amount = round(float(amount), 2)
    def __str__(self):
        return (
            f"{self.date:<12} {self.category:<15} "
            f"{self.description:<30} ${self.amount:>9.2f}"
        )
class ExpenseTracker:
    def __init__(self, db_path=db.DB_PATH):
        self.db_path = db_path
        db.init_db(self.db_path)
    def _to_expenses(self, rows):
        return [
            Expense(
                date=row["date"],
                category=row["category"],
                description=row["description"],
                amount=row["amount"],
                expense_id=row["id"],
            )
            for row in rows
        ]
    def add_expense(self, expense):
        return db.add_expense(
            expense.date,
            expense.category,
            expense.description,
            expense.amount,
            db_path=self.db_path,
        )
    def get_all(self, month=None):
        return self._to_expenses(db.get_all(db_path=self.db_path, month=month))
    def total_spent(self, month=None):
        return round(
            sum(item.amount for item in self.get_all(month=month)),
            2,
        )
    def totals_by_category(self, month=None):
        return db.totals_by_category(db_path=self.db_path, month=month)
    def biggest_expense(self, month=None):
        expenses = self.get_all(month=month)
        if not expenses:
            return None
        return max(expenses, key=lambda item: item.amount)
    def search(self, keyword, month=None):
        return self._to_expenses(
            db.search_expenses(keyword, db_path=self.db_path, month=month)
        )
    def import_csv(self, csv_path):
        return db.import_csv(csv_path, db_path=self.db_path)
