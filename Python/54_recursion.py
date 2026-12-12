#print numbers from 1 to 5
def show(num):
    if num<=5:
        print(num)
        show(num+1)
show(1)