# Here we use the replace function to replace a substring with another substring
letter = '''Dear <|NAME|>,
 Congratulations!
 You are selected!
 Date: <|DATE|>
 Thanks & Regards
 xyz'''

# Replace the placeholders with actual values
name = input("Enter your name: ")
date = input("Enter the date: ")
print(letter.replace("<|NAME|>", name).replace("<|DATE|>", date))