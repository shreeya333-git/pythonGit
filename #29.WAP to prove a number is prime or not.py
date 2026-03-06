n=9
c=0
for x in range(1,n):
    if n%x==0:
        c=1
        
        print("Not Prime")
        break
    if c==2:
        print("Prime")
    
