'''
#Tuples are ordered, immutable collections.
a = (1,2,4,67,3,54,520,345,4,334,3)
print(type(a))
b = (25,96)
c = a+b
print(c)

a = ["name","age","course"]
n = a[0]
c = a[1]
m = a[2]

#unpacking

x = ("name","age","course")
x1 , x2 , x3 = x
print(x1,x2,x3)

#set -> no duplicates , unorder , {}
s = {1,1,True,1.0,"hi","1","1.0"}
print(s)

s.add(10)
print(s)

s.update([12,34,132])
print(s)

s.update([12,13],[34,67])
print(s)

s.remove(12)
print(s)

#s.remove(15)
print(s)

s.discard(15)
print(s)

s.pop()
print(s)

s1 = {1,2,3,4}
s2 = {2,4,6,8}
print(s1.union(s2))
print(s1.intersection(s2))
print(s1.difference(s2))
print(s2.difference(s1))
print(s1.symmetric_difference(s2))
#s1.difference_update(s2)
print(s1)
print(s2)

s3 = {11,23,34}
print(s1.isdisjoint(s3))
print(s1.isdisjoint(s2))

d = {1,2,3,4,5,6,7,8,9,10}
e = {1,2,3}
f = {1,2,13}

print(e.issubset(d))
print(f.issubset(d))

print(d.issuperset(e))
print(d.issuperset(f))
'''

#dictionary
#Dictionaries are keyvalue pairs, mutable and unordered

d = {1:"one",2:"two",3:"one",1:"three"}
print(d)

for i in d:
    print("Key : ",i,"Value : ",d[i])
    
print(d[1])

print(d.get(1))

d[1]="ONE"
print(d)
d.update({1:"one"})
print(d)
d.update({4:"four"})
print(d)

print(d.keys())
print(d.values())
print(d.items())
'''
d.pop(4)
print(d)

del d[1]
print(d)

d.clear()
print(d)

del d
print(d)
'''
details = {
    1:{"name":"Mounika","course":"python"},
    2:{"name":"Prathika","course":"AI"},
    3:{"name":"Keerthi","course":"Java"}
    }
print(details[1]["name"])

for i in details:
    print(details[i]["name"])


