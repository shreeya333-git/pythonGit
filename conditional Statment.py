#if
print("hi")
age=5
if age>=18:
    print("Eligible to vote")
    print('bye')
    
#if else
age=15
if age>=18:
    print("Eligible to vote")
else:
    print("Not Eligible")
    print("Bye")
    
#nested of else
a=10
b=5
c=13
if a>b:
    if a>c:
        print("a is greatest")
    else:
        print("c is greatest")
else:
    if b>c:
        print("b is greatest")
    else:
        print("c is greatest")
        
        
#if-elif-else
if a>b and a>c:
    print("a is greatest")
elif b>a and b>c:
    print("b is greatest")
else:
    print("c is greatest")