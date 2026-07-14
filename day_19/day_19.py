import json
import re

# =============================================================
# Day 19: File Handling - Solutions
# =============================================================


# -------------------------------------------------------------
# Exercises: Level 1
# -------------------------------------------------------------

# 1. Count number of lines and words in a text file
def count_lines_words(file):
    with open(file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        count = sum(len(line.split()) for line in lines)
    print(f'Lines: {len(lines)}, Words: {count}')

count_lines_words('day_19/obama_speech.txt')
count_lines_words('day_19/michelle_obama_speech.txt')
count_lines_words('day_19/donald_speech.txt')
count_lines_words('day_19/melina_trump_speech.txt')


# 2. Ten most spoken languages
def most_spoken_languages(filename, number):
    with open(filename, 'r', encoding='utf-8') as f:
        person_list = json.load(f)
    language = {}
    for con in person_list:
        for lang in con['languages']:
            language[lang] = language.get(lang, 0) + 1
    return sorted([(count, lang) for lang, count in language.items()], key=lambda x: x[0], reverse=True)[:number]

print(most_spoken_languages('day_19/countries_data.json', 10))
print(most_spoken_languages('day_19/countries_data.json', 3))


# 3. Ten most populated countries
def most_populated_countries(filename, number):
    with open(filename, 'r', encoding='utf-8') as f:
        person_list = json.load(f)
    countries = {}
    for con in person_list:
        countries[con['name']] = con['population']
    return sorted([{'country': name, 'population': pop} for name, pop in countries.items()], key=lambda x: x['population'], reverse=True)[:number]

print(most_populated_countries('day_19/countries_data.json', 10))
print(most_populated_countries('day_19/countries_data.json', 3))


# -------------------------------------------------------------
# Exercises: Level 2
# -------------------------------------------------------------

# 1. Extract incoming email addresses from email_exchange_big.txt
def extract_emails(file):
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    return re.findall(r'From:\s+([a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+)', content)

print(extract_emails('day_19/email_exchanges_big.txt'))


# 2 & 3. Find most common words in a file
def find_most_common_words(filename, number):
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    words = re.findall(r'[a-zA-Z]+', content)
    word_count = {}
    for word in words:
        word_count[word.lower()] = word_count.get(word.lower(), 0) + 1
    return sorted([(count, word) for word, count in word_count.items()], key=lambda x: x[0], reverse=True)[:number]

print(find_most_common_words('day_19/obama_speech.txt', 10))
print(find_most_common_words('day_19/michelle_obama_speech.txt', 10))
print(find_most_common_words('day_19/donald_speech.txt', 10))
print(find_most_common_words('day_19/melina_trump_speech.txt', 10))


# 4. Check similarity between two texts
stop_words = ['i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you',
              'your', 'yours', 'yourself', 'yourselves', 'he', 'him', 'his', 'himself',
              'she', 'her', 'hers', 'herself', 'it', 'its', 'itself', 'they', 'them',
              'their', 'theirs', 'themselves', 'what', 'which', 'who', 'whom', 'this',
              'that', 'these', 'those', 'am', 'is', 'are', 'was', 'were', 'be', 'been',
              'being', 'have', 'has', 'had', 'having', 'do', 'does', 'did', 'doing',
              'a', 'an', 'the', 'and', 'but', 'if', 'or', 'as', 'of', 'at', 'by',
              'for', 'with', 'to', 'from', 'in', 'out', 'on', 'so', 'than', 'will',
              'not', 'no', 'can', 'just', 'now', 's', 't']

def clean_text(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    return re.findall(r'[a-zA-Z]+', content.lower())

def remove_support_words(words):
    return [word for word in words if word not in stop_words]

def check_text_similarity(file1, file2):
    words1 = set(remove_support_words(clean_text(file1)))
    words2 = set(remove_support_words(clean_text(file2)))
    common = words1.intersection(words2)
    similarity = len(common) / len(words1.union(words2)) * 100
    return f'Similarity: {similarity:.2f}%'

print(check_text_similarity('day_19/michelle_obama_speech.txt', 'day_19/melina_trump_speech.txt'))


# 5. Ten most repeated words in romeo_and_juliet.txt
print(find_most_common_words('day_19/romeo_and_juliet.txt', 10))


# 6. Read hacker_news.csv and count lines
with open('day_19/hacker_news.csv', 'r', encoding='utf-8') as f:
    lines = f.readlines()

python_count = len([line for line in lines if re.search(r'python', line, re.I)])
javascript_count = len([line for line in lines if re.search(r'javascript', line, re.I)])
java_count = len([line for line in lines if re.search(r'\bJava\b', line) and not re.search(r'JavaScript', line, re.I)])

print(f'Python lines: {python_count}')
print(f'JavaScript lines: {javascript_count}')
print(f'Java (not JavaScript) lines: {java_count}')