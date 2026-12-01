
from typing import TypedDict


# Define the structure of an expense record
class Expense(TypedDict):
    name: str
    category: str
    amount: int | float


# Sample expense records
expenses: list[Expense] = [
    {"name": "Lunch", "category": "Food", "amount": 850},
    {"name": "Bus", "category": "Transport", "amount": 200},
    {"name": "Coffee", "category": "Food", "amount": 350},
    {"name": "Internet", "category": "Bills", "amount": 1500},
    {"name": "Shopping", "category": "Personal", "amount": 2000}
]


# 1. Calculate total expenses
def calculate_total(expenses: list[Expense]) -> int | float:

    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total


# 2. Calculate average expense
def calculate_average(expenses: list[Expense]) -> float:

    if not expenses:
        return 0

    total = calculate_total(expenses)

    return total / len(expenses)


# 3. Find the highest expense
def find_highest_expense(expenses: list[Expense]) -> Expense | None:

    if not expenses:
        return None

    highest = expenses[0]

    for expense in expenses:

        if expense["amount"] > highest["amount"]:
            highest = expense

    return highest


# 4. Calculate category-wise expenses
def calculate_category_total(
    expenses: list[Expense]
) -> dict[str, int | float]:

    category_totals = {}

    for expense in expenses:

        category = expense["category"]
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    return category_totals


# 5. Generate expense report
def generate_report(expenses: list[Expense]) -> None:

    print("\n" + "=" * 40)
    print("       EXPENSE ANALYTICS REPORT")
    print("=" * 40)

    if not expenses:
        print("No expense records available.")
        print("=" * 40)
        return

    total = calculate_total(expenses)
    average = calculate_average(expenses)
    highest = find_highest_expense(expenses)
    category_totals = calculate_category_total(expenses)

    print("\nOVERALL SUMMARY")

    print(f"Total Expenses: LKR {total:,.0f}")
    print(f"Average Expense: LKR {average:,.2f}")

    if highest:
        print(
            f"Highest Expense: {highest['name']} "
            f"- LKR {highest['amount']:,.0f}"
        )

    print("\nCATEGORY BREAKDOWN")

    for category, amount in category_totals.items():
        print(f"{category}: LKR {amount:,.0f}")

    print("\n" + "=" * 40)


# Application entry point
if __name__ == "__main__":
    generate_report(expenses)
