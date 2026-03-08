# Here we take an input string from the user and demonstrate skipping characters while slicing it in Python
# Define a sample string
string = input("Enter a string: ")
# Print the original string
print("Original String:", string)
# Print the string after skipping the first two characters
print("After performing slicing:", string[0:15])
# Print the string after skipping every second character
print("After skipping every second character:", string[::2])