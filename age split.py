#Age Group Categorizer using conditional statements


age=int(input("Enter your age: "))
if 0<=age<=6:
    print("baby")
elif 6<age<=12:
    print("child")
elif 12<age<=19:
    print("teen age")
elif 19<age<=45:
    print("adult")
elif age>45:
    print("old age")
else:
    print("invalid age")
