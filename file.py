name = input()

with open("note.txt", "a") as file:
    file.write(name + "\n")

with open("note.txt", "r") as file:
    # print(file.read()) 

# ---------OR---------

    # for line in file:
    #     print(line.rstrip())

# ---------OR---------
    print(file.readlines())