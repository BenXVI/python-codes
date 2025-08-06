#Program to calculate the wage of 5 workers

#loop for 5 workers

for w in range (1, 6):
    print(f"Worker Number: {w}\n")
    #Enter the worker name
    name = input("Enter your full name: \n")

    #Enter the number of hours worked
    hours = float(input("Enter the number of hours worked: \n"))

    #Enter the worker hourly rate
    hourly_rate = float(input("Enter the hourly rate:{$} \n"))

    #Enter the worker overtime hours
    hours_overtime = float(input("Enter the number of hours worked overtime: \n"))
     
    #Enter the overtime rate
    overtime_rate = (1.5 * hourly_rate)
    
    #Calculate the total wage if worker worked 35 hours or less
    if hours <= 35:
         total_wage = float(hours * hourly_rate)
    #Calculate the total wage if worker worked more than 35 hours
    elif hours > 35:
         total_wage = float((hours * hourly_rate) + (hours_overtime * overtime_rate ))

    #Print the output
    print(f"The output is: ${ total_wage}")