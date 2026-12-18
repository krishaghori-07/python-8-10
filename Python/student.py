#student.py
def total_marks(a,b,c):
    return a+b+c

def percentage(total):
    return total/3

def result(per):
    if per>=90:
        return "A Grade"
    elif per>=75:
        return "B Grade"
    elif per>=50:
        return "C Grade"
    else:
        return "fail"