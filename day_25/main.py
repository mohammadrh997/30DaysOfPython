import pandas as pd 
import numpy  as np 

# df = pd.read_csv(r'day_25/weight-height.csv')
# print(df.describe())
# heights = df['Height'] # this is now a series
# print(heights)


data = [
    {"Name": "Asabeneh", "Country":"Finland","City":"Helsinki"},
    {"Name": "David", "Country":"UK","City":"London"},
    {"Name": "John", "Country":"Sweden","City":"Stockholm"}]
df = pd.DataFrame(data)
print(df)

weights = [74, 78, 69]
df['Weight'] = weights
print(df)


heights = [173, 175, 169]
df['Height'] = heights
print(df)

df['Height'] = df['Height'] * 0.01
print(df)

df['BMI'] = df['Weight'] / (df['Height'] * df['Height'])
print(df)

df['BMI'] = round(df['BMI'],1)
print(df)

birth_year = ['1769', '1985', '1990']
current_year = pd.Series(2020, index=[0, 1,2])
df['Birth Year'] = birth_year
df['Current Year'] = current_year
print(df)

print(df['Birth Year'].dtype)
df['Birth Year'] = df['Birth Year'].astype('int')
df['Current Year'] = df['Current Year'].astype('int')

ages = df['Current Year'] - df['Birth Year']
print(ages)

df['Ages'] = ages
print(df)

mean = (35 + 30)/ 2
print('Mean: ',mean)	#it is good to add some description to the output, so we know what is what

print(df[df['Ages'] > 120])