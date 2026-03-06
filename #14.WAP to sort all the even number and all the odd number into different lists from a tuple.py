a=(10,7,5,8,6,11,5,2,4,9)
b=[]
c=[]
for i in a:
    if i%2 ==0:
        b.append(i)
    else:
        c.append(i)
    b.sort()
    c.sort()
    print(b,c)
        