n=135 
s =str(n)
c=0
a=1
for x in s:
    c=c+int(x)**a
    a+=1
    if c==n:
        print("Disarm")
    else:
        print("not")