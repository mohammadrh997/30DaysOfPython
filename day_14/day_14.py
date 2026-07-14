# Day 14: 30 Days of python programming

from countries_data import countries_data
from functools import reduce

countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


# ---------- Exercises: Level 1 ----------

# 1. Difference between map, filter, and reduce
# map()    -> applies a function to every item in an iterable, returns a new iterable
#             of the same length, with transformed values.
# filter() -> applies a function (that returns True/False) to every item,
#             returns only the items for which the function returned True.
# reduce() -> applies a function cumulatively to the items of an iterable,
#             reducing it down to a single value (e.g. a sum or total).

# 2. Difference between higher order function, closure, and decorator
# Higher order function -> a function that takes another function as an argument,
#                           or returns a function as its result.
# Closure                -> a nested (inner) function that remembers and has access
#                           to variables from its enclosing (outer) function's scope,
#                           even after the outer function has finished running.
# Decorator              -> a specific use of a higher order function/closure that
#                           wraps another function to add extra behavior to it,
#                           without modifying its original code (using @syntax).


# 3. Define a "call" function before map, filter, reduce - basic example
def square(x):
    return x ** 2


squared_demo = map(square, [1, 2, 3])
print(list(squared_demo))  # [1, 4, 9]


# 4. Print each country using a for loop
for country in countries:
    print(country)


# 5. Print each name using a for loop
for name in names:
    print(name)


# 6. Print each number using a for loop
for number in numbers:
    print(number)


# ---------- Exercises: Level 2 ----------

# 1. Use map to create a new list with countries in uppercase
countries_upper = list(map(lambda c: c.upper(), countries))
print(countries_upper)
# ['ESTONIA', 'FINLAND', 'SWEDEN', 'DENMARK', 'NORWAY', 'ICELAND']


# 2. Use map to create a new list with each number squared
numbers_squared = list(map(lambda n: n ** 2, numbers))
print(numbers_squared)
# [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]


# 3. Use map to change each name to uppercase
names_upper = list(map(lambda n: n.upper(), names))
print(names_upper)
# ['ASABENEH', 'LIDIYA', 'ERMIAS', 'ABRAHAM']


# 4. Use filter to filter out countries containing 'land'
countries_with_land = list(filter(lambda c: 'land' in c.lower(), countries))
print(countries_with_land)
# ['Finland', 'Iceland']


# 5. Use filter to filter out countries having exactly six characters
countries_six_chars = list(filter(lambda c: len(c) == 6, countries))
print(countries_six_chars)
# ['Sweden', 'Norway']


# 6. Use filter to filter out countries with six letters or more
countries_six_plus = list(filter(lambda c: len(c) >= 6, countries))
print(countries_six_plus)
# ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']


# 7. Use filter to filter out countries starting with 'E'
countries_starting_e = list(filter(lambda c: c.startswith('E'), countries))
print(countries_starting_e)
# ['Estonia']


# 8. Chain two or more list iterators
# Example: get countries with 6+ letters, then uppercase them, then sum their lengths
chained = reduce(
    lambda total, c: total + len(c),
    map(lambda c: c.upper(), filter(lambda c: len(c) >= 6, countries)),
    0
)
print(chained)  # sum of lengths of all countries (all have >=6 chars): 39


# 9. get_string_lists - returns only string items from a list
def get_string_lists(lst):
    return list(filter(lambda item: isinstance(item, str), lst))


mixed_list = ['Asabeneh', 10, 'Python', 3.14, True, 'Finland']
print(get_string_lists(mixed_list))
# ['Asabeneh', 'Python', 'Finland']


# 10. Use reduce to sum all the numbers
total_sum = reduce(lambda total, n: total + n, numbers)
print(total_sum)  # 55


# 11. Use reduce to concatenate all countries into a sentence
sentence = reduce(lambda acc, c: acc + ', ' + c, countries[1:], countries[0])
# Replace the last comma with ", and" for proper English
last_comma_index = sentence.rfind(',')
sentence = sentence[:last_comma_index] + ', and' + sentence[last_comma_index + 1:]
sentence += ' are north European countries'
print(sentence)
# Estonia, Finland, Sweden, Denmark, Norway, and Iceland are north European countries


# 12. categorize_countries - returns countries matching a pattern
# NOTE: This requires the full countries list from data/countries.py.
# Paste that list into countries_full below to use this function.
countries_full = countries  # placeholder - replace with the full countries.py list


def categorize_countries(countries_list, pattern):
    return [c for c in countries_list if pattern.lower() in c.lower()]


print(categorize_countries(countries_full, 'land'))
# ['Finland', 'Iceland'] (with full list, would include more matches)


# 13. Dictionary - starting letters of countries and counts
def count_starting_letters(countries_list):
    letter_counts = {}
    for country in countries_list:
        first_letter = country[0].upper()
        letter_counts[first_letter] = letter_counts.get(first_letter, 0) + 1
    return letter_counts


print(count_starting_letters(countries_full))
# {'E': 1, 'F': 1, 'S': 1, 'D': 1, 'N': 1, 'I': 1}


# 14. get_first_ten_countries - first ten countries from countries list
# NOTE: Requires full countries.py list (200+ countries) for a real ten-item result.
def get_first_ten_countries(countries_list):
    return countries_list[:10]


print(get_first_ten_countries(countries_full))


# 15. get_last_ten_countries - last ten countries from countries list
def get_last_ten_countries(countries_list):
    return countries_list[-10:]


print(get_last_ten_countries(countries_full))


# ---------- Exercises: Level 3 ----------
# Requires countries_data.py content (list of dicts with name, capital, population, languages).
# Paste that data into countries_data below to use these functions.
# countries_data = []  # placeholder - paste the countries-data.py content here


# Sort countries by name
def sort_by_name(data):
    return sorted(data, key=lambda c: c['name'])


# Sort countries by capital
def sort_by_capital(data):
    return sorted(data, key=lambda c: c['capital'])


# Sort countries by population
def sort_by_population(data):
    return sorted(data, key=lambda c: c['population'], reverse=True)


# Ten most spoken languages
def most_spoken_languages(data, top_n=10):
    language_count = {}
    for country in data:
        for language in country['languages']:
            language_count[language] = language_count.get(language, 0) + 1
    sorted_languages = sorted(language_count.items(), key=lambda x: x[1], reverse=True)
    return sorted_languages[:top_n]


# Ten most populated countries
def most_populated_countries(data, top_n=10):
    sorted_countries = sort_by_population(data)
    return [(c['name'], c['population']) for c in sorted_countries[:top_n]]


# Example calls (uncomment once countries_data is populated):
print(sort_by_name(countries_data)[:5])
print(sort_by_capital(countries_data)[:5])
print(sort_by_population(countries_data)[:5])
print(most_spoken_languages(countries_data))
print(most_populated_countries(countries_data))