text = input("Input name of file:")

with open(text, "r") as file:
    lines = file.readlines()

print(lines)
