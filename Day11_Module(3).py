import numpy as np
a = np.array([1,2,3,4,5,6])
print(type(a))
print(a+5)
print(a*56)
print(np.sum(a))
print(np.mean(a))
print(np.median(a))

b = np.array([[1,2,3,4],[5,6,7,8]])
print(b)
print(b.T)


import pandas as pd
data = {
    "Name": ["Arun", "Priya", "Kumar", "Divya", "Ravi"],
    "Python": [85, 90, 65, 95, 75],
    "Java": [80, 85, 70, 90, 80],
    "SQL": [75, 95, 60, 85, 90]}
d = pd.DataFrame(data)
print(d)
d["Total"] = d[["Python", "Java", "SQL"]].sum(axis=1)
print(d)
d.to_csv("marklist.csv",index=False)
x = pd.read_csv("instagrame.csv")
print(x)



#1. Bar Chart
#Purpose: Compares values between different categories.

import matplotlib.pyplot as plt
students = ["Arun", "Priya", "Kumar", "Divya", "Ravi"]
marks = [75, 90, 65, 95, 80]
plt.bar(students, marks, color="skyblue")
plt.title("Student Marks Comparison")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

#2. Horizontal Bar Chart
#Purpose: Compares categories using horizontal bars.
#Real-time example: Employee salary comparison.

import matplotlib.pyplot as plt
employees = ["Arun", "Priya", "Kumar", "Divya"]
salary = [25000, 35000, 30000, 45000]
plt.barh(employees, salary, color="blue")
plt.title("Employee Salary Comparison")
plt.xlabel("Salary")
plt.ylabel("Employees")
plt.show()

#3. Line Chart
#Purpose: Shows changes or trends over time.
#Real-time example: Monthly sales analysis.

import matplotlib.pyplot as plt
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [10000, 15000, 12000, 20000, 25000, 30000]
plt.plot(months, sales, marker="o", color="orange")
plt.title("Monthly Sales Report")
plt.xlabel("Months")
plt.ylabel("Sales Amount")
plt.grid(True)
plt.show()

#4. Pie Chart
#Purpose: Represents data as percentages or proportions of a whole.
#Real-time example: Student course enrollment.

import matplotlib.pyplot as plt
courses = ["Python", "Java", "Web Design", "Data Science"]
students = [40, 25, 20, 15]
plt.pie(
    students,
    labels=courses,
    autopct="%1.2f%%",
    startangle=90
)
plt.title("Student Course Enrollment")
plt.show()

#5. Scatter Plot
#Purpose: Shows the relationship between two numerical variables.
#Real-time example: Study hours versus exam marks.

import matplotlib.pyplot as plt
hours = [1, 2, 3, 4, 5, 6, 7, 8]
marks = [35, 40, 50, 55, 65, 70, 80, 90]
plt.scatter(hours, marks, color="red")
plt.title("Study Hours vs Exam Marks")
plt.xlabel("Study Hours")
plt.ylabel("Exam Marks")
#plt.grid(True)
plt.show()

#6. Histogram
#Purpose: Displays the frequency distribution of numerical data.
#Real-time example: Distribution of student marks.

import matplotlib.pyplot as plt
marks = [
    35, 40, 45, 50, 55,
    60, 65, 70, 75, 80,
    85, 90, 95, 60, 70
]
plt.hist(marks, bins=10, color="purple", edgecolor="purple")
plt.title("Student Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.show()

#7. Area Chart
#Purpose: Shows quantities and changes over time with the area below the line filled.
#Real-time example: Monthly website visitors.

import matplotlib.pyplot as plt
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
visitors = [100, 200, 150, 300, 400, 500]
plt.fill_between(months, visitors, color="lightgreen", alpha=0.8)
plt.plot(months, visitors, marker="o", color="green")
plt.title("Monthly Website Visitors")
plt.xlabel("Months")
plt.ylabel("Visitors")
plt.show()

#8. Box Plot
#Purpose: Displays the distribution of data using minimum, maximum, median and quartiles. It can also help identify outliers.
#Real-time example: Salary distribution among employees.

import matplotlib.pyplot as plt
salary = [
    20000, 22000, 25000, 27000,
    30000, 32000, 35000, 40000,
    45000, 50000, 90000
]
plt.boxplot(salary)
plt.title("Employee Salary Distribution")
plt.ylabel("Salary")
plt.show()

#9. Stem Plot
#Purpose: Displays individual data values using vertical lines and markers.
#Real-time example: Daily electricity consumption.

import matplotlib.pyplot as plt
days = [1, 2, 3, 4, 5, 6, 7]
units = [10, 15, 12, 20, 18, 25, 22]
plt.stem(days, units)
plt.title("Daily Electricity Consumption")
plt.xlabel("Days")
plt.ylabel("Units Consumed")
plt.show()

#10. Stack Plot
#Purpose: Shows how multiple data series contribute to a total over time.
#Real-time example: Monthly sales of different products.

import matplotlib.pyplot as plt
months = ["Jan", "Feb", "Mar", "Apr", "May"]
product_a = [10, 20, 15, 25, 30]
product_b = [15, 10, 20, 15, 25]
product_c = [5, 15, 10, 20, 15]
plt.stackplot(months,product_a,product_b,product_c,
    labels=["Product A", "Product B", "Product C"])
plt.title("Monthly Product Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.legend(loc="upper left")
plt.show()

