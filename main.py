print("PERSONAL FINANCE ASSISTANT")
print("--------------------------")

monthly_income = float(input("Enter your monthly income (€): "))

total_expenses = 0

while True:
    expense = input("Enter an expense (€), or type 'done': ")

    if expense.lower() == "done":
        break

    total_expenses += float(expense)

remaining_money = monthly_income - total_expenses

print("\nMONTHLY FINANCIAL SUMMARY")
print("--------------------------")
print(f"Income: €{monthly_income:.2f}")
print(f"Expenses: €{total_expenses:.2f}")
print(f"Remaining: €{remaining_money:.2f}")