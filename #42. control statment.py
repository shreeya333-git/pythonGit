l=[5,7,11.3,"abcd",True,1+5j]
for i in l:
    if i==True:
        continue
    print(i)
    
    
    
for x in range(1,10):
    if x==6:
        continue
    print(x)
else:
    print("this is else")


n=[5,7,11.3,"abcd",True,1+5j,'xyz',5.99]
for m in n:
    if m=='xyz':
        continue
    print(m)
else:
    print("this is else")
    
    
    
p=1
while p<9:
    if p==5:
        p+=1 
        continue
    print(p)
    p+=1
else:
    print("this is else")
    
