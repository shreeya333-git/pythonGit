#copy
i=[10,20,30]
p=i
print(i)

#shallow copy
#by using slicing
a=[10,20,30,40]
b=a[::]
a is b
a[0]=7
print(a)

#by using copy method(copy())
a=[10,20,30,40]
b=a.copy()
print(b)



