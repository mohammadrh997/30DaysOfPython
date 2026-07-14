(lambda a, b: a + b)(2,3)

# Day 13: 30 Days of python programming

# 1. Filter only negative and zero in the list using list comprehension
numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
non_positive = [n for n in numbers if n <= 0]
print(non_positive)  # [-4, -3, -2, -1, 0]


# 2. Flatten the list of lists to a one dimensional list
list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened_numbers = [num for sublist in list_of_lists for num in sublist]
print(flattened_numbers)  # [1, 2, 3, 4, 5, 6, 7, 8, 9]


# 3. Create the list of tuples (i, i^0, i^1, i^2, i^3, i^4, i^5)
power_table = [tuple([i] + [i ** j for j in range(6)]) for i in range(11)]
print(power_table)


# 4. Flatten the list and create [COUNTRY, COD, CITY]
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
flattened_countries = [[country.upper(), country[:3].upper(), city.upper()] for [(country, city)] in countries]
print(flattened_countries)
# [['FINLAND', 'FIN', 'HELSINKI'], ['SWEDEN', 'SWE', 'STOCKHOLM'], ['NORWAY', 'NOR', 'OSLO']]


# 5. Change the list to a list of dictionaries
countries_dicts = [{'country': country.upper(), 'city': city.upper()} for [(country, city)] in countries]
print(countries_dicts)
# [{'country': 'FINLAND', 'city': 'HELSINKI'}, {'country': 'SWEDEN', 'city': 'STOCKHOLM'}, {'country': 'NORWAY', 'city': 'OSLO'}]


# 6. Change the list of lists to a list of concatenated strings
names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
full_names = [f'{first} {last}' for [(first, last)] in names]
print(full_names)
# ['Asabeneh Yetayeh', 'David Smith', 'Donald Trump', 'Bill Gates']


# 7. Lambda function to solve slope and y-intercept of linear functions
slope = lambda x1, y1, x2, y2: (y2 - y1) / (x2 - x1)
y_intercept = lambda x1, y1, x2, y2: y1 - slope(x1, y1, x2, y2) * x1

print(slope(1, 2, 3, 4))         # 1.0
print(y_intercept(1, 2, 3, 4))   # 1.0
