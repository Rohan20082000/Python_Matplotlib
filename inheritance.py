"""Create a class named Person, with firstname and lastname properties, and a printname method:"""

class person:
    def __init__(self,fname,lname):
        self.fname=fname
        self.lname=lname
    
    def printname(self):
        print(f"Firstname:{self.fname}")
        print(f"Lastname:{self.lname}")

p1=person("abc","def")
print(p1.printname())
print(f"=="*27)
#==============================================================================================
"""Create a parent class Animal with a method sound().
Create a child class Dog that inherits from Animal and adds a method bark().""" 

class animal:
    def sound(self):
        print(f"animals makes sound")

class dog(animal):
    def bark(self):
        print(f"dog barks")

d1=dog()
d1.sound()
d1.bark()
print(d1)
print(f"=="*27)
#===============================================================================
"""Create a class Person with: name,age  
Create a child class Student with:roll_no """

class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    
    def display_person(self):
        print(f"Name:{self.name}")
        print(f"Age:{self.age}")

class student(person):
    def __init__(self, name, age,roll_no):
        super().__init__(name, age)
        self.roll_no=roll_no
    
    
    def display_student(self):
        self.display_person()
        print(f"Roll no:{self.roll_no}")

s1=student("harry",34,50)
s1.display_student()
print(s1)
print(f"=="*27)
#==========================================================================
class vehicle:
    def __init__(self,brand,speed):
        self.brand=brand
        self.speed=speed
    
    def display_vehicle(self):
        print(f"Brand:{self.brand}")
        print(f"Speed:{self.speed}")

class car(vehicle):
    def __init__(self, brand, speed,model,fuel):
        super().__init__(brand, speed)
        self.model=model
        self.fuel=fuel

    def display_car(self):
        self.display_vehicle()
        print(f"Model:{self.model}")
        print(f"Fuel:{self.fuel}")

c1 =car("Toyota", 180, "Fortuner", "Diesel")
c1.display_car()
print(f"=="*27)
#==================================================================

class employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    
    def display_employee(self):
        print(f"Name:{self.name}")
        print(f"Salary:{self.salary}")

class manager(employee):
    def __init__(self, name, salary,department):
        super().__init__(name, salary)
        self.department=department

    def display_manager(self):
        self.display_employee()
        print(f"Department:{self.department}")
      
m1=manager("harry",50000,"IT")
print(m1.display_manager())
print(f"=="*27)

#=======================================================================
class shape:
    def area(self):
        print(f"calculating area...")

class rectangle(shape):
    def __init__(self,length,width):
        super().__init__()
        self.length=length
        self.width=width 

    def area(self):
        super().area()
        rectangle_area=self.length*self.width
        print(f"area:{rectangle_area}")

r1=rectangle(10,5)
print(f"{r1.area()}")
print(f"=="*27)
#==============================================================================
class animal:
    def __init__(self,name):
        self.name=name

    def display_animal(self):
        print(f"Name:{self.name}")

class cat(animal):
    def __init__(self, name,color):
        super().__init__(name)
        self.color=color
    
    def display_cat(self):
        self.display_animal()
        return f"Color:{self.color}"

c1=cat("kitty","brownish")
print(f"{c1.display_cat()}")
print(f"=="*27)
#===================================================================

class mobile:
    def __init__(self,brand):
        self.brand=brand

class smartphone(mobile):
    def __init__(self, brand,RAM,storage):
        super().__init__(brand)        
        self.RAM=RAM
        self.storage=storage 

    def display_smartphone(self):
        print(f"Brand:{self.brand}")
        print(f"RAM:{self.RAM}")
        print(f"Storage:{self.storage}")

s1=smartphone("samsung","16gb","258gb")
s1.display_smartphone()
print(f"=="*27)
#=============================================================================
class bank:
    def __init__(self,bank_name):
        self.bank_name=bank_name

class savingaccount(bank):
    def __init__(self, bank_name,account_no,balance):
        super().__init__(bank_name)
        self.account_no=account_no
        self.balance=balance 

    def display_savings(self):
        print(f"Bank name:{self.bank_name}")
        print(f"Account no:{self.account_no}")
        print(f"Balance:{self.balance}")

s1=savingaccount("SBI",345653545,670000)
s1.display_savings()
print(f"=="*27)
#===========================================================================
class book:
    def __init__(self,title,author):
        self.title=title
        self.author=author

class libraryBook(book):
    def __init__(self, title, author,issue_date):
        super().__init__(title, author)
        self.issue_date=issue_date

    def display_libraray(self):
        print(f"Title:{self.title}")
        print(f"Author:{self.author}")
        print(f"Issue_date:{self.issue_date}")    

l1=libraryBook("heavy hart","robbert martin","20 aug 2021")
l1.display_libraray()
print(f"=="*27)

#=============================================================================
class company:
    def __init__(self,company_name):
        self.company_name=company_name

class employee(company):
    def __init__(self, company_name,emp_name,salary):
        super().__init__(company_name)        
        self.emp_name=emp_name
        self.salary=salary

    def display_employee(self):
        print(f"Company name:{self.company_name}")
        print(f"Employee name:{self.emp_name}")
        print(f"Salary:{self.salary}")

e1=employee("aligned automation","Rohan",50000)
e1.display_employee()