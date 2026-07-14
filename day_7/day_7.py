# Day 7: 30 Days of python programming

# Given sets and list
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]


# =========================
# Exercises: Level 1
# =========================

# 1. Find the length of the set it_companies
print("Length of it_companies:", len(it_companies))

# 2. Add 'Twitter' to it_companies
it_companies.add('Twitter')
print("After adding Twitter:", it_companies)

# 3. Insert multiple IT companies at once
it_companies.update(['Tesla', 'Intel', 'Samsung'])
print("After adding multiple companies:", it_companies)

# 4. Remove one of the companies
it_companies.remove('Google')
print("After removing Google:", it_companies)

# 5. Difference between remove and discard
print("remove() gives an error if the item does not exist")
print("discard() does not give an error if the item does not exist")

# Example:
# it_companies.remove('NotExist')   # KeyError
it_companies.discard('NotExist')    # no error


# =========================
# Exercises: Level 2
# =========================

# 1. Join A and B
print("A union B:", A.union(B))
print("A | B:", A | B)

# 2. Find A intersection B
print("A intersection B:", A.intersection(B))
print("A & B:", A & B)

# 3. Is A subset of B?
print("Is A subset of B?", A.issubset(B))

# 4. Are A and B disjoint sets?
print("Are A and B disjoint?", A.isdisjoint(B))

# 5. Join A with B and B with A
print("A joined with B:", A.union(B))
print("B joined with A:", B.union(A))

# 6. Symmetric difference between A and B
print("Symmetric difference:", A.symmetric_difference(B))
print("A ^ B:", A ^ B)

# 7. Delete the sets completely
del A
del B


# =========================
# Exercises: Level 3
# =========================

# 1. Convert ages to a set and compare length
age_set = set(age)

print("Age list:", age)
print("Age set:", age_set)

print("Length of age list:", len(age))
print("Length of age set:", len(age_set))

if len(age) > len(age_set):
    print("The list is bigger because it keeps duplicate values.")
elif len(age) < len(age_set):
    print("The set is bigger.")
else:
    print("They have the same length.")

# 2. Difference between string, list, tuple and set
print("String: text data, ordered, immutable")
print("List: ordered, changeable, allows duplicates")
print("Tuple: ordered, unchangeable, allows duplicates")
print("Set: unordered, changeable, does not allow duplicates")

# 3. Count unique words in the sentence
sentence = "I am a teacher and I love to inspire and teach people"

words = sentence.split()
unique_words = set(words)

print("Words:", words)
print("Unique words:", unique_words)
print("Number of unique words:", len(unique_words))