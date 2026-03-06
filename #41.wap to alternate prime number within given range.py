l=[]
for x in range(1,50):
    c=0
    for y in range(1,x+1):
        if x%y==0:
            c+=1
            if c==2:
                l.append(x)
                t=l[::2]
                for a in t:
                    print(a)
