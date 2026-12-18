'''
def function1():
    print("Hello")
function1()
function1()

#odd or even
def OddOrEven(n): #parameter
    if n%2==0:
        print("Even")
    else:
        print("Odd")
OddOrEven(25)
OddOrEven(250) #argument
x = int(input("Enter a number : "))
OddOrEven(x)

def OddOrEven1(n): #parameter
    if n%2==0:
        return "Even"
    else:
        return "Odd"
print(OddOrEven1(10))
c = OddOrEven1(10)
print(c) 

#positive or negative

def PostiveOrNegative(n): #parameter
    if n>0:
        return "Positive"
    else:
        return "negative"
print(PostiveOrNegative(10))


#without parameter without return
def fun1():
    a=10
    b=10
    print(a+b)
fun1()

#with parameter without return
def fun2(a,b):
    print(a+b)
fun2(10,100)

#without parameter with return
def fun3():
    a = 90
    b = 90
    return a+b
print(fun3())

#with parameter with return
def fun4(a,b):
    return a+b
print(fun4(12,12))

#positional Argument
def f1(a,b):
    print(a+b)
f1(10,10)

#Default Argument
def greet(username="Guest"):
    print(f"Welcome {username} !!!")
greet("Mounika")
greet()

def add(a=0,b=0,c=0,d=0):
    print(a+b+c+d)
    
add()
add(1)
add(1,2)
add(1,2,3)
add(1,2,3,4)

#Keyword Argument
def welcome(name,course):
    print(f"Student Name :{name}")
    print(f"Course Taken :{course}")
welcome("Mounika","python")
welcome(course="Java",name="Prathika")

#Variable length argument
def type1(*a):
    c = 0
    for i in a:
        c = c + i
    print(c)
type1(1,2,3,4,5,6,8,9,6,2,8,6,9,5,9,8)

def type2(**b):
    for i in b:
        print(b[i])
type2(name="Mounika",course="Python")

#Recursion 
def hi():
    print("hi")
    hi()
hi()

def login():
    u = input("Enter username : ")
    p = input("Enter password : ")
    if u=="mounika" and p=="m@123":
        print("Login Successfull")
    else:
        print("Invalid username / password \n")
        login()
login()
'''
#lambda
m = 2
data = lambda n:n**2
print(data(m))

x = 89
y = 89
data1 = lambda x,y:x+y
print(data1(x,y))

def checkPrime(n):
    c = 0
    for i in range(1,n+1,1):
        if n%i==0:
            c+=1
    if c==2:
        k = f"Prime {n}"
        return k
    else:
        k = f"Not Prime {n}"
        return k

data = [1,2,3,4,5,6,7,8,9,10]
answer = list(map(checkPrime,data))
print(answer)

def checkPrime(n):
    c = 0
    for i in range(1,n+1,1):
        if n%i==0:
            c+=1
    if c==2:
        return n
    
data = [1,2,3,4,5,6,7,8,9,10]   
answer = list(filter(checkPrime,data))
print(answer)





