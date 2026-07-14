import re

# =============================================================
# Day 18: Regular Expressions - Solutions
# =============================================================


# -------------------------------------------------------------
# Exercises: Level 1
# -------------------------------------------------------------

# 1. Most frequent word in a paragraph
paragraph = 'I love teaching. If you do not love teaching what else can you love. I love Python if you do not love something which can give you all the capabilities to develop an application what else can you love.'

words = re.findall(r'[a-zA-Z]+', paragraph)
word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1
result = sorted([(count, word) for word, count in word_count.items()], key=lambda x: x[0], reverse=True)

print(result)


# 2. Extract numbers and find distance between furthest particles
text = 'The position of some particles on the horizontal x-axis are -12, -4, -3 and -1 in the negative direction, 0 at origin, 4 and 8 in the positive direction'

t_point = re.findall(r'-?\d+', text)
points = [int(i) for i in t_point]
sorted_points = sorted(points)
distance = sorted_points[-1] - sorted_points[0]
print(distance)  # 20


# -------------------------------------------------------------
# Exercises: Level 2
# -------------------------------------------------------------

# 1. Check if a string is a valid Python variable
def is_valid_variable(txt):
    if re.fullmatch(r'[a-zA-Z_][a-zA-Z0-9_]*', txt):
        return True
    else:
        return False

print(is_valid_variable('first_name'))   # True
print(is_valid_variable('first-name'))   # False
print(is_valid_variable('1first_name'))  # False
print(is_valid_variable('firstname'))    # True


# -------------------------------------------------------------
# Exercises: Level 3
# -------------------------------------------------------------

# 1. Clean text and find most frequent words
sentence = '''%I $am@% a %tea@cher%, &and& I lo%#ve %tea@ching%;. There $is nothing; &as& mo@re rewarding as educa@ting &and& @emp%o@wering peo@ple. ;I found tea@ching m%o@re interesting tha@n any other %jo@bs. %Do@es thi%s mo@tivate yo@u to be a tea@cher!?'''


def clean_text(txt):
    return re.sub(r'[^a-zA-Z ]', '', txt)


def most_frequent_words(text):
    stop_words = ['a', 'an', 'as', 'on', 'in', 'the', 'and', 'or', 'is', 'at', 'to', 'be', 'of', 'for', 'it', 'more']
    words = re.findall(r'[a-zA-Z]+', text)
    word_count = {}
    for word in words:
        if word.lower() not in stop_words:
            word_count[word] = word_count.get(word, 0) + 1
    return sorted([(count, word) for word, count in word_count.items() if count > 1], key=lambda x: x[0], reverse=True)


cleaned_text = clean_text(sentence)
print(cleaned_text)
print(most_frequent_words(cleaned_text))  # [(3, 'I'), (2, 'teaching'), (2, 'teacher')]