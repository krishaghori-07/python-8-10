import student

name=input("enter student name:")

a=int(input("enter english marks:"))
b=int(input("enter maths marksL:"))
c=int(input("enter computer marks:"))

total=student.total_marks(a,b,c)

per=student.percentage(total)

grade=student.result(per)
print("\n---------------------------student result-------------------------------")
print("student name:",name)
print("total marks:",total,"/300")
print("percentage:",per,"%")
print("Grade:",grade)
