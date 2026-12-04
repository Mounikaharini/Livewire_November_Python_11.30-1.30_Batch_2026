'''
price = int(input("Enter the price : "))
discount = 0
if price>0 and price<=25000:
    discount = (price/100) * 5
elif price>25000 and price<=50000:
    discount = (price/100) * 10
elif price>50000 and price<=100000:
    discount = (price/100) * 15
else:
    discount = (price/100) * 20
print("Price of laptop : ",price)
print("Discount : ",discount)
print("Total Price : ",price-discount)

a = int(input("Enter a number : "))
b = a%10
a = a//10
if a>b:
    print(a)
else:
    print(b)

#increment
for i in range(1,6,1):
    print(i)

for i in range(1,11,1):
    if i%2==0:
        print(i)

for i in range(2,11,2):
    print(i)

2 x 1 = 2
....
2 x 10 = 20

for i in range(1,11,1):
    print("2 x",i,"=",i*2)

#decrement
for i in range(10,0,-1):
    print("2 x",i,"=",i*2)


# 1 - 10 -> sum
s = 0
for i in range(1,11,1):
    s = s + i
print(s)

start = 22
end = 57
s = 0
for i in range(start,end+1,2):
    s = s + i
print(s)

# 1 to 100
odd = 0
even = 0

for i in range(1,101):
    if i%2==0:
        even+=i
    else:
        odd+=i
print("Odd Sum : ",odd)
print("Even Sum : ",even)

#nested loop
* * * * *
* * * * *
* * * * *
* * * * *
* * * * *

for j in range(1,6):
    for i in range(1,6):
        print("*",end=" ")
    print()

for j in range(1,6):
    for i in range(1,6):
        print(i,end=" ")
    print()

for j in range(1,6):
    for i in range(1,6):
        print(j,end=" ")
    print()

for j in range(1,6):
    for i in range(1,6):
        print(i*j,end=" ")
    print()

for j in range(1,6):
    for i in range(1,6):
        print(chr(64+i),end=" ")
    print()

for j in range(1,6):
    for i in range(1,6):
        print(chr(64+j),end=" ")
    print()
    
for j in range(1,6):
    for i in range(1,6):
        if i==1 or i==5 or j==1 or j==5:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''
#n = 28
#1 2 4 7 14 28
#n = 13
#1 13
n = 3

count = 0
for i in range(1,n+1,1):
    if n%i==0:
        count +=1
if count==2:
    print("Prime Number")
else:
    print("Not a Prime Number")

count = 0
for i in range(2,n,1):
    if n%i==0:
        count +=1
if count==0:
    print("Prime Number")
else:
    print("Not a Prime Number")

count = 0
for i in range(2,(n//2)+1,1):
    if n%i==0:
        count +=1
if count==0:
    print("Prime Number")
else:
    print("Not a Prime Number")












