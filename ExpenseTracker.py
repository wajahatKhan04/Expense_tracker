# Expense Tracker Program

# Function to add an expense using *kwargs
def add_expense(expenses, *args):

    """Add an expense to the expenses list using (*kwargs)."""

    category = args[0] if len(args) > 0 else "Uncategorized"
    amount = args[1] if len(args) > 1 else 0.0
    expenses.append({"category": category, "amount": amount})
    print(f"Expense of ${amount} added to '{category}' category.")

# Function to remove an expense
def remove_expense(expenses, category, amount):

    """ Remove an expense from the expenses list."""
    i = 0
    while i < len(expenses):
        if expenses[i]["category"] == category and expenses[i]["amount"] == amount:
            expenses.pop(i)
            print(f"Expense of ${amount} removed from '{category}' category.")
            return
        i += 1
    print(f"No matching expense found in '{category}' category.")

# Function to update an expense
def update_expense(expenses, category, old_amount, new_amount):
    """
    Update an expense in the expenses list.
    """
    i = 0
    while i < len(expenses):
        if expenses[i]["category"] == category and expenses[i]["amount"] == old_amount:
            expenses[i]["amount"] = new_amount
            print(f"Expense in '{category}' category updated from ${old_amount} to ${new_amount}.")
            return
        i += 1
    print(f"No matching expense found in '{category}' category.")

# Function to calculate total expenses using lambda
def calculate_total_expenses(expenses):
    """
    Calculate the total amount of expenses using a lambda function.
    """
    total = 0
    # Use a lambda function to add up amounts
    add_amount = lambda x, y: x + y["amount"]
    for expense in expenses:
        total = add_amount(total, expense)
    return total

# Function to calculate savings
def calculate_savings(budget, total_expenses):
    """
    Calculate the savings based on the budget and total expenses.
    """
    return budget - total_expenses

# Function to generate a summary report
def generate_summary_report(expenses, budget):
    """
    Generate a summary report of expenses and savings.
    """
    total_expenses = calculate_total_expenses(expenses)
    savings = calculate_savings(budget, total_expenses)

    print("\n--- Summary Report ---")
    print(f"Total Budget: ${budget}")
    print(f"Total Expenses: ${total_expenses}")
    print(f"Remaining Balance: ${savings}")

    if savings < 0:
        print("Warning: You have exceeded your budget!")
    else:
        print("Good job! You are within your budget.")

    print("\n--- Spending by Category ---")
    categories = {}
    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]
        if category in categories:
            categories[category] += amount
        else:
            categories[category] = amount

    for category, amount in categories.items():
        print(f"{category}: ${amount}")

# Main function to run the program
def main():
    """
    Main function to run the expense tracker program.
    """
    expenses = []
    budget = float(input("Enter your monthly budget: $"))

    while True:
        print("\n--- Expense Tracker Menu ---")
        print("1. Add Expense")
        print("2. Remove Expense")
        print("3. Update Expense")
        print("4. View Summary Report")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            category = input("Enter the expense category: ")
            amount = float(input("Enter the expense amount: $"))
            add_expense(expenses, category, amount)

        elif choice == "2":
            category = input("Enter the expense category: ")
            amount = float(input("Enter the expense amount: $"))
            remove_expense(expenses, category, amount)

        elif choice == "3":
            category = input("Enter the expense category: ")
            old_amount = float(input("Enter the current expense amount: $"))
            new_amount = float(input("Enter the new expense amount: $"))
            update_expense(expenses, category, old_amount, new_amount)

        elif choice == "4":
            generate_summary_report(expenses, budget)

        elif choice == "5":
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

# Run the program
if __name__ == "__main__":
    main()