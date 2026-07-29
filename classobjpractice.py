class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def avg(self):
        self.avg_marks=sum(self.marks)/len(self.marks)

    def display_avg(self):
        print(f"Average marks:{self.avg_marks}")

s1=student("rahul",[189,78,99])
s1.avg()
s1.display_avg()

#==================================================================================================
"""use inheritance with polymorphism"""

class vehicle:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model

    def move(self):
        print(f"move")

class car(vehicle):
    pass 

class boat(vehicle):
    def move(self):
        print(f"sail")

class plain(vehicle):
    def move(self):
        print(f"fly")

c1=car("ford","mustang")
b1=boat("ibiza","zelto")
p1=plain("boing","747")

for i in (c1,b1,p1):
    print(i.model,i.brand)
    i.move()

#==============================================================================================================
"""encapsulation"""
"""private variable woith getter and setter methods"""

class person:
    def __init__(self,name,age):
        self.name=name
        self.__age=age
   
    def getter(self):
        return self.__age
   
    def setter(self,age):
        if age>0:
            self.__age=age
        else:
            print(f"age must be positive:")

p1=person("haeey",45)
print(p1.getter())

p1.setter(55)
print(p1.getter())

#=========================================================================================================
