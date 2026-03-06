s="aaabbbcccddaaccbbddddaab"
new=""
current =s[0]
count=1
for i in s[1:]:
    if i ==current:
        count+=1
    else:
        new+=f'{count}{current}'
        current=i
        count=1
        new+=f"{count}{current}"
        print(new)