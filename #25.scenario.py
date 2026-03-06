s="aaabbccccaabddabcd"
a={}
b=" "
for i in s:
    a[i]=s.count(i)
    for x,y in a.items():
        b+=str(y)+x
        print(b)