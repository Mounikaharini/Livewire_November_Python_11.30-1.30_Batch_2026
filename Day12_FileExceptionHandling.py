'''
#read mode
file = open("textfile1.txt","r")
print(file.read())
print(file.read(10))
print(file.readline())
print(file.readlines())

#write mode
#open > does not exist > create a new file and write content

#open > exist >  overwrite the exist content
file = open("textfile1.txt","w")
file.write("\nhi")
file.close()

file = open("textfile2.txt","w")
file.write("hi")
file.close()

#Append Mode
#	open > does not exist > create a new file and write content

#	open > exist >  add the content with exist content

file = open("textfile2.txt","a")
file.write("hi")
file.close()

#delete a file
import os
os.rename("textfile2.txt","fileNo1.txt")
os.remove("n.py")
'''















'''
a = 10
#b = int(input("Enter data : "))
#print(a+c)
#print(a/b)
a={1:"hello",2:"hi"}
#print(a[3])
l = [11,12,13,14,11111115]
#for i in range(0,len(l),1):
    #print(l[i+1])

'''

try:
    a=10
    b=0
    print(a/b)
#except ZeroDivisionError as z:
except Exception as e:
    print(e)
finally:
    print("Hello From Finally")
    #print(A)
'''
a = 100
assert a==10,"The number is not 10"
print(a)
'''


raise FileNotFoundError("Hi i'm file")





