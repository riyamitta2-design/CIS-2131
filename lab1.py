name = input("What is your name?  ")
hr_wage = float(input("What is your hourly wage?  "))
hrs = float(input("How many hours have you worked this week?   "))
weekly_salary = hr_wage * hrs
taxes = 0.1 * weekly_salary
net_salary = weekly_salary - taxes

print(f"Paystub: \nName: {name}  \nWeekly salary before tax: {weekly_salary}  \nTaxes: {taxes}  \nNet Salary: {net_salary}")