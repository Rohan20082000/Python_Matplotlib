"""pandas practice"""
#===================================================================
"""read the file using pandas"""
import pandas as pd 

df=pd.read_csv("employees.csv")
print(f"{df}")
print(f"=="*27)

#===================================================================
"""Count the number of employees"""
r=df.count()
print(f"total employees :{r}")
print(f"=="*27)

#=================================================================== 
"""Print only employee names"""
r=df.name
print(f"{r}")
print(f"=="*27)
#==================================================================
"""Print employees whose salary is greater than 50000"""
print(df[df['salary']>50000])
print(f"=="*27)

#==================================================================
"""Print employees from Pune"""
print(df[df['city']=='Pune'])
print(f"=="*27)

#================================================================
"""Find the highest-paid employee"""
print(df[df['salary']==df['salary'].max()])
print(f"=="*27)

#================================================================
"""Find the highest-paid employee"""
print(df[df['salary']==df['salary'].min()])
print(f"=="*27)

#================================================================
"""Calculate total salary of all employees"""
print(f"Total salary:{df['salary'].sum()}")
print(f"=="*27)

#================================================================
"""Calculate average salary"""
print(f"average salary:-{df['salary'].mean()}")
print(f"=="*27)

#================================================================
"""Count employees department-wise"""
d=df.groupby('department')['emp_id'].count()
print(f"employees in each department:{d}")
print(f"=="*27)

#================================================================
"""File Writing Practice
   Create a new CSV file containing only IT employees"""

r=df[df['department']=='IT']

r.to_csv("it_employees.csv",index=False)
print(f"=="*27)

#==================================================================
"""Create a new CSV containing employees whose salary is above 50000."""

r=df[df['salary']>50000]

r.to_csv("highest_sal.csv",index=False)
print(f"=="*27)

#======================================================================
"""Add a new employee using csv.DictWriter"""    

import csv 
import os

new_emp={
    "name":"rohan",
    "department":"IT",
    "emp_id":25,
    "salary":40000,
    "location":"pune"
}

with open("highest_sal.csv",'a',newline="")as file:
    r=csv.DictWriter(file,fieldnames=["name","department","emp_id","salary","location"])
    r.writerow(new_emp)
    print(f"row added successfully")

print(f"=="*27)

#====================================================================================
"""Increase every employee's salary by 10%"""


df["salary"]=df[df["salary"]*1.10]
df.to_csv("updated.csv",index=False)