n=372534
s=str(n)
if len(s)==2 or len(s)==3:
    print(s)
else:
    a=s[0]
    b=s[-1]
    c=s[len(s)-2:0:-1]
    print(a+c+b)
