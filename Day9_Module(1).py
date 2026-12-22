'''
print("Hi from M1")
def greet():
    print("Greetings from m1")

import random as r

print(r.random())

print(r.randint(1,10))

print(r.randrange(1000,9999,500))


import socket

host=socket.gethostname()

print(host)


from queue import Queue
q = Queue(maxsize = 3)
print(q.qsize()) 
q.put('a')
q.put('b')
q.put('c')
print("\nFull: ", q.full()) 
print("\nElements dequeued from the queue")
print(q.get())
print(q.get())
print(q.get())
print("\nEmpty: ", q.empty())
q.put(1)
print("\nEmpty: ", q.empty()) 
print("Full: ", q.full())


import os
# Get current working directory
print("Current Directory:", os.getcwd())
# Create a folder
folder = "PythonPractice"
if not os.path.exists(folder):
    os.mkdir(folder)
    print("Folder Created Successfully")
# List files and folders
print("Files:", os.listdir())
# Check whether folder exists
print("Folder Exists:", os.path.exists(folder))
# Get operating system name
print("Operating System:", os.name)
'''

import sys
# Python version
print("Python Version:", sys.version)
# Platform
print("Platform:", sys.platform)
# Maximum integer size
print("Maximum Integer:", sys.maxsize)
# Python executable location
print("Python Location:", sys.executable)
# Command line arguments
print("Arguments:", sys.argv)

import math
number = 25
print("Square Root:", math.sqrt(number))
print("Power:", math.pow(2, 3))
print("Factorial:", math.factorial(5))
print("Ceiling:", math.ceil(5.3))
print("Floor:", math.floor(5.8))
print("GCD:", math.gcd(12, 18))
print("Pi Value:", math.pi)

import datetime
# Current date and time
now = datetime.datetime.now()
print("Current Date:", now.date())
print("Current Time:", now.time())
print("Current Date & Time:", now)
# Create a specific date
birthday = datetime.date(2004, 11, 25)
print("Birthday:", birthday)
# Calculate age in years
today = datetime.date.today()
age = today.year - birthday.year
if (today.month, today.day) < (birthday.month, birthday.day):
    age -= 1
print("Age:", age)

import calendar
year = 2026
month = 11
# Display complete year
print(calendar.calendar(year))
# Display particular month
print(calendar.month(year, month))
# Check leap year
print("Is Leap Year:", calendar.isleap(year))
# Number of days in a month
print("Days:", calendar.monthrange(year, month)[1])









