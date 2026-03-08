#Slicicng means cutting a part of a sequence like str[begin:end:jump] here begin is the starting index, end is the ending index and jump is the step size. If we do not provide begin then it will start from 0 and if we do not provide end then it will go till the end of the string. If we do not provide jump then it will take step size as 1 by default. Also begin is inclided and end is not included in the slicing.

# Program to demonstrate string slicing in Python
# Define a sample string
string = "Hello, World!"
# Print the original string
print("Original String:", string)
# Slice the string to get the first 5 characters
sliced_string = string[0:3] # Slicing from index 0 to 3 (last index three is not included)
print("Sliced String (first 3 characters):", sliced_string)