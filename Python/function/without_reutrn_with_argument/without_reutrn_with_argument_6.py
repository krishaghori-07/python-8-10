#electricity bill calculator
def electricity_bill(name,units):

    print("\n=======================electricity bill=====================")
    print("customer name:",name)
    print("units consumed:",units)

    if units<=100:
        amount=units*3

    elif units<=200:
        amount=(100*3)+(units-100)*5

    elif units<=300:
        amount=(100*3)+(100*5)+(units-200)*7

    else:
        amount=(100*3)+(100*5)+(100*7)
        amount=amount+(units-300)*10

    tax=amount*0.05
    final_amount=amount+tax

    print("-----------------------------------------------------")
    print("electricity charges:",amount)
    print("additional tax:",tax)
    print("total bill:",final_amount)
    print("--------------------------------------------------------")
    if final_amount>3000:
        print("Message:High electricity consumption")
    else:
        print("Message:Normal electricity consumption")

customer=input("enter customer name:")
unit=int(input("enter electricity units:"))

electricity_bill(customer,unit)