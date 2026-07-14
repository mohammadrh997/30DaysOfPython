# Day 6: 30 Days of python programming

# Level 1

# 1. Create an empty tuple
empty_tuple = ()
print("Empty tuple:", empty_tuple)

# 2. Create tuples for brothers and sisters
brothers = ("Ahmed", "Ali")
sisters = ("Sara", "Noor")

print("Brothers:", brothers)
print("Sisters:", sisters)

# 3. Join brothers and sisters tuples
siblings = brothers + sisters
print("Siblings:", siblings)

# 4. How many siblings do you have?
print("Number of siblings:", len(siblings))

# 5. Add father and mother to family_members
family_members = siblings + ("Mohammed", "Fatima")
print("Family members:", family_members)


# Level 2

# 1. Unpack siblings and parents from family_members
*siblings_unpacked, father, mother = family_members

print("Siblings unpacked:", siblings_unpacked)
print("Father:", father)
print("Mother:", mother)

# 2. Create fruits, vegetables and animal products tuples
fruits = ("banana", "orange", "mango", "lemon")
vegetables = ("tomato", "potato", "cabbage", "onion", "carrot")
animal_products = ("milk", "meat", "egg", "cheese")

food_stuff_tp = fruits + vegetables + animal_products
print("Food stuff tuple:", food_stuff_tp)

# 3. Change food_stuff_tp tuple to list
food_stuff_lt = list(food_stuff_tp)
print("Food stuff list:", food_stuff_lt)

# 4. Slice out the middle item or items
length = len(food_stuff_tp)
middle = length // 2

if length % 2 == 0:
    middle_items = food_stuff_tp[middle - 1:middle + 1]
else:
    middle_items = food_stuff_tp[middle]

print("Middle item/items:", middle_items)

# 5. Slice out first three and last three items
first_three_items = food_stuff_lt[:3]
last_three_items = food_stuff_lt[-3:]

print("First three items:", first_three_items)
print("Last three items:", last_three_items)

# 6. Delete food_stuff_tp completely
del food_stuff_tp

# 7. Check if item exists in tuple
nordic_countries = ("Denmark", "Finland", "Iceland", "Norway", "Sweden")

print("Is Estonia a nordic country?", "Estonia" in nordic_countries)
print("Is Iceland a nordic country?", "Iceland" in nordic_countries)