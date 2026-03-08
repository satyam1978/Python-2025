# Here we see the differents methods of dictionaries in Python
dictionary = {
    "name": "John",
    "age": 30,
    "city": "New York"
}
print(dictionary)

# Accessing items
# print(dictionary["name"])  # Output: John (also return error when key not found)

# print(dictionary.get("name"))  # Output: John (returns None when key not found)

# Adding items
dictionary.update({"email": "john@example.com"})
print(dictionary)

# Removing items
dictionary.pop("age")
print(dictionary)

#Key methods
print(dictionary.keys())  # Output: dict_keys(['name', 'city', 'email'])

#Value methods
print(dictionary.values())  # Output: dict_values(['John', 'New York', 'john

#items() method
print(dictionary.items())  # Output: dict_items([('name', 'John'), ('city', 'New York'), ('email', '

#clear() method
dictionary.clear()
print(dictionary)  # Output: {}