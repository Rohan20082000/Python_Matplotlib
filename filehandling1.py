"""file handling"""

with open("sample.txt","r") as file:
    n=file.read()
    print(f"{n}")

with open("sample4.txt","w")as file1:
    r=file1.write("python is the best for any type of software development") 
    print(f"{r}")

with open("sample4.txt","a")as file2:
    z=file2.write("also python has some built_in functions which helps to make complex problems easy")
    print(f"{z}")



"""check user input is matcheble with sample.txt"""
n=input("Enter any text:")
with open("sample4.txt","r")as file3:
    x=file3.read()
    if n in x:
            print("found")
    else:
            print("not found")
        
                