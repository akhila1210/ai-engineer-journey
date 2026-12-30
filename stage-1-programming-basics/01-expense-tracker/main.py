expenses = []

def add_expense(item, amount):
    expenses.append({"item": item, "amount": amount})

def show_expenses():
    if not expenses:
        print("No expenses yet.")
    for expense in expenses:
        print(f"{expense['item']}: ₹{expense["amount"]}")

while True:
    print("\n1.Add expense 2. Show expenses 3.Exit")
    choice = input("Choose: ")

    if choice == "1":
        item = input("Item: ")
        amount = float(input("Amount: "))
        add_expense(item, amount)
        print("Added!")
    elif choice == "2":
        show_expenses()
    elif choice == "3":
        print("Bye!")
        break
    else:
        print("Please type 1, 2 or 3.")
        
add_expense("chai", 20)
add_expense("bus", 35.5)
show_expenses()