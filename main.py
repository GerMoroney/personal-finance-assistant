print("PERSONAL FINANCE ASSISTANT")
print("--------------------------")

monthly_income = float(input("Enter your monthly income (€): "))
monthly_expenses = float(input("Enter your monthly expenses (€): "))

remaining_money = monthly_income - monthly_expenses

print("\nMONTHLY FINANCIAL SUMMARY")
print("--------------------------")
print(f"Income: €{monthly_income:.2f}")
print(f"Expenses: €{monthly_expenses:.2f}")
print(f"Remaining: €{remaining_money:.2f}")