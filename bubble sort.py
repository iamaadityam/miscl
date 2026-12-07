lst = input()
lst = list(map(int, lst.split()))

def bubblesort(lst):
    for j in range(len(lst)): #outer iteration loop
        for i in range(1, len(lst)): #inner iteration loop
            if lst[i-1]>lst[i]:
                lst[i-1],lst[i] = lst[i],lst[i-1]
    return lst
print(bubblesort(lst)) #O(n2), iterates over every element twice [n(n-1)/2]