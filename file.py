name = input()

with open("note.txt", "a") as file:
    file.write(name + "\n")

with open("note.txt", "r") as file:
    # print(file.read()) 
    # reads all the lines at once, returns them as it is

# ---------OR---------

    # for line in file:
    #     print(line.rstrip()) 
    # iterates over lines one by one, returns them as it is.
    # use rstrip() to remove extra /n inserted by print statement

# ---------OR---------

    # print(file.readlines()) 
    # reads all the lines, returns them as a list

# ---------OR---------

    allLines = file.readlines()
    print(allLines[0].rstrip())