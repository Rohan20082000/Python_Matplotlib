"""functions"""
"""write a simple function which prints hello"""

def func():
    print(f"hello rohan")

func()
print(f"=="*27)

#=========================================================

"""parameterized function"""
def myfunc(a,b):
    return a+b
print(myfunc(4,5))
print(f"=="*27)

#=======================================================
"""keyword arguments"""
def add(name="rohan"):
    print(f"my name is {name}")
print(add())
print(add("rohit"))
print(f"=="*27)

"""keyword only"""
def on(*,name):
    print(f"i am {name}")
d=on(name="rohit")
print(f"{d}")
print(f"=="*27)

#=======================================================
"""positional arguments"""
def pos(name,age):
    print(f"my name is {name} and age is {age}")
pos("rohan",25)

"""positional only"""
def ony(animal,/):
    print(f"{animal}")
print(ony("dog"))

#========================================================
"""decorator function"""
def function(func):
    def inner():
        return func().lower()
    return inner

@function
def demo():
    return "HELLO"
print(demo())
print(f"=="*27)

#========================================================