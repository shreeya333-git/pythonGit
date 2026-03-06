l=[2,4,3,7,6,1]
sum=0
mul=1
a=0
while a < len(l):
    if l[a]%2==0:
        sum+=l[a]
    else:
        mul*=l[a]
        a+=1
        print(sum)
        print(mul)