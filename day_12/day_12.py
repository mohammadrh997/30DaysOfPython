# Day 12: 30 Days of python programming


#level 1
import random
import string

# 1. Generate a six character random_user_id
def random_user_id():
    characters = string.ascii_letters + string.digits
    user_id = ''
    for i in range(6):
        user_id += random.choice(characters)
    return user_id

print(random_user_id())  # e.g. '1ee33d'


# 2. Generate multiple IDs based on user input
def user_id_gen_by_user():
    characters = string.ascii_letters + string.digits
    num_chars = int(input('Number of characters per ID: '))
    num_ids = int(input('Number of IDs to generate: '))

    ids = []
    for i in range(num_ids):
        user_id = ''
        for j in range(num_chars):
            user_id += random.choice(characters)
        ids.append(user_id)

    return '\n'.join(ids)


print(user_id_gen_by_user())


# 3. Generate an rgb color
def rgb_color_gen():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return f'rgb({r},{g},{b})'

print(rgb_color_gen())  # e.g. rgb(125,244,255)

#level 2
# 1. List of hexadecimal colors
def list_of_hexa_colors(number):
    hex_chars = '0123456789abcdef'
    colors = []
    for i in range(number):
        color = '#'
        for j in range(6):
            color += random.choice(hex_chars)
        colors.append(color)
    return colors

print(list_of_hexa_colors(3))  # e.g. ['#a3e12f','#03ed55','#eb3d2b']


# 2. List of rgb colors
def list_of_rgb_colors(number):
    colors = []
    for i in range(number):
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        colors.append(f'rgb({r},{g},{b})')
    return colors

print(list_of_rgb_colors(3))


# 3. Generate either hexa or rgb colors
def generate_colors(color_type, number):
    if color_type == 'hexa':
        return list_of_hexa_colors(number)
    elif color_type == 'rgb':
        return list_of_rgb_colors(number)
    else:
        return 'Please specify "hexa" or "rgb"'

print(generate_colors('hexa', 3))
print(generate_colors('rgb', 1))

# level 3

# 1. Shuffle a list
def shuffle_list(lst):
    shuffled = lst.copy()
    random.shuffle(shuffled)
    return shuffled

print(shuffle_list([1, 2, 3, 4, 5]))


# 2. Seven unique random numbers between 0-9
def unique_random_numbers():
    numbers = list(range(10))
    random.shuffle(numbers)
    return numbers[:7]

print(unique_random_numbers())