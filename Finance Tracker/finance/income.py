# finance/income.py
incomes = []

def add_income(amount, source):
    incomes.append({"amount": amount, "source": source})
    print(f"Added income: {source} - ₹{amount}")

def get_total_income():
    return sum(item["amount"] for item in incomes)
