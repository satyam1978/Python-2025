# This program is about different operators in Python.

# Arithmetic Operators: +, -, *, /, %, ** (exponentiation)

a = 10
b = 3
result = a + b
print("Addition:", result)

result = a - b
print("Subtraction:", result)

result = a * b
print("Multiplication:", result)

result = a / b
print("Division:", result)

result = a % b
print("Modulus:", result)

result = a ** b
print("Exponentiation:", result)

# Comparison Operators: ==, !=, >, <, >=, <=

x = 5
y = 10
print("Equal:", x == y)
print("Not equal:", x != y)
print("Greater than:", x > y)
print("Less than:", x < y)
print("Greater than or equal to:", x >= y)
print("Less than or equal to:", x <= y)

# Logical Operators: and, or, not
p = 10
q = 5
r = 15
print("Logical AND:", p > q and p < r)
print("Logical OR:", p > q or p > r)
print("Logical NOT:", not p > q)

# Assignment Operators: =, +=, -=, *=, /=, %=

a = 10
a += 10  # Equivalent to a = a + b
print("Assignment with addition:", a)

a = 10
a -= 5  # Equivalent to a = a - b
print("Assignment with subtraction:", a)

a = 10
a *= 2  # Equivalent to a = a * b
print("Assignment with multiplication:", a)

a = 10
a /= 3  # Equivalent to a = a / b
print("Assignment with division:", a)

a = 10
a %= 3  # Equivalent to a = a % b
print("Assignment with modulus:", a)

