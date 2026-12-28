'''
1.string-provides letters,digits and special characters.
2.list-stores all characters.
3.Random-select random characters to create a password.
'''
import random
import string
#step 1:create a list of characters
characters=list(string.ascii_letters + string.digits + string.punctuation)
#step:2 take password length
length=int(input("enter password length:"))
#step:3 Generate random password
password = " " 

for i in range(length):
    password +=random.choice(characters)

#step 4:display password
print("your random password is:",password)