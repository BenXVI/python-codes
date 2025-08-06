#Udemeh Benedict Afamefuna
#AU202300919
#Software Engineering
#Program to find roots of three different quadratic equations of the form ax^2 + bx + c = 0
#Loop for 3 quadratic equations

for r in range(1, 4):
    #Display the equation
    print("The Quadratic Equation is: ", r)
    #Enter the coefficient a
    a = float(input("Enter the coefficient a: \n"))
    #Enter the coefficient b
    b = float(input("Enter the coefficient b: \n"))
    #Enter the coefficient c
    c = float(input("Enter the coefficient c: \n"))
    #Calculate the discriminant
    d= (b**2) - (4*a*c)
    #Check if the discriminant is positive, negative or zero
    if d > 0:
        #Two real and distinct roots
        root_1 = (-b + d**0.5) / (2*a)
        root_2 = (-b - d**0.5) / (2*a)
        print("The roots are real and distinct.")
        print(f"Root 1: {root_1}" )
        print(f"Root 2: {root_2}" )
    elif d == 0:
        #One real root
        root = -b / (2*a)
        print("The roots are real and equal.")
        print("Root: ", root)
    else:
        #Complex roots
        real_part = -b / (2*a)
        imaginary_part = (-d)**0.5 / (2*a)
        print("The roots are complex.")
        print("Root 1: ", real_part, "+", imaginary_part, "i")
        print("Root 2: ", real_part, "-", imaginary_part, "i")

