# Salary Bonus Calculator without user input

import sys

# Check if the user passed salary as a command-line argument
if len(sys.argv) > 1:
    salary = float(sys.argv[1])
else:
    # Default salary value (you can change it)
    salary = 50000  

bonus = salary * 0.10
total = salary + bonus

print("Salary =", salary)
print("Bonus Amount =", bonus)
print("Total Salary after bonus =", total)
