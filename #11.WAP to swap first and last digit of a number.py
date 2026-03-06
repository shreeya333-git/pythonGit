n=375216
s=str(n)
if len(s)==2 or len(s)==3:
    print(s[::-1])
else:
    a=s[0]
    b=s[-1]
    c=s[1:len(s)-1]
    print(b+c+a)
        