file=open("sample.txt","r")
file.read()
print(file)

"""read"""
with open("sample.txt","r") as file:
  r=file.read()
  print(r)


"""write"""
with open("sample1.txt","w")as file2:
   x=file2.write("hello my name is rohan")
   print(x)

"""append"""
with open("sample.txt","a")as file3:
  g=file3.write("and python is used to build webapplications,androidapplication")
  print(g)

#==========================================================
"""check user input is matcheble with sample.txt """
n=input("Enter any text:")
with open("sample.txt","r") as file1:
 res=file1.read()
 if n in res:
    print("found")
 else:
   print("not found")
#=================================================================
"""Write a list to a file"""
list=["banana","mango","apple"]
with open("sample.txt","w")as file7:
   
   for i in list:
    file7.write(i)

with open("sample1.txt","a")as file8:
  r=file8.write("hello")
  print(f"{r}")
#================================================================

"""Read csv"""
import csv
with open("sample.csv","r")as file:
  r=csv.reader(file)

# #readlines
# with open("sample.txt","r")as file:
#   file.readlines()
#   print(file)

# #readline
# with open("sample.txt","r")as file:
#     file.readline()
#     print(file)