# Here we are demonstrating skipping characters while slicing a string in Python
# Define a sample string
string = "Hello, World!"
# Print the original string
print("Original String:", string)
# Print the string after skipping the first two characters
print("After performing slicing:", string[2:9])
# Print the string after skipping every second character
print("After skipping every second character:", string[::2])
# Print the string after skipping every third character
print("After skipping every third character:", string[0:13:3])