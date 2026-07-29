"""lambda function"""
"""lambda functions are anonymous function which
takes multiple arguments but only takes one expression"""

def add(a,b):
    return a+b

print(add(3,4))
"""instead of all above this we can write a
 lambda function in only one line """

add=lambda x,y:x+y
print(add(7,8))

cube=lambda x:x*x*x
print(f"{cube(3)}")

square=lambda x:x*x
print(f"{square(5)}")

#===================================================
"""map"""
"""map applies function to all the elements of input"""

n=[2,3,4,5,6,7,8]
mul=list(map(lambda x: x*2,n))
print(f"{mul}")


"""filter"""
"""filter only shows these records which satisfies 
given condition"""

m=[10,20,30,40,50]
fil=list(filter(lambda x: x>=30,m))
print(f"{fil}")


"""reduce"""
"""reduce returns the output in single value"""
"""return the addition of all  numbers"""
from functools import reduce
x=[4,5,6,8,3,9]
rd=reduce(lambda x,y:x+y ,x)
print(f"{rd}")

