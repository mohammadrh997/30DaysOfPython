# =============================================================
# Day 20: Python Package Manager - Solutions
# =============================================================

import requests
import re
from statistics import mean, median, stdev
from bs4 import BeautifulSoup


# -------------------------------------------------------------
# Exercise 1: 10 most frequent words in Romeo and Juliet
# -------------------------------------------------------------

response = requests.get('http://www.gutenberg.org/files/1112/1112.txt')
content = response.text

words = re.findall(r'[a-zA-Z]+', content)
word_count = {}
for word in words:
    word_count[word.lower()] = word_count.get(word.lower(), 0) + 1

result = sorted([(count, word) for word, count in word_count.items()], key=lambda x: x[0], reverse=True)[:10]
print('10 most frequent words in Romeo and Juliet:')
print(result)


# -------------------------------------------------------------
# Exercise 2: Cats API
# -------------------------------------------------------------

response = requests.get('https://api.thecatapi.com/v1/breeds')
cats = response.json()

# Extract weights (metric) — format is like "3 - 5" so we take the average of range
weights = []
for cat in cats:
    try:
        w = cat['weight']['metric']
        low, high = w.split(' - ')
        weights.append((int(low) + int(high)) / 2)
    except:
        pass

# Extract lifespans — format is like "12 - 16"
lifespans = []
for cat in cats:
    try:
        l = cat['life_span']
        low, high = l.split(' - ')
        lifespans.append((int(low) + int(high)) / 2)
    except:
        pass

print('\nCat Weights (metric kg):')
print(f'Min: {min(weights)}, Max: {max(weights)}, Mean: {mean(weights):.2f}, Median: {median(weights)}, Std: {stdev(weights):.2f}')

print('\nCat Lifespans (years):')
print(f'Min: {min(lifespans)}, Max: {max(lifespans)}, Mean: {mean(lifespans):.2f}, Median: {median(lifespans)}, Std: {stdev(lifespans):.2f}')

# Frequency table of country and breed
country_breed = {}
for cat in cats:
    country = cat.get('origin', 'Unknown')
    breed = cat.get('name', 'Unknown')
    if country not in country_breed:
        country_breed[country] = []
    country_breed[country].append(breed)

print('\nCountry and Breed frequency:')
for country, breeds in sorted(country_breed.items()):
    print(f'{country}: {breeds}')


# -------------------------------------------------------------
# Exercise 3: Countries API (using alternative working URL)
# -------------------------------------------------------------

response = requests.get('https://restcountries.com/v3.1/all')
countries = response.json()

# 10 largest countries by area
largest = sorted(countries, key=lambda x: x.get('area', 0), reverse=True)[:10]
print('\n10 Largest Countries:')
for c in largest:
    print(f"{c['name']['common']}: {c.get('area', 0)} km²")

# 10 most spoken languages
lang_count = {}
for country in countries:
    for lang in country.get('languages', {}).values():
        lang_count[lang] = lang_count.get(lang, 0) + 1

top_langs = sorted([(count, lang) for lang, count in lang_count.items()], key=lambda x: x[0], reverse=True)[:10]
print('\n10 Most Spoken Languages:')
print(top_langs)

# Total number of languages
print(f'\nTotal number of languages: {len(lang_count)}')


# -------------------------------------------------------------
# Exercise 4: Read UCI datasets page with BeautifulSoup
# -------------------------------------------------------------


url = 'https://archive.ics.uci.edu/datasets'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# Find all dataset names
datasets = soup.find_all('h2')
print(f'Number of datasets found: {len(datasets)}')
for dataset in datasets[:10]:
    print(dataset.text.strip())