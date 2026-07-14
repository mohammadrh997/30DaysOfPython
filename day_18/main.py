import re

sentence = '''%I $am@% a %tea@cher%, &and& I lo%#ve %tea@ching%;. There $is nothing; &as& mo@re rewarding as educa@ting &and& @emp%o@wering peo@ple. ;I found tea@ching m%o@re interesting tha@n any other %jo@bs. %Do@es thi%s mo@tivate yo@u to be a tea@cher!?'''

def clean_text(txt):
    # Remove all non-letter characters except spaces
    cleaned = re.sub(r'[^a-zA-Z ]', '', txt)
    # Remove extra spaces
    cleaned = re.sub(r' +', ' ', cleaned)
    return cleaned.strip()

def most_frequent_words(txt):
    words = txt.split()
    word_count = {}
    for word in words:
        word_count[word] = word_count.get(word, 0) + 1
    result = sorted([(count, word) for word, count in word_count.items()], key=lambda x: x[0], reverse=True)
    return result[:3]

cleaned_text = clean_text(sentence)
print(cleaned_text)
# I am a teacher and I love teaching There is nothing as more rewarding as educating and empowering people I found teaching more interesting than any other jobs Does this motivate you to be a teacher

print(most_frequent_words(cleaned_text))
# [(3, 'I'), (2, 'teaching'), (2, 'teacher')]