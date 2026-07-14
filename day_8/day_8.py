# Day 8: 30 Days of python programming

# 1. Create an empty dictionary called dog
dog = {}

# 2. Add name, color, breed, legs, age
dog["name"] = "Max"
dog["color"] = "Brown"
dog["breed"] = "German Shepherd"
dog["legs"] = 4
dog["age"] = 5

print("Dog Dictionary:")
print(dog)
print()

# 3. Create a student dictionary
student = {
    "first_name": "Mohammad",
    "last_name": "Rahim",
    "gender": "Male",
    "age": 25,
    "marital_status": "Single",
    "skills": ["Python", "Odoo"],
    "country": "Iraq",
    "city": "Baghdad",
    "address": "Some Street"
}

print("Student Dictionary:")
print(student)
print()

# 4. Get the length of the student dictionary
print("Length of student dictionary:", len(student))
print()

# 5. Get the value of skills and check its type
print("Skills:", student["skills"])
print("Type of skills:", type(student["skills"]))
print()

# 6. Modify the skills values by adding one or two skills
student["skills"].append("PostgreSQL")
student["skills"].append("Git")

print("Updated skills:")
print(student["skills"])
print()

# 7. Get the dictionary keys as a list
keys = list(student.keys())
print("Keys:")
print(keys)
print()

# 8. Get the dictionary values as a list
values = list(student.values())
print("Values:")
print(values)
print()

# 9. Change the dictionary to a list of tuples using items()
items = list(student.items())
print("Dictionary as list of tuples:")
print(items)
print()

# 10. Delete one of the items in the dictionary
del student["address"]

print("After deleting address:")
print(student)
print()

# 11. Delete one of the dictionaries
del dog

print("Dog dictionary deleted.")