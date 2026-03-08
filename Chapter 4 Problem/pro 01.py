# here we see how we can take user input in list form
fruits =[]
fruits.extend(input("Enter the fruits you like, separated by commas: ").split(","))
print(type(fruits))
print(fruits)