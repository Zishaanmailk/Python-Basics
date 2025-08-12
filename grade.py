#Activity: Subject Mark Grading Program
#Question: Write a program to trace your subject mark.
# Your program should fulfill the following conditions:
#	If the subject mark is below 0 or above 100,
#	print "error: mark should be between 0 and 100 only."
#	Students will fail in the subject if their mark is below 50.
#	Students will pass in the subject if they score 50 and above:
#	If the subject mark is between 50 and 60, grade the student as good.
#	If the subject mark is between 60 and 80, grade the student as very good.

name=input("Enter your name: ")
m1=int(input("Enter your subject  marks: "))
print("your name is ",name)
print("your subject  marks is ",m1)
if 100>=m1>=80:
    print("outstanding")
elif 80>=m1>=60:
    print("very good")
elif 60>=m1>=50:
    print("good")
elif 0<=m1<50:
    print("**pass*")
else:
    print("it is an **error**")
