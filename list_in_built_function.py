#append
#syntax:variablename.append(value)
x=[10,2.3,True,"hi"]
print(x.append(7))

#insert 
#syntax:variablename.insert(index position,value)
x.insert(2,999)
print(x)

#extend
#syntax:variablename.extend([element1,element2....elementn])
l=[10,20,True]
l.extend([1,"True",22,False])
print(l)

#remove
#syntax:varariable.remove(element)
d=[10,20,True]
d.remove(True)
print(d)

#pop
#variablename.pop(index position)
p=[10,1,2,3,True,False,"abcd"]
p.pop(1)
print(p)

#clear
#Syntax:variablename.clear()
c=[1,2,4,5,"False","cat",6.66]
c.clear()
print(c)

#count
#syntax:Vraiablename.count()
t=[10,2+8j,20,True,"abcd",True,-89,10,1,2]
print(t.count(1))


#index
#Syntax:variablename.index(value,start,end)
z=t.index(20)
print(z)

#sort
#Syntax:varaiablename.sort()
s=[9,1,3,7,10,4,5,3,2]
s.sort()
print(s)


#len()
#syntax:len(variable name)
print(len(s))


#max()
#syntax:max(variable name)
print(max(s))

#min()
#min(variable name)
print(min(s))

#reverse()
#syntax:variablename.reverse
s.reverse()
print(s)

