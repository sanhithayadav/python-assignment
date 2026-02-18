# ps1c.py
annual_salary = float(input("Enter the starting salary: "))

total_cost = 1000000
portion_down_payment = 0.25
down_payment = portion_down_payment * total_cost
r = 0.04 / 12
semi_annual_raise = 0.07
months_target = 36
epsilon = 100  # closeness to down_payment
low = 0
high = 10000  # generous upper bound for portion_saved
steps = 0
best_rate = 0
found = False

monthly_salary = annual_salary / 12

while abs(high - low) > 1e-5 and steps < 100:
    steps += 1
    portion_saved = (low + high) / 2
    current_savings = 0.0
    annual = annual_salary
    for month in range(1, months_target + 1):
        current_savings += current_savings * r + (annual / 12 * portion_saved)
        if month % 6 == 0:
            annual += annual * semi_annual_raise
    if abs(current_savings - down_payment) < epsilon:
        best_rate = portion_saved
        found = True
        break
    elif current_savings < down_payment:
        low = portion_saved
    else:
        high = portion_saved

if found:
    print("Best savings rate:", round(best_rate, 4))
    print("Steps in bisection search:", steps)
else:
    print("It is not possible to pay the down payment in three years.")
