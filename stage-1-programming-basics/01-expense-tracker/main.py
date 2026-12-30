expenses = []

def add_expense(item, amount):
    expense = {"item": item, "amount": amount}
    expenses.append(expense)

def show_expenses():
    for expense in expenses:
        print(f"{expense['item']}: ₹{expense["amount"]}")

add_expense("chai", 20)
add_expense("bus", 35.5)
show_expenses()