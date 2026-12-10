'''
n=7
a, b = 0, 1
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

m = 365
m1 = m
x = 0
while m>0:
    r = m%10
    x = (x*10) + r
    m//=10
if m1==x:
    print("Palindrome")
else:
    print("Not a palindrome")

x = "mom"
m = ""
for i in range(len(x)-1,-1,-1):
    m=m+x[i]
if m==x:
    print("Palindrome")
else:
    print("Not a palindrome")

for i in range(1,6):
    if i==3:
        break
    print(i)
    

for i in range(1,6):
    if i==3:
        continue
    print(i)
    
for i in range(1,6):
    if i==3:
        pass
    print(i)
    
for i in range(1,6,1):
    print(i)
else:
    print("hi")

for i in range(1,6,1):
    if i==3:
        break
    print(i)
else:
    print("hi")

#ATM Simulator

#3 attemps for username or break "Thank you"
#username = correct -> pin = incorrect 
#3 attemps for pin or break "Thank you"
#username = correct -> pin = correct 
#deposite = 10000
#give 4 choice ->
#1.withdraw -> amt = > name , withdraw , current balance
#2.deposite -> amt = > name , deposite , current balance
#3.balance check -> name , current balance
#4.exit


#String

a = "This is a program"

print(len(a))

for i in a:
    print(i)

print(a[3])
print(a[8])
print(a[5:7])
print(a[10:18])
print(a[-1])
print(a[0:])
print(a[:18])
print(a[:])
print(a[::-1])

if a==a[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")

#case conversion
a = "HELLO world"
print(a.lower())
print(a.upper())
print(a.capitalize())
print(a.title())
print(a.swapcase())

#alignment
print('hello'.center(11))
print('hello'.ljust(11))
print('hello'.rjust(11))
print('25'.zfill(5))

#trimming spaces
a = "    hi  hi    "
print(a.strip())
print(a.lstrip())
print(a.rstrip())

#Splitting and Joining

x = "hello , hello , hello"
x = x.split()
print(x)
x = "hello , hello , hello,hello"
x = x.split(' , ')
print(x)
x = ' '.join(x)
print(x)
x = x.rsplit(' ',1)
print(x)
'''
#searching
m = "Today we are learning on strings"
print(m.find('e'))
print(m.find('z')) #-> return -1
print(m.rfind('e'))
print(m.index('e'))
#print(m.index('z')) #-> return error
print(m.replace('n','-'))
print(m.count('a'))
print("+919632145870".startswith("+91"))
print("mouni@gmail.com".endswith("@gmail.com"))

#testing
print("mounika".isalpha())
print("username01".isalnum())
print("9632145877".isdigit())
print(" ".isspace())
print("qweisbur".islower())
print("RSEZWBUYK".isupper())
print("Hello World".istitle())

#find the count of lowercase,uppercase,numbers,symbols,space






