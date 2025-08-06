#Udemeh Benedict Afamefuna
#AU202300919
#Software Engineering
#Program to display the appropriate class of degree of 5 AUI Students

#Loop for 5 students
for o in range (1,6):
#Display the student number
    print("Student Number: ", o)
#Enter the student name
    name = input("Enter your full name: \n")
#Enter the student matric number
    matric = input("Enter your matric number: \n")
#Enter the student department
    department = input("Enter your department: \n")
#Enter the student level
    level = input("Enter your level: \n")
    while True:
        try:
        #Enter the cgpa
            cgpa = float(input("Enter your current CGPA: \n"))

            if  cgpa < 0.0 or cgpa > 5.0:
                print("Out of range value. Please enter a CGPA value between 0.0 and 5.0.")
            else: 
            #If CGPA is valid - classify and break loop
                if 4.5 <= cgpa <= 5.0:
                    print(f"{name} {matric} {department} {level} is in First Class \n")

                elif 3.5 <= cgpa <= 4.49:
                    print("Second Class Upper")

                elif  2.40 <= cgpa <= 3.49:
                    print("Second Class Lower")

                elif 1.5 <= cgpa <= 2.39:
                    print("Third Class")

                else:
                    print("Failed")
            break

        except ValueError:
            print("Invalid CGPA input. Please enter a number.")

        