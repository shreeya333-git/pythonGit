def armstrong(n):
    a=0
    sum=0
    k=str(n)
    while a<len(n):
        sum+=int(k[a])**len(k)
        a+=1
        if sum==n:
            print("armstrong")
        else:
            print("not")
            
        b=eval(input("Enter a number:"))
        armstrong(b)