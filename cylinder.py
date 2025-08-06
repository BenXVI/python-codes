#Program to calculate the total surface area of a cylinder
import cmath

#input the radius
radius = float(input(f"Enter the radius of the cylinder: \n"))

#input the height
height = float(input(f"Enter the height of the cylinder: \n"))

#Compute the Total Surface Area
tsa = (2 * cmath.pi * radius ** 2) + (2 * cmath.pi * radius * height)

print(f"The Total Surface Area of the Cylinder is: {round (tsa, 4)}\n cm cube")