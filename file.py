name = input()

with open("names.txt", "a") as file:
    file.write(name + "\n")