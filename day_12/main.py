# main.py file
import mymodule
print(mymodule.generate_full_name('Asabeneh', 'Yetayeh')) # Asabeneh Yetayeh

# import the module
import os
print(os.getcwd())
# Creating a directory
os.mkdir('directory_name')
# Changing the current directory
os.chdir('directory_name')
# Getting current working directory
print(os.getcwd())
os.chdir(r'C:\Users\mohammadrh\Desktop\python\30DaysOfPython')
print(os.getcwd())
os.rmdir('directory_name')




from statistics import * # importing all the statistics modules
ages = [20, 20, 4, 24, 25, 22, 26, 20, 23, 22, 26]
print(mean(ages))       # ~22.9
print(median(ages))     # 23
print(mode(ages))       # 20
print(stdev(ages))      # ~2.3



