from array import*
list=array('i',[])
print(list)
n=int(input("enter no of element "))
i=0
while i<n:
    c=int(input("enter element"))
    list.append(c)
    i+=1

print(list)
print("before sorting")
print(list)

print("after sorting")
def sort(list):
    for k in range(len(list)-1):
        for m in range(len(list)-1):
            if list[m]>list[m+1]:
                list[m],list[m+1]=list[m+1],list[m]
    print(list)


sort(list)
