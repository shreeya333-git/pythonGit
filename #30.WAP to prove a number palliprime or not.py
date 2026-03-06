n=11
a=str(n)
if a==a[::-1]:
    c=0
    for i in range(1,n+1):
        if n%i==0:
            c+=1
            if c==2:
                print("Its palliprime")
            else:
                print("its palli but not prime")
        else:
            print("Not")
                
