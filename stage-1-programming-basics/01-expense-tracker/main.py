expenses = []

def add_expense(item, amount):
    expenses.append({"item": item, "amount": amount})

def show_expenses():
    if not expenses:
        print("No expenses yet.")
    for expense in expenses:
        print(f"{expense['item']}: ${expense['amount']}")

def show_total():
    total = 0
    for expense in expenses:
        total += expense["amount"]
    print(f"Total: ${total:.2f}")

# A menu that takes your input

while True:
    print("\n1. Add expense 2. Show expenses 3. Total 4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        item = input("Item: ")
        amount = float(input("Amount: "))
        add_expense(item, amount)
        print("Added!")
    elif choice == "2":
        show_expenses()
    elif choice == "3":
        show_total()
    elif choice == "4":
        print("Bye!")
        break
    else:
        print("Please type 1, 2 , 3 or 4.")