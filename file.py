name = input()

file = open("names.txt", "a")
file.write(name + "\n")
file.close()