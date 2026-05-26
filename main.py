#Write a program to check how many times a character is repeated in a word?
w=input("What is your word?: ")
c=input("What character do you want to check?: ")
count=0
for i in w:
    if c in i:
        count=count+1
print(count)