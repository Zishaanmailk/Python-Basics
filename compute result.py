#Activity: Student result with grade
#Question: ** Modify the earlier program for students'
# grades in such a way that they should take in five subject marks.
# Find the total mark and their percentage. Your program should check for the following conditions:
#	If the percentage falls **below 45**, they are considered **fail**.
#	If the percentage is **between 45 and 60**, grade them as **pass**.
#	If the percentage is **between 60 and 75**, grade them as **good**.
#	If the percentage is **between 75 and 85**, grade them as **very good**.
#	If the percentage is **between 85 and 100**, grade them **excellent**.
#	If the percentage is **below zero or above 100**, it’s an **error**.



name=input("Enter your name: ")
m1=int(input("Enter your subject 1 marks: "))
m2=int(input("Enter your subject 2 marks: "))
m3=int(input("Enter your subject 3 marks: "))
m4=int(input("Enter your subject 4 marks: "))
m5=int(input("Enter your subject 5 marks: "))
per=(m1+m2+m3+m4+m5)/5
print("your name is ",name)
print("your percentage is ",per)
if 100>=per>=85:
    print("**excellent**")
elif 85>=per>=75:
    print("**very good**")
elif 75>=per>=60:
    print("**good**")
elif 60>=per>=45:
    print("**pass**")
elif 0<=per<45:
    print("**very good**")
else:
    print("it is an **error**")
