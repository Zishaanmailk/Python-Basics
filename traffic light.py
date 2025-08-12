#Write a program that will check for following conditions:
#Traffic Light
#	If light is green- car is allowed to go
#	If light is red-car has to stop
#	If light is yellow-car should wait
#	If light is other colours-blue, black etc-Unrecognized signal



light=input("enter the colour of light : ")
if light.lower()=='green':
    print("car can go")
elif light.lower()=='red':
    print("car should stop")
elif light.lower()=='yellow':
    print("car should wait")
else:
    print("Unrecognized signal")

