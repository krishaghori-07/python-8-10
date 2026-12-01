#find largest number in a list
numbers=[25, 78, 12, 95, 43, 67]

largest=numbers[0]

for num in numbers:
    if num>largest:
        largest=num


print("largest number:",largest)