#Check Leap Year using conditional statements


try:
    yer = int(input("Enter year : "))
    if yer % 4 == 0:
        if yer%100==0:
            if yer%400==0:
                print("number is a leap year")
            else:
                print("number is not a leap year")
        else:
            print("number is a leap year")
    else:
        print("number is not a leap year")
except Exception:
    print("invalid input")

