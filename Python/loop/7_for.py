#count vowels in a word
word=input("enter a word:")
count=0
for letter in word:
    if letter in "aeiouAEIOU":
        count=count+1

print("total vowels:",count)