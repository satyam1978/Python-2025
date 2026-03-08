# # Program that  show how to use list methods
my_list = [1, 23, 13, 0.4, 5] #it can store any type of data
print("Original list:", my_list)

my_list.append(6) # it will add 6 at the end of the list
print("After append(6):", my_list)

my_list.sort() # it will sort the list
print("After sort():", my_list)

my_list.insert(2, "Ram") # it will add 99 at index 2
print("After insert(2, 'Ram'):", my_list)

my_list.remove(0.4) # it will remove 0.4 from the list
print("After remove(0.4):", my_list)

my_list.reverse() # it will reverse the list
print("After reverse():", my_list)

my_list.pop(4) # it will remove an element from the list based on index
print("After pop(4):", my_list)

my_list.clear() # it will clear the list
print("After clear():", my_list)

my_list.extend(["A", "B", "C"]) # it will add multiple elements at the end of the list
print("After extend(['A', 'B', 'C']):", my_list)

my_list.count(23) # it will count the number of occurrences of 23 in the list
print("Count of 23 in the list:", my_list.count(23))

my_list.index("A") # it will return the index of 13 in the list
print("Index of 13 in the list:", my_list.index("A"))

my_list.copy() # it will return a copy of the list
print("Copy of the list:", my_list.copy())

