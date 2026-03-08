# Program tells that how to create a tuple and access the elements of a tuple
# Tuple is immutable i.e. we cannot change the elements of a tuple once it is created
# Tuple can be converted to list and vice versa using list() and tuple() functions
my_tuple = (1, 2, 3, 4, 5)
print("Tuple:", my_tuple)
print("First element:", my_tuple[0])
print("Last element:", my_tuple[-1])
print("Slicing (1:4:):", my_tuple[1:4])

print(21 in my_tuple)  # Check if 21 is in the tuple
