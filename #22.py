a="moms are best in whole universe"
l=a.split()
s=""
for x in l:
    if len(x)==2 or len(x)==3:
        s+=" "+x[::-1]
    else:
        b=x[0]
        c=x[-1]
        d=x[1:len(x)-1]
        s+=" "+c+d+b
        print(s)