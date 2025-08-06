#Addition of string and Integer using Explicit Conversion

num_string = '12'
num_float = 23

print("Data type of num_string before Type Casting:", type(num_string))

#explicit conversion
num_string =float(num_string)

print("Data type of num_string after Type Casting:", type(num_string))

num_sum = num_float + num_string

print("The Sum of two different variables is:", num_sum)
print("Data type of num_sum:", type(num_sum))