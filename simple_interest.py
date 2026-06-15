# Simple Interest Calculator for FinTech Learning
principle = float(input("Enter principle amount: "))
rate = float(input("Enter rate of interest: "))
time = float(input("Enter time (in years): "))

interest = (principle * rate * time) / 100
total_amount = principle + interest

print(f"Calculated Interest: Rs. {interest}")
print(f"Total Amount to Pay: Rs. {total_amount}")
