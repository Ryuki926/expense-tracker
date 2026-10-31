# Project: Expense Tracker
# Installment: 4
# Author: Shaheena H. Muctar
# Description: A simple personal expense tracker.

print("=" * 40)
print("    EXPENSE TRACKER")
print("    Know where your money goes.")
print("=" * 40)
print()

print("MAIN MENU")
print("  [1] Add an expense            (coming soon)")
print("  [2] View all expenses         (coming soon)")
print("  [3] Show total spent          (coming soon)")
print("  [4] Exit                      (coming soon)")
print()

name = input("What's your name? ")
print(f"Welcome, {name}! Let's log two expenses.")

# First expense
item1 = input("First expense? ")
amount1 = float(input("Amount? "))
if amount1 > 200:
    print("  Huge expense - are you sure?")
elif amount1 > 100:
    print("  Big expense.")
elif amount1 > 50:
    print("  Moderate expense.")
else:
    print("  Small expense.")

# Second expense
item2 = input("Second expense? ")
amount2 = float(input("Amount? "))
if amount2 > 200:
    print("  Huge expense - are you sure?")
elif amount2 > 100:
    print("  Big expense.")
elif amount2 > 50:
    print("  Moderate expense.")
else:
    print("  Small expense.")

# Two-big warning (both amounts over 100)
if amount1 > 100 and amount2 > 100:
    print("  Warning: two big expenses in a row!")   

subtotal = amount1 + amount2
average = subtotal / 2

tax_percent = float(input("Tax rate %? "))
tax = subtotal * (tax_percent / 100)
total = subtotal + tax

budget = float(input("Your budget? "))
left = budget - total

print()
print("-" * 40)
print("SUMMARY")
print(f"{'  - ' + item1 + ':':<16}${amount1}")
print(f"{'  - ' + item2 + ':':<16}${amount2}")
print(f"{'Subtotal:':<16}${subtotal}")
print(f"{'Average:':<16}${average}")
print(f"{f'Tax ({tax_percent:.1f}%):':<16}${tax}")
print(f"{'Grand total:':<16}${total}")

# One verdict only, never a negative amount
if total > budget:
    print(f"Over budget by ${abs(left)}!")
elif total > budget * 0.9:
    print(f"Careful: only ${left} left.")
else:
    print(f"Within budget: ${left} left.")

print("-" * 40)
print("Made by: Shaheena H. Muctar  |  Installment 4")