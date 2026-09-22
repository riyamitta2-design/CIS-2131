name = input('What is your name?\n')
HourlyWage = float(input('What is your hourly wage?\n'))
WeeklyHours = float(input('How many hours did you work this week?\n'))
WeeklySalary = HourlyWage*WeeklyHours
print('Name: '+name)
print('Weekly Salary: '+str(WeeklySalary))
print('Taxes: '+str(WeeklySalary*.1))
print('Net Salary: '+str(WeeklySalary*.9))
