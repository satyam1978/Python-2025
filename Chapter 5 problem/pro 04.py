# Program to store the same key data in a dictionary by user input
dict = {"Ram": None , "Shyam": None , "Ram": None, "Krishna": None }
print("Enter the data for the 4 people:")
dict["Ram"] = input("Enter Ram's data: ")
dict["Shyam"] = input("Enter Shyam's data: ")
dict["Ram"] = input("Enter RAm's data: ")
dict["Krishna"] = input("Enter Krishna's data: ")
print("Data stored successfully in the dictionary.")
print(dict) #siplay only the unique entries