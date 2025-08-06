#Write a python program to compute simple interest for four customers in a financial institution in two decimal places.
#S.I=PRT/100

#Enter the loop
for c in range (1 , 5):
    print(f"Simple Interest {c}")
    #Get input

    P = float(input("Enter the deposit: $"))
    R = float(input("Enter the rate of interest: \n")) 
    T = float(input("Enter the time in months: "))

    #body of the loop
    
    #Compute interest
    Interest = (P*R*T)/100
    #Display the result]
    print(f"The Simple Interest is \n${round(Interest, 2)}")
  
    
