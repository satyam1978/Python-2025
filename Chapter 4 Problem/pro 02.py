# Take a student marks and display them in sorted order
marks = []
m1 = int(input("Enter marks of student 1: "))
marks.append(m1)
m2 = int(input("Enter marks of student 2: "))
marks.append(m2)
m3 = int(input("Enter marks of student 3: "))
marks.append(m3)
marks.sort()
print("Marks in sorted order:", marks)