# Here, we show how to perform type casting in Python.

# Implicit Type Casting
# Python automatically converts one data type to another without any user intervention.
x = 10        # int
y = 3.5       # float
z = x + y     # x is implicitly converted to float
print(z)      # Output: 13.5

x = 10.0        # float
y = 3.5       # float
z = x + y     # x is implicitly converted to float
print(z)      # Output: 13.5

x = 10        # int
y = 35       # int
z = x + y     # x is implicitly converted to int
print(z)      # Output: 45

# Explicit Type Casting
# We can use the built-in functions int(), float(), str(), etc. to convert one data type to another.

a = 10        # int
b = '35'      # str
c = 3.5       # float
d = int(b)   # Explicit conversion from str to int
e = float(a)   # Explicit conversion from int to float
f = str(c)   # Explicit conversion from float to str
print(d)      # Output: 35
print(e)      # Output: 10.0
print(f)      # Output: 3.5