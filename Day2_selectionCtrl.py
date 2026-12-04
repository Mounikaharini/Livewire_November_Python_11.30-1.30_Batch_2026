'''
a = int(input("Enter a number : "))
print(a)
print(type(a))
print(bin(a))
print(oct(10))
print(hex(20))

print(8&13)
print(8|13)
print(8^13)
print(8<<2)
print(8>>2)
print(~5)
print(~(-5))
'''

#control statements

#1.Sequence Control -> line by line Execution
#2.Selection Control -> execute particular block of code
#3.Iterative Control -> Executes certain lines repeatedly
#4.Jumping Control -> Change the flow of control (stop , skip)

#Selection Control
#1.if
#2.if - else
#3.if - elif - else
#4.Nested if
'''
a = int(input("Enter a number : "))
if a==2:
    print("Output Correct")

#Guess the letter

ch = input("Enter a letter : ")
data = ['a','e','i','o','u']
if ch in data:
    print("Vowel")
else:
    print("Not a vowel")

#odd or even
a = int(input("Enter a number : "))
if a%2==0:
    print("Even")
else:
    print("Odd")


#check it is multiple of 2 , 5 , 10
a = int(input("Enter a number : "))
if a%2==0 and a%5==0 and a%10==0:
    print("Yes")
else:
    print("No")

#checking payment method
print("~~~~~~    Select The Payment Method    ~~~~~~")
print("1.Gpay\n2.Phonepe\n3.Paytm\n4.COD")
ch = int(input("Enter The Choice (1/2/3/4) : "))
if ch==1:
    print("Gpay Selected To Pay")
elif ch==2:
    print("Phonepe Selected To Pay")
elif ch==3:
    print("Paytm Selected To Pay")
elif ch==4:
    print("COD Selected To Pay")
else:
    print("Invalid choice")
'''
#leap year or not
year = int(input("Enter a year : "))
if year%4==0:
    if year%400!=100 and year%400!=200 and year%400!=300:
        print("Leap Year")
    else:
        print("Not A Leap Year")
else:
    print("Not A Leap Year")


