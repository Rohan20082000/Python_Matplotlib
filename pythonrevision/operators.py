"""operators"""
"""arithmetic operators"""

a=10
b=20
c=a+b
print(f"addition is:{a+b}")
print(f"substraction is:{a-b}")
print(f"multiplication is:{a*b}")
print(f"division is:{a/b}")
print(f"modulus is :{a%b}")
print(f"exponential is:{a**b}")
print(f"floor division is:{a//b}")
print(f"=="*27)
"""+,-,*,/,%,**,// this are the arithmetic operators"""
#============================================================================================

"""assignment operators"""
a=10
b=45

a==b
print(f"equal to :{a}")

a+=b
print(f"plus equal to:{a}")

a-=b
print(f"minus equal to:{a}")

a*=b
print(f"Multiply equal to:{a}")

a/=b
print(f"divide equal to:{a}")

a%=b
print(f"modulas equal to:{a}")
print(f"=="*27)
"""==,+=,-=,*=,/=,%= this are the assignment operators"""
#==============================================================================================
"""comparison operator"""

x=23
y=10

print(f"equal to:{x==y}")
print(f"not equal to:{x!=y}")
print(f"greater than:{x>y}")
print(f"less than:{x<y}")
print(f"greater than equal to:{x>=y}")
print(f"less than equal to:{x<=y}")
print(f"=="*27)

"""==,!-,<,>,<=,>= this are the comparison operators"""
#======================================================================================================
"""logical operators"""

s=90
k=89

if s==k and k<s:
    print("condition satisfied")

elif s<k or k==s:
    print("condition not satisfies")

elif not(s<k):
    print("undefined") 

"""and, or , not this are the logical operators """ 

#==================================================================================================
"""membership operators"""
password="abc"
while True:
     guess=input("Enter your password")
     
     if password in guess:
         print(f"correct password")
         break

     elif password not in guess:
         print(f"password is incorrect")
         break

print(f"=="*27)
"""in , not in this are the membership operators"""

#====================================================================================================
"""identity operators """

fruits=["mango","orange","banana"]
fruits1=fruits
fruits2=[1,2,3,4]
print(fruits is fruits2)
print(fruits is fruits1)
print(fruits is not fruits2)
print(f"=="*27)

#===================================================================================================
