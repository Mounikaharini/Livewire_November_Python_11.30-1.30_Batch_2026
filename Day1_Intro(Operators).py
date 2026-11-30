'''
#fundamentals
print(1)
print(1.0)
print("hi")
help("keywords")
'''

#Datatype
'''
a = 10
print(a)
print(type(a))
a = 10.0
print(a)
print(type(a))
a = True
print(a)
print(type(a))
a = "hello@12345"
print(a)
print(type(a))
a = [1,1,2,'hi',True]
print(a)
print(type(a))
a = (1,1,2,'hi',True)
print(a)
print(type(a))
a = {1,1,2,'hi',True}
print(a)
print(type(a))
a = {1:"abc",2:"def",1:"hij"}
print(a)
print(type(a))
'''

#Arithmetic Operator
a = 10
b = 9
print(a+b)
print(a-3)
print(9*3)
print(a/b)
print(a//b)
print(a%b)
print(2**5)

#Assignment Operator
a = 90
a+=20
print(a)
a-=4
print(a)
a*=5
print(a)
a/=8
print(a)
a//=1
print(a)
a = int(a)
print(a)
a%=5
print(a)
a**=2
print(a)

#Comparision Operator
print(20==25)
print(20!=23)
print(63<85)
print(85>20)
print(80<=80)
print(90>=90)

#Logical Operator
a=90
print(a==90 and a>=90)
print(a==90 or a>90)
print(not(a==90 and a>=90))

#Membership Operator
a = [10,20,30,40,50]
print(20 in a)
print(60 in a)

print(20 not in a)
print(60 not in a)

#Identity Operator
a = 10
b = 20
c = 10
print(a is b)
print(a is c)

print(a is not b)
print(a is not c)
