#student management system
def studnt_details():
    print("\n===========================student details================================================")
    name=input("enter student name:")
    roll_no=input("enter roll number:")
    course=input("enter your course name:")
    print("\n=========================result==============================")
    m1=int(input("enter english marks:"))
    m2=int(input("enter maths marks:"))
    m3=int(input("enter computer marks:"))

    total= m1 + m2 + m3
    percentage=total/3

    print("\n========================student report==========================================")
    print("student name:",name)
    print("roll number:",roll_no)
    print("course:",course)
    print("english:",m1)
    print("maths:",m2)
    print("computer:",m3)
    print("Total marks:",total)
    print("percentage:",percentage, "%")

    if percentage>=90:
        print("Grade A+")
    elif percentage>=75:
        print("Grade A")
    elif percentage>=60:
        print("Grade B")
    elif percentage>=40:
        print("Grade C")
    else:
        print("Result:Fail")

studnt_details()


