a=1
while a<=50:
    b=1
    count=0
    while b<=a:
        if a%b==0:
            count+=1
            b+=1
            if count==2:
                print(a)
                a+=1