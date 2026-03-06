def check_prime(n):
    sum=0
    for i in n:
        a=0
        for x in range(2,i):
            if i%x==0:
                a+=1
                break
            if i<2:
                pass
            elif a==0:
                sum+=1
                print(sum)
                a =eval(input ("enter a list:"))
                check_prime(a)