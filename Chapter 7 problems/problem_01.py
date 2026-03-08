'''Write a program to find the greatest of four numbers entered by the user.'''

a=int(input("Enter the number a:"))
b=int(input("Enter the number b:"))
c=int(input("Enter the number c:"))
d=int(input("Enter the number d:"))
if(a>b and a>c and a>d):
  print(f"{a} is greater!")
elif(a<b and b>c and b>d):
  print(f"{b} is greater!")
elif(c>b and a<c and c>d):
  print(f"{c} is greater!")
else:
  print(f"{d} is greater!")