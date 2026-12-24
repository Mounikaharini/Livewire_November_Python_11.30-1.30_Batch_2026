'''
import time
print("Program Started")
# Current timestamp
print("Timestamp:", time.time())
# Current local time
print("Local Time:", time.ctime())
# Delay execution
print("Waiting...")
time.sleep(2)
print("2 Seconds Completed")
# Measure execution time
start = time.time()
for i in range(1000000):
    pass
end = time.time()
print("Execution Time:", end - start)
'''

'''
import webbrowser
# Open Google
webbrowser.open("https://www.google.com")
# Open YouTube
webbrowser.open("https://www.youtube.com")
# Open a specific website
webbrowser.open("https://www.python.org")
'''

'''
import winsound
# Simple beep sound
winsound.Beep(1000, 500)

# Play another beep
winsound.Beep(1500, 1000)
print("Sound Completed")
'''

'''
#pip install pywhatkit

import pywhatkit
phone = "+919876543210"
message = "Hello! Welcome to Python Automation."
# Schedule WhatsApp message
pywhatkit.sendwhatmsg(
    phone,
    message,
    12,
    30)
print("WhatsApp Message Scheduled")

pywhatkit.playonyt("Python Programming Tutorial")
print("YouTube Video Opened")
'''

'''
#pip install pillow
from PIL import Image, ImageDraw

# Create a new image
img = Image.new("RGB", (500, 300), "lightblue")
# Draw on image
draw = ImageDraw.Draw(img)
draw.text((150, 130), "Hello Python!", fill="black")
# Save image
img.save("python_image.png")
# Display image
img.show()
print("Image Created Successfully")

from PIL import Image
img = Image.open("python_image.png")
print("Original Size:", img.size)
resized = img.resize((250, 150))
resized.save("resized_image.png")
print("Image Resized Successfully")
'''

'''
import pyttsx3
engine = pyttsx3.init()
# Set speaking speed
engine.setProperty("rate", 150)
# Set volume
engine.setProperty("volume", 1.0)
# Get available voices
voices = engine.getProperty("voices")
print("Available Voices:", len(voices))
# Convert text into speech
engine.say("Welcome to Python Programming")
engine.say("This is text to speech conversion")
engine.runAndWait()
print("Speech Completed")
'''
'''
from plyer import notification
import time
notification.notify(
    title="Python Notification",
    message="Your task has been completed successfully!",
    app_name="Python Application",
    timeout=10
)
print("Notification Sent")

while True:
    notification.notify(
        title="Exam Reminder",
        message="Your Python exam preparation starts now!",
        timeout=5
    )
    time.sleep(60)
'''
'''
import qrcode
data = "https://www.livewiresalem.com"
# Generate QR code
qr = qrcode.make(data)
# Save QR code
qr.save("lwwebsiteqr.png")
# Display QR code
qr.show()
print("QR Code Generated Successfully")
'''
'''
from bs4 import BeautifulSoup
#take the file using file handling and make webscrap
file = open("code.html","r")
html_code = file.read()
#print(html_code)
# Parse HTML
soup = BeautifulSoup(html_code, "html.parser")
# Extract title
print("Title:", soup.title.text)
# Extract heading
print("Heading:", soup.h1.text)

print("Heading:", soup.h2.text)
# Extract all paragraphs
paragraphs = soup.find_all("p")
for p in paragraphs:
    print("Paragraph:", p.text)
'''

'''
import turtle
screen = turtle.Screen()
screen.title("Python Turtle Graphics")
screen.bgcolor("black")
pen = turtle.Turtle()
pen.speed(5)
pen.pensize(3)
colors = ["red", "yellow", "blue", "green", "orange"]
# Draw colorful squares
for color in colors:
    pen.color(color)
    for i in range(4):
        pen.forward(100)
        pen.right(90)
    pen.right(72)
# Move pen
pen.penup()
pen.goto(0,-50)
pen.pendown()
# Draw a circle
pen.color("white")
pen.circle(50)
turtle.done()
'''
'''
import unittest
from calculator import add, subtract, multiply, divide
class TestCalculator(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(add(10, 20), 30)
    def test_subtraction(self):
        self.assertEqual(subtract(20, 10), 10)
    def test_multiplication(self):
        self.assertEqual(multiply(5, 4), 20)
    def test_division(self):
        self.assertEqual(divide(20, 5), 4)
    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)
if __name__ == "__main__":
    unittest.main()
'''

calculator.py

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


#python -m pip install flask
#Create a file named app.py.
from flask import Flask
app = Flask(__name__)
@app.route("/")
def home():
    return """
    <h1>Welcome to Python Utility Hub</h1>
    <h2>Flask Web Application</h2>
    <p>My first Python web application!</p>
    """
@app.route("/student")
def student():
    return """
    <h1>Student Information</h1>
    <p>Name: Arun</p>
    <p>Course: Python Full Stack</p>
    """
@app.route("/about")
def about():
    return "<h1>About Python Utility Hub</h1>"

@app.route("/contact")
def contact():
    return "<h1>2nd Floor Dwaraka Center, New Bus Stand Rd, Meyyanur, Salem, Tamil Nadu 636009.</h1>"
if __name__ == "__main__":
    app.run(debug=True)
#Run in cmd : python app.py
#http://127.0.0.1:5000/
#http://127.0.0.1:5000/student
#http://127.0.0.1:5000/about
