# Day 10: 30 Days of python programming


# =========================
# Exercises: Level 1
# =========================

# 1. Iterate 0 to 10 using for loop
for i in range(11):
    print(i)

# same using while loop
i = 0
while i <= 10:
    print(i)
    i += 1


# 2. Iterate 10 to 0 using for loop
for i in range(10, -1, -1):
    print(i)

# same using while loop
i = 10
while i >= 0:
    print(i)
    i -= 1


# 3. Triangle
for i in range(1, 8):
    print("#" * i)


# 4. 8x8 square
for row in range(8):
    for col in range(8):
        print("#", end=" ")
    print()


# 5. Multiplication pattern
for i in range(11):
    print(f"{i} x {i} = {i * i}")


# 6. Iterate through list
items = ["Python", "Numpy", "Pandas", "Django", "Flask"]

for item in items:
    print(item)


# 7. Print even numbers from 0 to 100
for i in range(101):
    if i % 2 == 0:
        print(i)


# 8. Print odd numbers from 0 to 100
for i in range(101):
    if i % 2 != 0:
        print(i)


# =========================
# Exercises: Level 2
# =========================

# 1. Sum of all numbers from 0 to 100
total = 0

for i in range(101):
    total += i

print(f"The sum of all numbers is {total}.")


# 2. Sum of evens and odds
even_sum = 0
odd_sum = 0

for i in range(101):
    if i % 2 == 0:
        even_sum += i
    else:
        odd_sum += i

print(f"The sum of all evens is {even_sum}. And the sum of all odds is {odd_sum}.")


# =========================
# Exercises: Level 3
# =========================

# 1. Countries containing "land"
# You need countries.py file for this.
# Example:
# from countries import countries

countries = [
    "Finland",
    "Iceland",
    "Ireland",
    "Poland",
    "Thailand",
    "Germany",
    "Japan"
]

for country in countries:
    if "land" in country:
        print(country)


# 2. Reverse fruit list using loop
fruits = ["banana", "orange", "mango", "lemon"]
reversed_fruits = []

for i in range(len(fruits) - 1, -1, -1):
    reversed_fruits.append(fruits[i])

print(reversed_fruits)


# 3. countries_data.py exercises
# You need countries_data.py file for this.
# Example:
# from countries_data import countries_data

countries_data = [
    {
        "name": "China",
        "capital": "Beijing",
        "languages": ["Chinese"],
        "population": 1439323776
    },
    {
        "name": "India",
        "capital": "New Delhi",
        "languages": ["Hindi", "English"],
        "population": 1380004385
    },
    {
        "name": "United States",
        "capital": "Washington, D.C.",
        "languages": ["English"],
        "population": 331002651
    }
]


# Total number of unique languages
languages = set()

for country in countries_data:
    for language in country["languages"]:
        languages.add(language)

print("Total number of languages:", len(languages))


# Ten most spoken languages
language_count = {}

for country in countries_data:
    for language in country["languages"]:
        if language in language_count:
            language_count[language] += 1
        else:
            language_count[language] = 1

sorted_languages = sorted(language_count.items(), key=lambda item: item[1], reverse=True)

print("Ten most spoken languages:")
print(sorted_languages[:10])


# Ten most populated countries
sorted_countries = sorted(countries_data, key=lambda country: country["population"], reverse=True)

print("Ten most populated countries:")
for country in sorted_countries[:10]:
    print(country["name"], country["population"])