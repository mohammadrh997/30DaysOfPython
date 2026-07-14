import requests
from bs4 import BeautifulSoup
import json

# url = 'http://www.bu.edu/president/boston-university-facts-stats/'
# response = requests.get(url)
# soup = BeautifulSoup(response.content, 'html.parser')

# data = {}

# # Extract stat cards (Research Expenditures, Classrooms, etc.)
# for article in soup.find_all('article', {'class': 'bu-stat-single'}):
#     title = article.find('h3', {'class': 'bu-stat-title'})
#     values = article.find_all('span', {'class': 'bu-stat-value-field'})
#     if title and values:
#         value = ''.join(v.get_text(strip=True) for v in values)
#         data[title.get_text(strip=True)] = value

# # Extract list items (Student Body, Faculty, etc.)
# for li in soup.find_all('li'):
#     label = li.find('span', {'class': 'stat-label'})
#     figure = li.find('span', {'class': 'stat-figure'})
#     if label and figure:
#         data[label.get_text(strip=True)] = figure.get_text(strip=True)

# with open('day_22/bu_facts.json', 'w', encoding='utf-8') as f:
#     json.dump(data, f, indent=4, ensure_ascii=False)

# print(data)

# url = 'https://en.wikipedia.org/wiki/List_of_datasets_for_machine-learning_research'
# headers = {'User-Agent': 'Mozilla/5.0'}
# response = requests.get(url, headers=headers)
# soup = BeautifulSoup(response.content, 'html.parser')

# datasets = []
# tables = soup.find_all('table', {'class': 'wikitable'})

# for table in tables:
#     for row in table.find_all('tr')[1:]:
#         cols = row.find_all(['td', 'th'])
#         if len(cols) >= 2:
#             datasets.append({
#                 'name': cols[0].get_text(strip=True),
#                 'description': cols[1].get_text(strip=True) if len(cols) > 1 else ''
#             })

# with open('day_22/uci_datasets.json', 'w', encoding='utf-8') as f:
#     json.dump(datasets, f, indent=4, ensure_ascii=False)

# print(f'Saved {len(datasets)} datasets')

url = 'https://en.wikipedia.org/wiki/List_of_presidents_of_the_United_States'
headers = {'User-Agent': 'Mozilla/5.0'}
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.content, 'html.parser')

presidents = []
table = soup.find('table', {'class': 'wikitable'})

for row in table.find_all('tr')[1:]:
    cols = row.find_all(['td', 'th'])
    if len(cols) >= 3:
        presidents.append({
            'name': cols[0].get_text(strip=True),
            'term': cols[1].get_text(strip=True) if len(cols) > 1 else '',
            'party': cols[2].get_text(strip=True) if len(cols) > 2 else ''
        })

with open('day_22/presidents.json', 'w', encoding='utf-8') as f:
    json.dump(presidents, f, indent=4, ensure_ascii=False)

print(f'Saved {len(presidents)} presidents')
