s="we are what we are"
d={}
for i in s:
    d[i]=s.count(i)
    a=max(d.values())
    for x,y in d.items ():
        if y==a:
            print(x)