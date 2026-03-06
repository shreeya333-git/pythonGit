s="your level is out of my radar"
a=s.split()
for i in a:
    if i==i[::-1]:
        print(i)