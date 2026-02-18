# ps1a.py
annual_salary = float(input("Enter your annual salary: "))
portion_saved = float(input("Enter the percent of your salary to save, as a decimal: "))
total_cost = float(input("Enter the cost of your dream home: "))

portion_down_payment = 0.25
down_payment = portion_down_payment * total_cost
r = 0.04 / 12  # monthly return rate
monthly_salary = annual_salary / 12
current_savings = 0.0
months = 0

# Simulate savings accumulation
while current_savings < down_payment:
    current_savings += current_savings * r + (monthly_salary * portion_saved)
    months += 1

print("Number of months:", months)
