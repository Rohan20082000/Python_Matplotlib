"""Filenotfound error"""
try:
    with open("samplex1.txt","r")as file:
     file.read("hello")
    
except FileNotFoundError:
   print(f"file not found")


"""zerodivisionerror"""
try:
   a=10
   b=0
   c=a+b
   print(f"{c}")

except ZeroDivisionError:
   print(f"can not divide by zero")