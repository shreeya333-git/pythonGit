n=5
a=1
count=0
while a<n+1:
    if n%a==0:
        count+=1
        a+=1
        if count==2:
            print("Prime")
        else:
            print("Not Prime")