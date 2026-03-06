#add()
#Syntax:variablename.add(value)
s={10,20,"abcd",1-8j,True,"nigam",(1,2)}
s.add("mukti")
print(s)

#update()
#variablename.update({element1....elementn})
s.update({220,3000,"aarti"})
print(s)

#remove
#Syntax=variablename.remove(value)
s.remove("nigam")
print(s)

#discard()  **does not show error even if element is not present**
#syntax:variablename.discaed(value)
s.discard(999)
print(s)

#pop()
s.pop()
print(s)


#clear()
s.clear()
print(s)

#llen()
print(len(s))

#max()
d={10,20,25,18,99,6}
print(max(d))


#min()
print(min(d))
