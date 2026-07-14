# Day 11: 30 Days of python programming
from countries_data import countries_data

# Level 1

def add_two_numbers(a, b):
    return a + b


def area_of_circle(r):
    return 3.14 * r * r


def add_all_nums(*args):
    total = 0

    for num in args:
        if not isinstance(num, (int, float)):
            return "All items must be numbers"
        total += num

    return total


def convert_celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32


def check_season(month):
    month = month.lower()

    if month in ['september', 'october', 'november']:
        return 'Autumn'
    elif month in ['december', 'january', 'february']:
        return 'Winter'
    elif month in ['march', 'april', 'may']:
        return 'Spring'
    elif month in ['june', 'july', 'august']:
        return 'Summer'
    else:
        return 'Invalid month'


def calculate_slope(x1, y1, x2, y2):
    return (y2 - y1) / (x2 - x1)


def solve_quadratic_eqn(a, b, c):
    d = b ** 2 - 4 * a * c

    if d < 0:
        return "No real solutions"

    x1 = (-b + d ** 0.5) / (2 * a)
    x2 = (-b - d ** 0.5) / (2 * a)

    return x1, x2


def print_list(lst):
    for item in lst:
        print(item)


def reverse_list(lst):
    reversed_list = []

    for i in range(len(lst) - 1, -1, -1):
        reversed_list.append(lst[i])

    return reversed_list


def capitalize_list_items(lst):
    result = []

    for item in lst:
        result.append(str(item).capitalize())

    return result


def add_item(lst, item):
    lst.append(item)
    return lst


def remove_item(lst, item):
    if item in lst:
        lst.remove(item)

    return lst


def sum_of_numbers(n):
    total = 0

    for i in range(n + 1):
        total += i

    return total


def sum_of_odds(n):
    total = 0

    for i in range(n + 1):
        if i % 2 != 0:
            total += i

    return total


def sum_of_even(n):
    total = 0

    for i in range(n + 1):
        if i % 2 == 0:
            total += i

    return total


# Level 2

def evens_and_odds(n):
    evens = 0
    odds = 0

    for i in range(n + 1):
        if i % 2 == 0:
            evens += 1
        else:
            odds += 1

    print(f"The number of odds are {odds}.")
    print(f"The number of evens are {evens}.")


def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result *= i

    return result


def is_empty(item):
    return len(item) == 0


def calculate_mean(lst):
    return sum(lst) / len(lst)


def calculate_median(lst):
    lst.sort()
    length = len(lst)

    if length % 2 == 0:
        middle1 = lst[length // 2]
        middle2 = lst[length // 2 - 1]
        return (middle1 + middle2) / 2

    return lst[length // 2]


def calculate_mode(lst):
    mode = None
    max_count = 0

    for item in lst:
        count = lst.count(item)

        if count > max_count:
            max_count = count
            mode = item

    return mode


def calculate_range(lst):
    return max(lst) - min(lst)


def calculate_variance(lst):
    mean = calculate_mean(lst)

    total = 0

    for num in lst:
        total += (num - mean) ** 2

    return total / len(lst)


def calculate_std(lst):
    return calculate_variance(lst) ** 0.5


def greet(name="Guest"):
    print(f"Hello, {name}!")


def show_args(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


# Level 3

def is_prime(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def all_items_unique(lst):
    return len(lst) == len(set(lst))


def same_data_type(lst):
    first_type = type(lst[0])

    for item in lst:
        if type(item) != first_type:
            return False

    return True


def is_valid_variable(variable):
    return variable.isidentifier()


def most_spoken_languages(n=10):
    languages = {}

    for country in countries_data:
        for language in country['languages']:
            if language in languages:
                languages[language] += 1
            else:
                languages[language] = 1

    result = []

    for language, count in languages.items():
        result.append((count, language))

    result.sort(reverse=True)

    return result[:n]


def most_populated_countries(n=10):
    countries = []

    for country in countries_data:
        countries.append(
            (country['population'], country['name'])
        )

    countries.sort(reverse=True)

    return countries[:n]





# Test Examples

print(add_two_numbers(2, 3))
print(area_of_circle(10))
print(add_all_nums(1, 2, 3, 4))
print(convert_celsius_to_fahrenheit(25))
print(check_season("June"))
print(calculate_slope(1, 2, 3, 6))
print(solve_quadratic_eqn(1, -3, 2))
print(reverse_list([1, 2, 3, 4, 5]))
print(capitalize_list_items(["apple", "banana"]))
print(sum_of_numbers(10))
print(sum_of_odds(10))
print(sum_of_even(10))

evens_and_odds(100)

print(factorial(5))
print(is_empty([]))
print(calculate_mean([1, 2, 3, 4, 5]))
print(calculate_median([1, 2, 3, 4, 5]))
print(calculate_mode([1, 2, 2, 3, 3, 3]))
print(calculate_range([1, 2, 3, 4, 5]))
print(calculate_variance([1, 2, 3, 4, 5]))
print(calculate_std([1, 2, 3, 4, 5]))

greet()
greet("Alice")

show_args(name="Alice", age=30, city="New York")

print(is_prime(17))
print(all_items_unique([1, 2, 3, 4]))
print(same_data_type([1, 2, 3]))
print(is_valid_variable("my_variable"))

print(most_spoken_languages(10))
print(most_populated_countries(10))