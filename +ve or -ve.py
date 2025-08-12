#Check if a Number is Positive, Negative, or Zero using conditional statements


try:
    numb=int(input("Enter number : "))
    if numb==0:
        print("number is Zero")
    elif numb<0:
        print("number is Negative")
    else:
        print("number is Positive")
except Exception:
    print("invalid input")
