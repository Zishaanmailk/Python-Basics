#Even or Odd Number Checker using conditional statements


try:
    numb=int(input("Enter number : "))
    if numb%2==0:
        print("number is even")
    else:
        print("number is odd")
except Exception:
    print("invalid input")
