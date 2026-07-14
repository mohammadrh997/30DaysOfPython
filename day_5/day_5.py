# Day 5: 30 Days of python programming


# 1
empty_list = []

# 2
my_list = ["Python", "Java", "C++", "JavaScript", "Go", "Rust"]

# 3
print("Length:", len(my_list))

# 4
middle_index = len(my_list) // 2
print("First:", my_list[0])
print("Middle:", my_list[middle_index])
print("Last:", my_list[-1])

# 5
mixed_data_types = [
    "Mohammad",
    27,
    180,
    "Single",
    "Baghdad"
]

# 6
it_companies = [
    "Facebook",
    "Google",
    "Microsoft",
    "Apple",
    "IBM",
    "Oracle",
    "Amazon"
]

# 7
print(it_companies)

# 8
print("Number of companies:", len(it_companies))

# 9
middle_index = len(it_companies) // 2
print("First:", it_companies[0])
print("Middle:", it_companies[middle_index])
print("Last:", it_companies[-1])

# 10
it_companies[1] = "Google LLC"
print(it_companies)

# 11
it_companies.append("Tesla")
print(it_companies)

# 12
middle_index = len(it_companies) // 2
it_companies.insert(middle_index, "OpenAI")
print(it_companies)

# 13
it_companies[0] = it_companies[0].upper()
print(it_companies)

# 14
print("#; ".join(it_companies))

# 15
print("Google LLC" in it_companies)

# 16
it_companies.sort()
print(it_companies)

# 17
it_companies.reverse()
print(it_companies)

# 18
print(it_companies[:3])

# 19
print(it_companies[-3:])

# 20
middle_index = len(it_companies) // 2
if len(it_companies) % 2 == 0:
    print(it_companies[middle_index - 1:middle_index + 1])
else:
    print(it_companies[middle_index])

# 21
it_companies.pop(0)
print(it_companies)

# 22
middle_index = len(it_companies) // 2
if len(it_companies) % 2 == 0:
    del it_companies[middle_index - 1:middle_index + 1]
else:
    del it_companies[middle_index]
print(it_companies)

# 23
it_companies.pop()
print(it_companies)

# 24
it_companies.clear()
print(it_companies)

# 25
del it_companies

# 26
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node', 'Express', 'MongoDB']

joined = front_end + back_end
print(joined)

# 27
full_stack = joined.copy()

redux_index = full_stack.index("Redux")
full_stack.insert(redux_index + 1, "Python")
full_stack.insert(redux_index + 2, "SQL")

print(full_stack)

# =========================
# Level 2
# =========================

ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]

# 1
ages.sort()
print("Sorted:", ages)

print("Min:", min(ages))
print("Max:", max(ages))

# 2
ages.append(min(ages))
ages.append(max(ages))
print(ages)

# 3
n = len(ages)
middle = n // 2

if n % 2 == 0:
    median = (ages[middle - 1] + ages[middle]) / 2
else:
    median = ages[middle]

print("Median:", median)

# 4
average = sum(ages) / len(ages)
print("Average:", average)

# 5
age_range = max(ages) - min(ages)
print("Range:", age_range)

# 6
print("abs(min-average):", abs(min(ages) - average))
print("abs(max-average):", abs(max(ages) - average))

# 7
countries = [
    'China',
    'Russia',
    'USA',
    'Finland',
    'Sweden',
    'Norway',
    'Denmark'
]

middle = len(countries) // 2

if len(countries) % 2 == 0:
    print(countries[middle - 1:middle + 1])
else:
    print(countries[middle])

# 8
middle = (len(countries) + 1) // 2

first_half = countries[:middle]
second_half = countries[middle:]

print("First half:", first_half)
print("Second half:", second_half)

# 9
first, second, third, *scandic = countries

print("First:", first)
print("Second:", second)
print("Third:", third)
print("Scandic:", scandic)