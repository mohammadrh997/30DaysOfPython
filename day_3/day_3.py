# Day 3: 30 Days of python programming


# 1-3
age = 25
height = 1.75
complex_number = 3 + 4j

# 4
base = float(input("Enter base: "))
height_triangle = float(input("Enter height: "))
area_triangle = 0.5 * base * height_triangle
print("The area of the triangle is", area_triangle)

# 5
a = float(input("Enter side a: "))
b = float(input("Enter side b: "))
c = float(input("Enter side c: "))
perimeter_triangle = a + b + c
print("The perimeter of the triangle is", perimeter_triangle)

# 6
length = float(input("Enter length: "))
width = float(input("Enter width: "))
area_rectangle = length * width
perimeter_rectangle = 2 * (length + width)
print("Area:", area_rectangle)
print("Perimeter:", perimeter_rectangle)

# 7
radius = float(input("Enter radius: "))
pi = 3.14
area_circle = pi * radius * radius
circumference = 2 * pi * radius
print("Area:", area_circle)
print("Circumference:", circumference)

# 8
# y = 2x - 2
slope_1 = 2
x_intercept = 1
y_intercept = -2
print(slope_1, x_intercept, y_intercept)

# 9
x1, y1 = 2, 2
x2, y2 = 6, 10
slope_2 = (y2 - y1) / (x2 - x1)
distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
print("Slope:", slope_2)
print("Distance:", distance)

# 10
print(slope_1 == slope_2)

# 11
for x in [-5, -4, -3, -2, -1, 0]:
    y = x**2 + 6*x + 9
    print(x, y)
# y becomes 0 when x = -3

# 12
print(len("python") != len("dragon"))

# 13
print("on" in "python" and "on" in "dragon")

# 14
sentence = "I hope this course is not full of jargon."
print("jargon" in sentence)

# 15
print("on" not in "dragon" and "on" not in "python")

# 16
length_python = len("python")
print(str(float(length_python)))

# 17
number = int(input("Enter number: "))
print(number % 2 == 0)

# 18
print(7 // 3 == int(2.7))

# 19
print(type("10") == type(10))

# 20
# int("9.8") gives an error
print(float("9.8") == 10)

# 21
hours = float(input("Enter hours: "))
rate = float(input("Enter rate per hour: "))
pay = hours * rate
print("Your weekly earning is", pay)

# 22
years = int(input("Enter number of years you have lived: "))
seconds = years * 365 * 24 * 60 * 60
print("You have lived for", seconds, "seconds.")

# 23
for i in range(1, 6):
    print(i, 1, i, i**2, i**3)