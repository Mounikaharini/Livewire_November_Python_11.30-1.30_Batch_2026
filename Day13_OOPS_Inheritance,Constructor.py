'''
class calc:
    def add(a,b):
        print(a+b)
c1 = calc
c1.add(10,90)
c1.add(10,20)

c2 = calc
c2.add(29,292)

class greet:
    def type1():
        print("Hello ...")
    def type2():
        print("Welcome ...")
g = greet
g.type1()
g.type2()

#single inheritance
class calc1:
    def add(a,b):
        print(a+b)
    def mul(a,b):
        print(a*b)
class calc2(calc1):
    def sub(a,b):
        print(a-b)

c = calc2
c.add(10,10)
c.sub(10,10)

c = calc1
c.add(10,10)
c.sub(10,10)

#multiple inheritance
class calc1:
    def add(a,b):
        print(a+b)
    def sub(a,b):
        print(a-b)
class calc2:
    def mul(a,b):
        print(a*b)
    def div(a,b):
        print(a/b)
class calc3(calc1,calc2):
    def mod(a,b):
        print(a%b)
c1 = calc1
c1.add(10,10)
c1.sub(10,10)

c2 = calc2
c2.mul(10,10)
c2.div(10,10)

c3 = calc3
c3.add(10,10)
c3.sub(10,10)
c3.mul(10,10)
c3.div(10,10)
c3.mod(10,2)

#multi-level inheritance
class vehicle:
    def start_engine():
        print("Engine Started..........")
    def stop_engine():
        print("Engine Stopped..........")
class car(vehicle):
    def no_of_doors():
        print("Car Has 4 doors..........")
    def no_of_seats():
        print("Car Has 5 seats..........")
class electric_Car(car):
    def feature():
        print("We can only use the Battery to start the engine...")

v = vehicle
v.start_engine()
v.stop_engine()

c = car
c.start_engine()
c.stop_engine()
c.no_of_doors()
c.no_of_seats()

e = electric_Car
e.start_engine()
e.stop_engine()
e.no_of_doors()
e.no_of_seats()
e.feature()

#Hierarchical Inheritance

class yamaha:
    def feature_of_yamaha():
        print("The Company based on vehicle production")
class bike(yamaha):
    def type_of_bikes():
        print("MT , v4 , R2 , R3 , FZ")

class scooty(yamaha):
    def types_of_scooty():
        print("Zray , Fascino , EC-06", "Yamaha RayZR 125 Fi")

y = yamaha
y.feature_of_yamaha()

b = bike
b.feature_of_yamaha()
b.type_of_bikes()

s = scooty
s.feature_of_yamaha()
s.types_of_scooty()

#hybrid inheritance

class TATA:
    def TATA_feature():
        print("Low Cost..High Quality..Everyone owns it")
        
class Fashion_Manufacturing(TATA):
    def Fashion_Manufacturing_feature():
        print("It Seems Premium , comparing to other brands")

class Fashion_Manufacturing_Sectors(Fashion_Manufacturing):
    def zudio():
        print("Price is low comparing to all")
    def west_side():
        print("fits for modern and family")
    def taneira():
        print("fits for traditional and cultural")
        
class Car_Production(TATA):
    def car_production_feature():
        print("Average price .. Build quality .. Good mileage")
class Car_Production_Sectors(Car_Production):
    def Tata_punch():
        print("It is a Electric Car")
    def Tata_nexon():
        print("It has 3 variant on fuel (petrol , diesel , cng)")

print("-----------------------------------------")
print("----------Tata brand feature ------------")
print("-----------------------------------------")
t = TATA
t.TATA_feature()


print("----------------------------------------------------")
print("----------Fashion_Manufacturing feature ------------")
print("----------------------------------------------------")
f = Fashion_Manufacturing
f.TATA_feature()
f.Fashion_Manufacturing_feature()

print()
fs = Fashion_Manufacturing_Sectors
fs.TATA_feature()
fs.Fashion_Manufacturing_feature()
fs.zudio()
fs.west_side()
fs.taneira()

print("---------------------------------------------")
print("----------Car_Production feature ------------")
print("---------------------------------------------")
c = Car_Production
c.TATA_feature()
c.car_production_feature()
print()
c1 = Car_Production_Sectors
c1.TATA_feature()
c1.car_production_feature()
c1.Tata_punch()
c1.Tata_nexon()

#constructor

class greet:
    def __init__(self):
        print("Welcome to the greet class")
c = greet()

class calc:
    def __init__(self,a,b):
        self.x = a
        self.y = b
    def add(self):
        print(self.x+self.y)
    def sub(self):
        print(self.x-self.y)

c = calc(10,10)
c.add()
c.sub()

print(c.y)
print(c.x)

class calc:
    def __init__(self,a,b):
        self.__x = a
        self._y = b

    def add(self):
        print(self.__x+self._y)

    def sub(self):
        print(self.__x-self._y)

c = calc(10,10)
c.add()
c.sub()

print(c._y)
print(c.__x)

'''
class class1:
    def __init__(self):
        print("I'm Class 1 constructor")

class class2(class1):
    def __init__(self):
        print("I'm Class 2 constructor")
        #super().__init__()
    def call(self):
        super().__init__()

cs = class2()
cs.call()















