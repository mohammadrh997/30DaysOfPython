# Day 15: 30 Days of python programming



# SyntaxError
# print 'hello world'       # error
print('hello world')      # fix

# NameError
# print(age)                # error
age = 25
print(age)                # fix

# IndexError
numbers = [1, 2, 3, 4, 5]
# numbers[5]                # error
numbers[4]                # fix

# ModuleNotFoundError
# import maths              # error
import math               # fix

# AttributeError
math.PI                   # error
math.pi                   # fix

# KeyError
user = {'name': 'Asab', 'age': 250, 'country': 'Finland'}
user['county']            # error
user['country']           # fix

# TypeError
4 + '3'                   # error
4 + int('3')              # fix

# ImportError
from math import power    # error
from math import pow      # fix

# ValueError
int('12a')                # error
int('12')                 # fix

# ZeroDivisionError
1/0                       # error
1/1                       # fix