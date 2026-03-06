l=[5,6,3,4,8,3,10]
mul=1
sum=0
for i in l:
    if i%2==0:
        sum+=i
    else:
        mul*=i
        print(sum)
        print(mul)
        