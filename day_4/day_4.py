# Day 4: 30 Days of python programming

# 1
text = 'Thirty' + ' ' + 'Days' + ' ' + 'Of' + ' ' + 'Python'
print(text)

# 2
text2 = 'Coding' + ' ' + 'For' + ' ' + 'All'
print(text2)

# 3
company = "Coding For All"

# 4
print(company)

# 5
print(len(company))

# 6
print(company.upper())

# 7
print(company.lower())

# 8
print(company.capitalize())
print(company.title())
print(company.swapcase())

# 9
print(company[7:])

# 10
print("Coding" in company)

# 11
print(company.replace("Coding", "Python"))

# 12
print("Python for Everyone".replace("Everyone", "All"))

# 13
print(company.split())

# 14
print("Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon".split(", "))

# 15
print(company[0])

# 16
print(len(company) - 1)

# 17
print(company[10])

# 18
pfe = ''.join(word[0] for word in "Python For Everyone".split())
print(pfe)

# 19
cfa = ''.join(word[0] for word in "Coding For All".split())
print(cfa)

# 20
print(company.index("C"))

# 21
print(company.index("F"))

# 22
print("Coding For All People".rfind("l"))

# 23
sentence = "You cannot end a sentence with because because because is a conjunction"
print(sentence.find("because"))

# 24
print(sentence.rindex("because"))

# 25
start = sentence.find("because")
end = start + len("because because because")
print(sentence[start:end])

# 26
print(sentence.find("because"))

# 27
print(sentence[start:end])

# 28
print(company.startswith("Coding"))

# 29
print(company.endswith("coding"))

# 30
print("   Coding For All      ".strip())

# 31
print("30DaysOfPython".isidentifier())
print("thirty_days_of_python".isidentifier())

# 32
libraries = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print(" # ".join(libraries))

# 33
print("I am enjoying this challenge.\nI just wonder what is next.")

# 34
print("Name\tAge\tCountry\tCity")
print("Asabeneh\t250\tFinland\tHelsinki")

# 35
radius = 10
area = 3.14 * radius ** 2
print(f"The area of a circle with radius {radius} is {area:.0f} meters square.")

# 36
a = 8
b = 6

print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b:.2f}")
print(f"{a} % {b} = {a % b}")
print(f"{a} // {b} = {a // b}")
print(f"{a} ** {b} = {a ** b}")