'''

#String Formatting

text = "The class will Started by 11.30 AM & Ended by 1.30 PM"
upper = 0
lower = 0
digit = 0
space = 0
symbol = 0
count = 0
for i in text:
    count+=1
    if i.isupper():
        upper+=1
    elif i.islower():
        lower+=1
    elif i.isdigit():
        digit+=1
    elif i.isspace():
        space+=1
    else:
        symbol+=1
print(f"""~~~~~~  Character Analysis  ~~~~~~
Uppercase   :{upper}
Lowercase   :{lower}
Digits      :{digit}
Space       :{space}
Symbols     :{symbol}
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Total Count : {count}
""")

print("""~~~~~~  Character Analysis  ~~~~~~
Uppercase   :{}
Lowercase   :{}
Digits      :{}
Space       :{}
Symbols     :{}
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Total Count :{}""".format(upper,lower,digit,space,symbol,count))

print("""~~~~~~  Character Analysis  ~~~~~~
Uppercase   :{3}
Lowercase   :{4}
Digits      :{5}
Space       :{0}
Symbols     :{1}
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Total Count :{2}""".format(space,symbol,count,upper,lower,digit))

print("""~~~~~~  Character Analysis  ~~~~~~
Uppercase   :{u}
Lowercase   :{l}
Digits      :{d}
Space       :{s}
Symbols     :{sy}
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Total Count :{c}""".format(s=space,sy=symbol,c=count,u=upper,l=lower,d=digit))

heading = "Character Analysis"
print("""~~~~~~  %s  ~~~~~~
Uppercase   :%d
Lowercase   :%d
Digits      :%d
Space       :%d
Symbols     :%d
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Total Count :%d"""%(heading,upper,lower,digit,space,symbol,count))


#LIST ->order , mutuable , allow duplicates []

a = [10,10,10.90,"hi",True]
print(a)
print(a[0])
print(a[2:3])
print(a[0:])
print(a[:5])
print(a[::-1])
print(a[-1])

a = [90,23,56,23,6,3,56,47,54]
#sum of elements in a list
s = 0
for i in a:
    s = s + i
print(s)

o = 0
e = 0
for i in a:
    if i%2==0:
        e+=i
    else:
        o+=i
print("Odd : ",o)
print("Even : ",e)

#linear search
key = 0
flag = True
for i in a:
    if i==key:
        flag = False
        print("Element Found")
        break
if flag:
    print("Element Not found")

for i in a:
    if i==key:
        print("Element Found")
        break
else:
    print("Element Not found")

x = [1,2,4,5,6]
x.append(7)
x.extend([8,9,10])
x.insert(2,3)
x.remove(10)
x.pop() #delete last element inserted
x.pop(7)
x[0]=10
#change even values into 0
for i in range(0,len(x),1):
    if x[i]%2==0:
        x[i]=0
x.clear()
print(x)
'''

a = [5, 6, 7, 8, 9, 1, 2, 3, 4]
a.sort()
print(a)
b = a
c = a.copy()
print("B list : ",b)
print("C list : ",c)
a[0]=46
print("B list : ",b)
print("C list : ",c)
a.reverse()
print(a)
print(min(a))
print(max(a))
print(sum(a))
print(list((1,2,3,8)))
print(list(reversed((1,2,6,9,5,2,9))))
n = [[1,2,3],"hi"]
print(n[0])
print(n[0][0])
print([i**3 for i in range(7)])
