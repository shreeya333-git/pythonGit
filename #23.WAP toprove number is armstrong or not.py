# armstrong=153=1^3+5^3+3^3
n=153
a=0
s=str(n)
l=len(s)
for x in s:
    a=a+int(x)**l
    if a==n:
        print("armstrong")
    else:
        print("not")