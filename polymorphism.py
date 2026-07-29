class animal:
    def sound(self):
        print(f"animal makes sound")
        
class dog:
    def sound(self):
        print(f"dog barks")

class cat:
    def sound(self):
        print("cat meww")

a1=animal()
d1=dog()
c1=cat()
a1.sound()
d1.sound()
c1.sound()

#==================================================================================

class vehicle:
    def __init__(self,brand,engine):
        self.brand=brand
        self.engine=engine
    def move_vehicle(self):
        print(f"Brand:{self.brand}")      
        print(f"engine:{self.engine}")

class car:
    def __init__(self,brand,engine):
        self.brand=brand
        self.engine=engine

    def move(self):
        print(f"drive")

class boat:
    def __init__(self,brand,engine):
        self.brand=brand
        self.engine=engine

    def move(self):
        print(f"sail")

class plain:
    def __init__(self,brand,engine):
        self.brand=brand
        self.engine=engine         
    
    def move(self):
        print(f"fly")

v1=vehicle("ford","v8")
c1=car("bmw","mjet")
b1=boat("turboseep","t4o")
p1=plain("airfly","a9")

v1.move_vehicle()
c1.move()
b1.move()
p1.move()

#=======================================================================================
