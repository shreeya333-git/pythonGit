def prime(n):
    a=0 
    for x in range(2,n):
        if n%x==0:
            a+=1
            break
        if n<2:
            print("Not")
        elif a==0:
            print("Prime")
        else:
            print("not")
          #  print(8)
                