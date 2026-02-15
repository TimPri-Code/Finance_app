transactions = []
budgets = {}

def add_transaction():
    t_type = input("Enter type (income/expense): ").lower()
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    transactions.append({"type": t_type, "category": category, "amount": amount})
    print("Transaction added!\n")

def set_budget():
    category = input("Enter category: ")
    amount = float(input("Enter monthly budget: "))
    budgets[category] = amount
    print("Budget set!\n")

def report():
    spending = {}
    for t in transactions:
        if t["type"] == "expense":
            spending[t["category"]] = spending.get(t["category"], 0) + t["amount"]

    print("\n--- Spending Report ---")
    for cat, amt in spending.items():
        budget = budgets.get(cat, "No budget")
        print(f"{cat}: Spent {amt} | Budget: {budget}")
    print()

while True:
    print("1. Add Transaction")
    print("2. Set Budget")
    print("3. View Report")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_transaction()
    elif choice == "2":
        set_budget()
    elif choice == "3":
        report()
    elif choice == "4":
        print("Goodbye")
        break
    else:
        print("Invalid choice!\n")