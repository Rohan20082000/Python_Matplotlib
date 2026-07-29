from abc import ABC,abstractmethod

class person(ABC):

    @abstractmethod
    def sound(self):
       pass

class bankperson(person):
    def sound(self):
        print(f"hello")

class hospitalstaff(person):
    def sound(self):
        print(f"medical")
            
b=bankperson()
b.sound()

h=hospitalstaff()
h.sound()
