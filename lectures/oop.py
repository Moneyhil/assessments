# object oriented programming
class Car:
    def __init__(self,brand,color):
        #instance attributr which i will get at runtime
        self.brand = brand
        self.color = color
        # class attribute
        self.engine = "XXXX"
        
my_car = Car("tesla","Red")
print(my_car.brand,my_car.color,my_car.engine)
print(my_car)

class Student:
    def __init__(self,name,age):
        self.name = name 
        self.age = age

my_student = Student("manahil","22")
print(my_student.name,my_student.age)

class Circle:
    def __init__(self,radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius**2
circle= Circle(2)
print(circle.area())

class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner = owner
        self.balance = balance
    def deposit(self,amount):
        self.balance += amount
        return self.balance
    def __str__(self):
        return f"{self.owner} has balance:{self.balance}"
    def withdraw(self,amount):
        if amount >self.balance:
            return "Insufficiebt funds"
        else:
            self.balance -= amount
            return self.balance        

bank = BankAccount("manahil", 20)
w1 = bank.withdraw(30)
print(w1)

class Dog:
    def bark(self):
        print("woof!")
    

class Cat(Dog):
    def meow(self):
        print("meow!")

sounds = Dog()
sounds.bark()
cc = Cat()
cc.meow()


class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def show_salary(self):
        print(f"My name is {self.name} & my salary is {self.salary}.")

class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department

    def manage(self):
        print(f"I manage the {self.department} department.")

emp = Employee("manahil",1000)
man = Manager(emp.name,emp.salary,"IT")
emp.show_salary()
man.manage()

class Wheels:
    def __init__(self,model,manufactured):
        self.model = model
        self.manufactured = manufactured
    def show_details(self):
        print(f"The model of my vehicle is {self.model} and it was manufactured in {self.manufactured}")
    
class Cars(Wheels):
    def __init__(self, model, manufactured , name):
        super().__init__(model, manufactured)
        self.name = name
    def output_car(self):
        print(f"my car is {self.name}.")

class Bikes(Wheels):
    def __init__(self, model, manufactured,type):
        super().__init__(model, manufactured)
        self.type = type
    def output_bike(self):
        print(f"my bike is {self.type}.")


class Information(Wheels):
    def __init__(self, model, manufactured, name_of_owner):
        super().__init__(model, manufactured)
        self.name_of_owner = name_of_owner

    def result(self):
        print(f"owner of the vehicle is {self.name_of_owner}")
    

wh = Wheels("XXX 3072 ",2025)
c = Cars(wh.model,wh.manufactured,"Tesla")
b = Bikes(wh.model,wh.manufactured,"Honda 70")
i = Information(wh.model,wh.manufactured,"Manahil Saeed")
wh.show_details()
c.output_car()
b.output_bike()
i.result()

class Info:
    def __init__(self,details_of_person):
        self.details_of_person = details_of_person

    def give(self):
        print(f"this is detail imformation of {self.details_of_person}")

class education(Info):
    def __init__(self, details_of_person, studied_at):
        super().__init__(details_of_person)
        self.studied_at = studied_at
    def there(self):
        print(f"the person studied at {self.studied_at}")

i1 = Info("manahil")
e1 = education(i1.details_of_person,"University of Punjab")
i1.give()
e1.there()


class Car:
    def move(self):
        print("The car is driving.")

class Plane:
    def move(self):
        print("The plane is flying.")

class Robot:
    def move(self):
        print("The robot is walking.")

# A function that works with any object that has a 'move' method
def start_moving(thing):
    thing.move()

car = Car()
plane = Plane()
robot = Robot()

start_moving(car)   # The car is driving.
start_moving(plane) # The plane is flying.
start_moving(robot) # The robot is walking. 

class Engine:
    def start(self):
        print("engine started!")  # FIX 1: Corrected spelling
    
    def get_engine_type(self):
        return "generic engine"

class Car:  
    def __init__(self, engine_type="standard"):
        self.engine = Engine()  
        self.type = engine_type
    
    def start_car(self):
        print(f"Starting car with {self.type}:")
        self.engine.start()  
    
    def display_info(self): 
        print(f"The engine type of this car is {self.type}") 

en = Engine()
ca = Car("electric engine")  

en.start()
ca.start_car()
ca.display_info()

class Book:
    def __init__(self,title,pages):
        self.title = title
        self.pages = pages
    def __sub__(self,other):
        return self.pages - other.pages
book1 = Book("Harry Potter",300)
book2 = Book("Percy Jackson",250)

total_pages = book1 - book2
print(total_pages)