# Day 9: 30 Days of python programming

# =========================
# Exercises: Level 1
# =========================

# 1. Check if user is old enough to drive
age = int(input("Enter your age: "))

if age >= 18:
    print("You are old enough to learn to drive.")
else:
    missing_years = 18 - age
    print(f"You need {missing_years} more years to learn to drive.")


# 2. Compare my_age and your_age
my_age = 25
your_age = int(input("Enter your age: "))

if your_age > my_age:
    difference = your_age - my_age

    if difference == 1:
        print("You are 1 year older than me.")
    else:
        print(f"You are {difference} years older than me.")

elif your_age < my_age:
    difference = my_age - your_age

    if difference == 1:
        print("I am 1 year older than you.")
    else:
        print(f"I am {difference} years older than you.")

else:
    print("We are the same age.")


# 3. Compare two numbers
a = int(input("Enter number one: "))
b = int(input("Enter number two: "))

if a > b:
    print(f"{a} is greater than {b}")
elif a < b:
    print(f"{a} is smaller than {b}")
else:
    print(f"{a} is equal to {b}")


# =========================
# Exercises: Level 2
# =========================

# 1. Student grade
score = int(input("Enter your score: "))

if score >= 90 and score <= 100:
    print("A")
elif score >= 80 and score <= 89:
    print("B")
elif score >= 70 and score <= 79:
    print("C")
elif score >= 60 and score <= 69:
    print("D")
elif score >= 0 and score <= 59:
    print("F")
else:
    print("Invalid score")


# 2. Check season from month
month = input("Enter month: ").capitalize()

if month == "September" or month == "October" or month == "November":
    print("Autumn")
elif month == "December" or month == "January" or month == "February":
    print("Winter")
elif month == "March" or month == "April" or month == "May":
    print("Spring")
elif month == "June" or month == "July" or month == "August":
    print("Summer")
else:
    print("Invalid month")


# 3. Add fruit if it does not exist
fruits = ["banana", "orange", "mango", "lemon"]

fruit = input("Enter a fruit: ").lower()

if fruit in fruits:
    print("That fruit already exist in the list")
else:
    fruits.append(fruit)
    print(fruits)


# =========================
# Exercises: Level 3
# =========================

person = {
    "first_name": "Asabeneh",
    "last_name": "Yetayeh",
    "age": 250,
    "country": "Finland",
    "is_married": True,
    "skills": ["JavaScript", "React", "Node", "MongoDB", "Python"],
    "address": {
        "street": "Space street",
        "zipcode": "02210"
    }
}

# 1. Check if person has skills key, then print middle skill
if "skills" in person:
    skills = person["skills"]
    middle_index = len(skills) // 2
    print("Middle skill:", skills[middle_index])


# 2. Check if person has Python skill
if "skills" in person:
    print("Has Python skill?", "Python" in person["skills"])


# 3. Check developer title
if "skills" in person:
    skills = set(person["skills"])

    if skills == {"JavaScript", "React"}:
        print("He is a front end developer")

    elif {"Node", "Python", "MongoDB"}.issubset(skills):
        print("He is a backend developer")

    elif {"React", "Node", "MongoDB"}.issubset(skills):
        print("He is a fullstack developer")

    else:
        print("unknown title")


# 4. Check if married and lives in Finland
if person["is_married"] and person["country"] == "Finland":
    print(f"{person['first_name']} {person['last_name']} lives in Finland. He is married.")