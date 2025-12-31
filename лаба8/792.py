file = open("input.txt", "r")
text = file.read()
file.close()

words = text.split()

freq = {}
for word in words:
    freq[word] = freq.get(word, 0) + 1

items = [(count, word) for word, count in freq.items()]

items.sort(key=lambda x: (-x[0], x[1]))

for count, word in items:
    print(word)
