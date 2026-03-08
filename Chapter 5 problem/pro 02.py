# Here we get an input from the user as a non-negative integer and display only unique no.
se_u = set()
u1 = int(input("Enter a non-negative integer: "))
u2 = int(input("Enter a non-negative integer: "))
u3 = int(input("Enter a non-negative integer: "))
u4 = int(input("Enter a non-negative integer: "))
u5 = int(input("Enter a non-negative integer: "))

u6 = int(input("Enter a non-negative integer: "))
u7 = int(input("Enter a non-negative integer: "))
u8 = int(input("Enter a non-negative integer: "))

se_u.update({u1, u2, u3, u4, u5, u6, u7, u8})

# Displaying the unique numbers
print("Unique numbers:", se_u)

