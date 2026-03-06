#add()
#variablename[key]=Value
d={1:100,2:200,3:300}
d["shree"]=400
print(d)


#update
#syntax=variablename.update({key1:value1,key2:value2,....keyn:value4})
d.update({"a":2000,"d":300,(4,5,6):700})
print(d)

#pop
#syntax:variablename.pop(key)
d.pop("a")
print(d)

#popitem()
#variablename.popitem()
d.popitem()
print(d)

#clear()
d.clear()
print(d)

#keys()
#Syntax=variablename.keys()
d={1:100,2:200,3:300,4:400}
print(d.keys())


#values()
d={1:100,2:200,3:300,4:400}
print(d.values())


#items()
print(d.items())
