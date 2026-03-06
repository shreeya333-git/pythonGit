s="moms are best"
l=s.split()
new=" "
a=0
while a<len(l):
    c=l[a]
    x=c[0]
    y=c[-1]
    z=c[1:len(c)-1]
    new= ' '+x.upper()+z,y.upper()
    a+=1
    print(new)
    
    