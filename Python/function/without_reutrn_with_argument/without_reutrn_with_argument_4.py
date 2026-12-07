#employee salary
def salary(name,basic,bonus):
    total=basic+bonus

    print("employee name:",name)
    print("basic salary:",basic)
    print("bonus:",bonus)
    print("total salary:",total)

name=input("enter employee name:")
basic=int(input("enter basic salary:"))
bonus=int(input("enter bonus:"))
salary(name,basic,bonus)