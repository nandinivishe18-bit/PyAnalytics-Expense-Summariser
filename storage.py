import csv
import json
from pathlib import Path

from tracker import Expense

BASE_DIR = Path(__file__).parent
CSV_FILE = BASE_DIR / "data" / "expenses.csv"


def load_expenses(path=CSV_FILE):
    expenses = []
    skipped_rows = 0

    try:
        with open(path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            required_columns = {
                "date", "category", "description", "amount"
            }

            if not reader.fieldnames or not required_columns.issubset(
                set(reader.fieldnames)
            ):
                raise ValueError("CSV file has missing required columns.")

            for row in reader:
                try:
                    # Skip completely blank rows
                    if not row or not any(
                        str(value or "").strip() for value in row.values()
                    ):
                        skipped_rows += 1
                        continue

                    date = (row.get("date") or "").strip()
                    category = (row.get("category") or "").strip()
                    description = (row.get("description") or "").strip()
                    amount_text = (row.get("amount") or "").strip()

                    if not date or not category or not description:
                        skipped_rows += 1
                        continue

                    amount = float(amount_text)

                    if amount < 0:
                        skipped_rows += 1
                        continue

                    expense = Expense(
                        date, category, description, amount
                    )
                    expenses.append(expense)

                except (ValueError, TypeError):
                    skipped_rows += 1

    except FileNotFoundError:
        print("Expense CSV file not found.")
    except OSError as error:
        print("Error reading CSV:", error)

    return expenses, skipped_rows


def save_expense(expense, path=CSV_FILE):
    path.parent.mkdir(parents=True, exist_ok=True)

    file_exists = path.exists() and path.stat().st_size > 0

    with open(path, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "date", "category", "description", "amount"
            ])

        writer.writerow([
            expense.date,
            expense.category,
            expense.description,
            expense.amount
        ])


def export_report(category_totals, path=None):
    if path is None:
        path = BASE_DIR / "report.json"

    with open(path, "w", encoding="utf-8") as file:
        json.dump(category_totals, file, indent=4)

    return path
