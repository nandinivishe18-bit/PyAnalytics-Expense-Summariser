class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date.strip()
        self.category = category.strip().title()
        self.description = description.strip()
        self.amount = float(amount)

    def __str__(self):
        return (
            f"{self.date} | {self.category} | "
            f"{self.description} | Rs. {self.amount:.2f}"
        )


class ExpenseTracker:
    def __init__(self, expenses=None):
        self.expenses = expenses if expenses is not None else []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def total_spent(self):
        return sum(expense.amount for expense in self.expenses)

    def totals_by_category(self):
        category_totals = {}

        for expense in self.expenses:
            category = expense.category
            category_totals[category] = (
                category_totals.get(category, 0) + expense.amount
            )

        return category_totals

    def biggest_expense(self):
        if not self.expenses:
            return None

        return max(self.expenses, key=lambda expense: expense.amount)

    def search_expenses(self, keyword):
        keyword = keyword.strip().lower()

        return [
            expense for expense in self.expenses
            if keyword in expense.description.lower()
        ]
