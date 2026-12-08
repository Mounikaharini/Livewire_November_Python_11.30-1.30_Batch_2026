'''
for i in range(1,6,1):
    print("hi")

for i in range(1,6,1):
    print(i)
    
for i in range(2,11,2):
    print(i)

for i in range(5,0,-1):
    print(i)

for i in range(10,1,-2):
    print(i)
    
# * * * * *
# * * * * *
# * * * * *
# * * * * *
# * * * * *
for j in range(1,6,1):
    for i in range(1,6,1):
        print("*",end=" ")
    print()

#increment
m = 1
while m<=5:
    print(m)
    m+=1

m = 5
while m>=1:
    print(m)
    m-=1

m = 2
while m<=10:
    print(m)
    m+=2
    
m = 10
while m>=2:
    print(m)
    m-=2

m = 3
while m<8:
    print("*")
    m+=1

x = 1
while x<=5:
    if x%2==0:
        print("-",end=" ")
    else:
        print("*",end=" ")
    x+=1
print()

i = 1
while i<=5:
    j = 1
    while j<=5:
        print("*",end=" ")
        j+=1
    print()
    i+=1

#1 1 1 1 1
#2 2 2 2 2
#3 3 3 3 3
#4 4 4 4 4
#5 5 5 5 5

i = 1
while i<=5:
    j = 1
    while j<=5:
        print(i,end=" ")
        j+=1
    print()
    i+=1

#1 2 3 4 5
#1 2 3 4 5
#1 2 3 4 5
#1 2 3 4 5
#1 2 3 4 5

i = 1
while i<=5:
    j = 1
    while j<=5:
        print(j,end=" ")
        j+=1
    print()
    i+=1

# * - * - *
# - * - * -
# * - * - *
# - * - * -
# * - * - *

i = 1
while i<=5:
    j = 1
    while j<=5:
        if (i%2==0 and j%2==0) or (i%2!=0 and j%2!=0):
            print("*",end=" ")
        else:
            print("-",end=" ")
        j+=1
    print()
    i+=1

for i in range(1,6,1):
    for j in range(1,6,1):
        if (i%2==0 and j%2==0) or (i%2!=0 and j%2!=0):
            print("*",end=" ")
        else:
            print("-",end=" ")
    print()

n = 1021
c = 0
for i in range(1,n+1):
    if n%i==0:
        c+=1
if c==2:
    print(n)
        
x = 15
for n in range(1,x+1,1):
    c = 0
    for i in range(1,n+1):
        if n%i==0:
            c+=1
    if c==2:
        print(n)

x = int(input("Enter the range : "))
m = 0
for n in range(1,x+1,1):
    c = 0
    for i in range(1,n+1):
        if n%i==0:
            c+=1
    if c==2:
        m+=1
print("Prime Numbers Present between 2 to",x,"is",m)

#count the digit

n = int(input("Enter a number : "))
if n>0:
    n = n
else:
    n = -(n) 
c = 0
while n>0:
    n=n//10
    c+=1
print(c)    


#sum of digit
n = int(input("Enter a number : "))
c = 0
while n>0:
    r = n%10
    c = c + r
    n=n//10
print(c)

n	c	n>0	r = n%10	        c = c + r	n=n//10
123	0	123>0 T	r = 123 % 10 -> r= 3	c = 0 + 3 -> 3	n = 123//10 -> 12
12	3	12>0 T	r = 12%10 -> r=2	c = 3 + 2 -> 5	n = 12//10 -> 1
1	5	1>0 T	r = 1%10 -> r = 1	c = 5 + 1 -> 6	n = 1//10 -> 0
0	6	0>0 F			
'''

#Armstrong Number
'''
153 -> 3

3^3 -> 27
5^3 -> 125
1^3 -> 1
-----------
    -> 153
-----------

152 -> 3

2^3 -> 8
5^3 -> 125
1^3 -> 1
-----------
    -> 134
-----------

n = int(input("Enter a value : "))
n1 = n
n2 = n
digit = 0
while n>0:
    n//=10
    digit+=1
print("Digits : ",digit)
total = 0
while n1>0:
    r = n1%10
    total = total + (r**digit)
    n1//=10
print("Total : ",total)
if n2==total:
    print("Armstrong Number")
else:
    print("Not a Armstrong Number")

#Armstrong between 1 to 1000
for n in range(1,1000,1):
    n1 = n
    n2 = n
    digit = 0
    while n>0:
        n//=10
        digit+=1
    #print("Digits : ",digit)
    total = 0
    while n1>0:
        r = n1%10
        total = total + (r**digit)
        n1//=10
    #print("Total : ",total)
    if n2==total:
        print(n2)

'''
#factorial
c = 1
for i in range(1,6,1):
    c = c * i
print(c)

#GCD 
# 20 30
#20 -> 1 2 5 10 20
#30 -> 1 2 3 5 6 10 15 30
n = 20
m = 30
for i in range(n,0,-1):
    if n%i==0 and m%i==0:
        print(i)
        break

















