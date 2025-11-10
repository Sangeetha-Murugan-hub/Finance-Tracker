# finance/expense.py
expenses = []

def add_expense(amount, category):
    expenses.append({"amount": amount, "category": category})
    print(f"Added expense: {category} - ₹{amount}")

def get_total_expense():
    return sum(item["amount"] for item in expenses)
