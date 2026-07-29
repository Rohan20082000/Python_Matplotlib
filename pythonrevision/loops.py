"""loops in python"""
"""for loop"""

fruits=["mango","banana","apple"]
for i in fruits:
    print(f"{i}")
print(f"=="*27)
#==============================================================================================
"""Print numbers from 1 to 10."""
for i in range(1,11):
    print(f"{i}")
print(f"=="*27)

"""Print numbers from 10 to 1."""
for i in range(11,1,-1):
     print(f"{i}")
print(f"=="*27)

"""print even numbers"""
for i in range(1,50):
    if i % 2 == 0:
        print(f"{i}")
print(f"=="*27)


"""print all odd numbers"""
for i in range(1,50,2):
        print(f"{i}")
print(f"=="*27)

"""Print the multiplication table of a number"""
for i in range(7,71,7):
     print(f"{i}")
print(f"=="*27)

"""print all numbers from 1,100 which divisible by 5"""
for i in range(5,101,5):
     print(f"{i}")
print(f"=="*27)


"""Print the multiplication table of a number."""
n=int(input("Enter any number"))
print(f"=="*27)


for i in range(1,11):
     print(f"{i*n}")
print(f"=="*27)


"""print the multiplication table of number"""

n=int(input("Enter any number"))

for i in range(1,11):
     print(f"{n}*{i}={i*n}")
print(f"=="*27)    

"""find the sum of 1 to n number"""
n=int(input("Enter any number"))
sum=0
for i in range(1,n):
     sum=sum+i

print(f"sum is {sum}")

#===================================================================================================
"""while loop"""
"""print 1 to 10 numbers by using while loop"""
i=1
while i<11:
     print(i)
     i+=1

#===================================================================================================

