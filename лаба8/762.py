input_file = input("Введіть ім'я файлу що скопіювати: ")
output_file = input("Введіть файл куди скопіювати:")

file=  open(input_file, "r") 
content = file.read()
file.close()

with open(output_file, "w") as fout:
    fout.write(content)
