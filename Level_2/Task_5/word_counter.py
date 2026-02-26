filename = "demo.txt"

with open(filename, 'r') as file:
    content = file.read().lower()

for char in ['.', ',', '!', '?', ';', ':', '"', "'", '(', ')','\n','\t']:
    content = content.replace(char, '')

words = content.split()
word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

for word in sorted(word_count.keys()):
    print(f"{word}: {word_count[word]}")