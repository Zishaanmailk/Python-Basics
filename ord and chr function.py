#Write a program to
# check whether given character is a vowel, consonant, number or special character
# using logical operators (or, and) and nested conditional statements.


cr=input("enter any character")
if 'a'<=cr<='z':
    print("it is a small case alphabet")
elif 'A'<=cr<='Z':
    print("it is a big case alphabet")
elif str.isdigit(cr)==1:
    print("it is a number")
else:
    print("special character")



