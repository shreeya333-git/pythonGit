l=[10,5,3,12,8,9,13]
a=[]
for i in l:
    sum=0
    for x in range(1,i+1):
        if i%x==0:
            sum+=1
            if sum==2:
                a.append(i)
                print(a)
    