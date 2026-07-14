# Day 2: 30 Days of python programming

# Level 1

first_name = "John"
last_name = "Doe"
full_name = "John Doe"
country = "USA"
city = "New York"
age = 25
year = 2025
is_married = False
is_true = True
is_light_on = True

a, b, c = 1, 2, 3

# Level 2

# 1. Check data types
print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))

# 2. Length of first name
print(len(first_name))

# 3. Compare lengths of first and last name
print(len(first_name))
print(len(last_name))

# 4. Declare num_one and num_two
num_one = 5
num_two = 4

# 5. Addition
total = num_one + num_two

# 6. Subtraction
diff = num_one - num_two

# 7. Multiplication
product = num_one * num_two

# 8. Division
division = num_one / num_two

# 9. Modulus
remainder = num_one % num_two

# 10. Exponentiation
exp = num_one ** num_two

# 11. Floor division
floor_division = num_one // num_two

print("total =", total)
print("diff =", diff)
print("product =", product)
print("division =", division)
print("remainder =", remainder)
print("exp =", exp)
print("floor_division =", floor_division)

# 12. Circle calculations
import math

radius = 30

area_of_circle = math.pi * radius ** 2
circum_of_circle = 2 * math.pi * radius

print("Area:", area_of_circle)
print("Circumference:", circum_of_circle)

# Radius from user input
user_radius = float(input("Enter radius: "))
user_area = math.pi * user_radius ** 2
print("Area of circle:", user_area)

# 13. User information
user_first_name = input("Enter first name: ")
user_last_name = input("Enter last name: ")
user_country = input("Enter country: ")
user_age = input("Enter age: ")

print(user_first_name)
print(user_last_name)
print(user_country)
print(user_age)

# 14. Check Python keywords
help("keywords")