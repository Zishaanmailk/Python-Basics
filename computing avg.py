#Write a program that accepts your name and five subject’s mark.
# Print an output where you will see your name and five subjects mark
# including your average mark.


name=input("Enter your name: ")
m1=int(input("Enter your subject 1 marks: "))
m2=int(input("Enter your subject 2 marks: "))
m3=int(input("Enter your subject 3 marks: "))
m4=int(input("Enter your subject 4 marks: "))
m5=int(input("Enter your subject 5 marks: "))
avg=(m1+m2+m3+m4+m5)/5
print("your name is ",name)
print("your subject 1 marks is ",m1)
print("your subject 2 marks is ",m2)
print("your subject 3 marks is ",m3)
print("your subject 4 marks is ",m4)
print("your subject 5 marks is ",m5)
print("your average marks is ",avg)
