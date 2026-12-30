from tracker import Expense, ExpenseTracker
from storage import load_expenses, save_expense, export_report


def display_expenses(expenses):
    if not expenses:
        print("\nNo expenses found.")
        return

    print("\n" + "=" * 82)
    print("                    EXPENSE RECORDS")
    print("=" * 82)

    print(
        f"{'DATE':<14}"
        f"{'CATEGORY':<16}"
        f"{'DESCRIPTION':<30}"
        f"{'AMOUNT (Rs.)':>15}"
    )

    print("-" * 82)

    for expense in expenses:
        print(
            f"{expense.date:<14}"
            f"{expense.category:<16}"
            f"{expense.description:<30}"
            f"{expense.amount:>15.2f}"
        )

    print("-" * 82)
    print(f"{'TOTAL RECORDS:':<60}{len(expenses):>10}")
    print("=" * 82)


def display_category_totals(totals):
    if not totals:
        print("\nNo category data available.")
        return

    print("\n" + "=" * 50)
    print("              CATEGORY-WISE SUMMARY")
    print("=" * 50)

    print(f"{'CATEGORY':<25}{'AMOUNT (Rs.)':>20}")
    print("-" * 50)

    for category, amount in totals.items():
        print(f"{category:<25}{amount:>20.2f}")

    print("-" * 50)
    print(f"{'TOTAL SPENDING':<25}{sum(totals.values()):>20.2f}")
    print("=" * 50)


def main():

    expenses, skipped = load_expenses()
    tracker = ExpenseTracker(expenses)

    print("\n" + "=" * 50)
    print("          PYANALYTICS EXPENSE TRACKER")
    print("=" * 50)

    print(f"Valid expenses loaded : {len(expenses)}")
    print(f"Invalid rows skipped  : {skipped}")

    while True:

        print("\n" + "=" * 40)
        print("                 MAIN MENU")
        print("=" * 40)

        print("1. View All Expenses")
        print("2. View Total Spending")
        print("3. View Category-Wise Totals")
        print("4. View Biggest Expense")
        print("5. Add New Expense")
        print("6. Search Expense")
        print("7. Export JSON Report")
        print("8. Exit")

        print("=" * 40)

        choice = input("Enter your choice: ").strip()

        # 1. View all expenses
        if choice == "1":

            display_expenses(tracker.expenses)

        # 2. Total spending
        elif choice == "2":

            total = tracker.total_spent()

            print("\n" + "=" * 40)
            print("             TOTAL SPENDING")
            print("=" * 40)
            print(f"Total Amount: Rs. {total:.2f}")
            print("=" * 40)

        # 3. Category-wise totals
        elif choice == "3":

            totals = tracker.totals_by_category()
            display_category_totals(totals)

        # 4. Biggest expense
        elif choice == "4":

            biggest = tracker.biggest_expense()

            print("\n" + "=" * 50)
            print("               BIGGEST EXPENSE")
            print("=" * 50)

            if biggest:
                print(f"Date        : {biggest.date}")
                print(f"Category    : {biggest.category}")
                print(f"Description : {biggest.description}")
                print(f"Amount      : Rs. {biggest.amount:.2f}")
            else:
                print("No expenses available.")

            print("=" * 50)

        # 5. Add new expense
        elif choice == "5":

            print("\n" + "=" * 40)
            print("              ADD NEW EXPENSE")
            print("=" * 40)

            date = input("Enter date (YYYY-MM-DD): ").strip()
            category = input("Enter category: ").strip()
            description = input("Enter description: ").strip()
            amount_text = input("Enter amount: ").strip()

            try:

                if not date or not category or not description:
                    raise ValueError("All fields are required.")

                amount = float(amount_text)

                if amount < 0:
                    raise ValueError("Amount cannot be negative.")

                new_expense = Expense(
                    date,
                    category,
                    description,
                    amount
                )

                save_expense(new_expense)
                tracker.add_expense(new_expense)

                print("\nExpense added successfully!")

            except ValueError as error:

                print("\nInvalid input:", error)

        # 6. Search expense
        elif choice == "6":

            keyword = input(
                "\nEnter description keyword: "
            ).strip()

            if not keyword:
                print("Please enter a search keyword.")
                continue

            results = tracker.search_expenses(keyword)

            print("\n" + "=" * 50)
            print("               SEARCH RESULTS")
            print("=" * 50)

            print(f"Keyword: {keyword}")
            print(f"Matching records: {len(results)}")

            display_expenses(results)

        # 7. Export JSON report
        elif choice == "7":

            totals = tracker.totals_by_category()

            report_path = export_report(totals)

            print("\n" + "=" * 45)
            print("             REPORT EXPORTED")
            print("=" * 45)

            print("JSON report created successfully!")
            print(f"File name: {report_path.name}")

            print("=" * 45)

        # 8. Exit
        elif choice == "8":

            print("\n" + "=" * 40)
            print("Thank you for using PyAnalytics!")
            print("Exiting the application...")
            print("=" * 40)

            break

        else:

            print("\nInvalid choice! Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
