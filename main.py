import csv

file_path = "data/expenses.csv"

with open(file_path, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row)

import csv
from pathlib import Path

# Get the CSV file location
FILE_PATH = Path(__file__).parent / "data" / "expenses.csv"


# 1. Load expenses from CSV file
def load_expenses(path):
    expenses = []

    try:
        with open(path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            required_columns = {
                "date", "category", "description", "amount"
            }

            if not required_columns.issubset(reader.fieldnames or []):
                raise ValueError("CSV file has missing columns.")

            for row in reader:
                try:
                    amount = float(row["amount"])

                    if amount < 0:
                        print("Skipping negative expense:", row)
                        continue

                    expense = {
                        "date": row["date"],
                        "category": row["category"],
                        "description": row["description"],
                        "amount": amount
                    }

                    expenses.append(expense)

                except (ValueError, TypeError):
                    print("Skipping invalid amount:", row)

    except FileNotFoundError:
        print("Error: CSV file not found.")
    except (OSError, csv.Error, ValueError) as error:
        print("Error reading CSV:", error)

    return expenses


# 2. Calculate total expenses
def total_spent(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total


# 3. Calculate category-wise totals
def totals_by_category(expenses):
    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        totals[category] = totals.get(category, 0) + amount

    return totals


# 4. Find the biggest expense
def biggest_expense(expenses):
    if not expenses:
        return None

    return max(expenses, key=lambda expense: expense["amount"])


# 5. Display all expense records
def show_all_expenses(expenses):
    if not expenses:
        print("\nNo expense records found.")
        return

    print("\n" + "=" * 75)
    print("                    ALL EXPENSE RECORDS")
    print("=" * 75)

    print(f"{'Date':<15}{'Category':<15}{'Description':<25}{'Amount':>12}")
    print("-" * 75)

    for expense in expenses:
        print(
            f"{expense['date']:<15}"
            f"{expense['category']:<15}"
            f"{expense['description']:<25}"
            f"Rs. {expense['amount']:>8.2f}"
        )

    print("-" * 75)
    print(f"{'Total Expenses:':<55} Rs. {total_spent(expenses):.2f}")


# 6. Display category-wise totals
def show_category_totals(expenses):
    if not expenses:
        print("\nNo expense records found.")
        return

    totals = totals_by_category(expenses)

    print("\n" + "=" * 45)
    print("             CATEGORY-WISE TOTALS")
    print("=" * 45)

    print(f"{'Category':<20}{'Amount':>15}")
    print("-" * 45)

    for category, amount in sorted(totals.items()):
        print(f"{category:<20} Rs. {amount:>10.2f}")

    print("-" * 45)
    print(f"{'Overall Total':<20} Rs. {total_spent(expenses):>10.2f}")


# 7. Display biggest expense
def show_biggest_expense(expenses):
    largest = biggest_expense(expenses)

    if largest is None:
        print("\nNo expense records found.")
        return

    print("\n" + "=" * 45)
    print("                BIGGEST EXPENSE")
    print("=" * 45)

    print("Date       :", largest["date"])
    print("Category   :", largest["category"])
    print("Description:", largest["description"])
    print(f"Amount     : Rs. {largest['amount']:.2f}")


# 8. Main menu
def main():
    expenses = load_expenses(FILE_PATH)

    if not expenses:
        print("\nNo valid expense data available.")
        return

    print("\n========================================")
    print("       PYANALYTICS EXPENSE TRACKER")
    print("========================================")
    print("Total records loaded:", len(expenses))

    while True:
        print("\n============== MAIN MENU ==============")
        print("1. Show all expenses")
        print("2. Show total expenses")
        print("3. Show category-wise totals")
        print("4. Show biggest expense")
        print("5. Quit")
        print("=======================================")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            show_all_expenses(expenses)

        elif choice == "2":
            print("\nOverall Total: Rs. {:.2f}".format(
                total_spent(expenses)
            ))

        elif choice == "3":
            show_category_totals(expenses)

        elif choice == "4":
            show_biggest_expense(expenses)

        elif choice == "5":
            print("\nThank you for using PyAnalytics!")
            print("Program exited successfully.")
            break

        else:
            print("\nInvalid choice! Please enter a number from 1 to 5.")


# Run the program
if __name__ == "__main__":
    main()
