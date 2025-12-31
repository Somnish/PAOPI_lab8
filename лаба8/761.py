text = input("Input words:")

file = open("output.txt", "w")
file.write(text)
file.close()

file = open("output.txt", "r")
data = file.read().split()
file.close()

for word in data:
    print(word)

