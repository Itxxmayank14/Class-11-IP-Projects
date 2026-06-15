# A simple budget helper for Class 11 learning

# 1. Asking for inputs
income = float(input("Enter your income (Rs.): "))
expense = float(input("Enter your expense (Rs.): "))

# 2. Simple math
savings = income - expense

# 3. The decision (If-Else)
if savings > 0:
    print("You saved money!")
    print("Your savings: Rs.", savings)
else:
    print("You spent too much!")
    print("Your deficit: Rs.", savings) 
