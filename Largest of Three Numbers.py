#Largest of Three Numbers using conditional statements


num1=int(input("Enter number1 : "))
num2=int(input("Enter number2 : "))
num3=int(input("Enter number3 : "))
if num1<num2<num3 or num2<num1<num3:
    print("number3 is largest")
elif num3<num2<num1 or num2<num3<num1:
    print("number1 is largest")
else:
    print("number2 is largest")
