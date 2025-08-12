def rev():
    ree=''
    stt=input("enter string: ")
    sp=stt.split(' ')
    for i in sp:
        for j in range(len(i)-1,-1,-1):
            if i[j]==i[j].lower():
                ree+=i[j].upper()
            else:
                ree+=i[j].lower()
        ree+=' '
    print(ree)
rev()