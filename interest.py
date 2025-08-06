#Name: Udemeh Benedict Afamefuna
#Matric No.: AU202300919
#Course: Software Engineering
#Question: Write a python program to compute the compound interest for every bank
#Customers who invest in principal P, at an annual interest rate (in %), compounded
#quarterly, for a certain number of years. The formula A = P * (1 + r/n)^(nt) is used to calculate the compound interest, where:
#A = Final amount (principal + interest)
#P = Principal amount (initial investment)
#r = Annual interest rate (decimal)
#n = Number of times interest is compounded per year
#t = Number of years the money is compounded per year
#Compound Interest = A - P
#Get user input

p = float(input("Enter the principal amount (initial investment): "))
r = float(input("Enter the annual interest rate (in %): ")) / 100  # Convert percentage to decimal
n = 4  # Quarterly compounding
t = int(input("Enter the number of years the money is compounded for: "))
A = p * (1 + r/n) ** (n * t) #Final Amount
ci = A - p #Compound Interest

#Display the output
print("The Compound Interest is: ", round(ci,2)) 