# Project: Expense Tracker
# Installment: 7
# Author: Shaheena H. Muctar
# Description: Installment 7: remembers and never crashes


def print_banner():
    """Print the program banner."""
    print("=" * 40)
    print("    EXPENSE TRACKER")
    print("    Know where your money goes.")
    print("=" * 40)


def print_menu():
    """Print the main menu."""
    print()
    print("MAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Print the footer line with the author's name."""
    print("-" * 40)
    print(f"Made by: {name}  |  Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax on a subtotal."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return a message describing how big an expense is."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def ask_number(prompt):
    """Ask until the user types a number, then return it as a float."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Read expenses.csv and return the list of saved expenses."""
    expenses = []
    try:
        file = open("expenses.csv", "r")
    except FileNotFoundError:
        print("No saved expenses yet.")
        return expenses

    for line in file:
        line = line.strip()
        if line == "":
            continue
        parts = line.split(",")
        try:
            expense = {
                "item": parts[0],
                "amount": float(parts[1]),
                "category": parts[2],
            }
        except (IndexError, ValueError):
            continue
        expenses.append(expense)
    file.close()

    print(f"Loaded {len(expenses)} saved expenses.")
    return expenses


def save_expenses(expenses):
    """Rewrite expenses.csv with every expense in the list."""
    file = open("expenses.csv", "w")
    for expense in expenses:
        item = expense["item"]
        amount = expense["amount"]
        category = expense["category"]
        file.write(f"{item},{amount},{category}\n")
    file.close()


def add_expense(expenses):
    """Ask for one expense, add it to the list and save the file."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower().replace(",", "")
    expense = {"item": item, "amount": amount, "category": category}
    expenses.append(expense)
    print("  " + size_message(amount))
    save_expenses(expenses)


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return
    number = 1
    for expense in expenses:
        item = expense["item"]
        category = expense["category"]
        amount = expense["amount"]
        print(f"  {number}. {item} ({category}):\t${amount:.2f}")
        number = number + 1


def show_total(expenses, tax_percent, budget):
    """Print the totals and the budget verdict."""
    subtotal = 0
    count = 0
    for expense in expenses:
        subtotal = subtotal + expense["amount"]
        count = count + 1

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    print(f"  {'Expenses:':<14}{count}")
    print(f"  {'Subtotal:':<14}${subtotal:.2f}")
    print(f"  {f'Tax ({tax_percent:.1f}%):':<14}${tax:.2f}")
    print(f"  {'Grand total:':<14}${total:.2f}")
    if total > budget:
        print(f"  Over budget by ${abs(left):.2f}!")
    elif total > budget * 0.9:
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Run the whole expense tracker."""
    print_banner()

    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print(f"Goodbye, {name}!")
        else:
            print("  Please choose 1, 2, 3 or 4.")

    print_footer("Shaheena H. Muctar")


main()