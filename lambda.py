"""square a number using lambda function"""

square=lambda x: x**2
print(square(5))

"""return the square of each number og the list"""
list=[10,20,30,40,50]

r=tuple(map(lambda x: x*2,list))
print(f"{r}")



"""add to numbers"""
numbers=lambda x,y: x+y 
print(numbers(5,8))

"""find max numbers"""
large=lambda x,y:x if x>y else y 
print(large(4,5))

"""check even or odd"""
set=lambda x:"even" if x % 2 == 0 else "odd"
print(f"{set(4)}")


"""find legth of string"""
lgn=lambda x: len(x)
print(lgn("python"))

"""reverse number"""
rev=lambda x: x[::-1]
print(rev("hello"))

"""sort list by length"""
lrd=["banana", "kiwi", "apple", "watermelon"]
new=sorted(lrd,key=lambda x: len(x))
print(new)


"""sort dictionary by value"""

dic={
   "rohan":34,
   "rahul":45
}

res=sorted(dic.items(),key=lambda x: x[1])
print(res)