"""lists and tuples revision """

"""list"""

fruits=["mango","banana","apple"]

#indexing
x=fruits[1]
print(f"{x}")

#slicing 
y=fruits[0:2]
print(f"{y}")

#append 
fruits.append("jackfruit")
print(fruits)

#remove
fruits.remove("mango")
print(fruits)

#==============================================================================
"""tuples"""

numbers=(1,2,5,4,5,6)
print(numbers)

#indexing 
print(numbers[2])

n=numbers.count(5)
print(f"{n}")
m=numbers.index(4)
print(f"{m}") 

#======================================
"""sets"""
"""set is unordered,unchangable,unindexed and 
 dosent allo duplicates"""

s1={"bmw","audi","ferrari"}
s2={"bmw","mercidez","ferrari"}

#add item in set 
s1.add("suzuki")
print(f"{s1}")
print("=="*27)

#Difference
z=s1.difference(s2)
print(z)
print("=="*27)

#intersection 
b=s1.intersection(s2)
print(b)
print("=="*27)

#union
o=s1.union(s2)
print(o)
print("=="*27)

#remove
s1.remove("suzuki")
print(s1)
print(f"=="*27)
#======================================================
"""dictionary"""
"""dictionary is ordered,changable,indexed do not allo duplicates"""

dict={
    "names":["rohan","rahul","rohit","ranjit"],
    "age":[25,34,45,34],
    "location":["pune","mumbai","nagpur","kolhapur"]
}

print(f"{dict}")
print(f"=="*27)

#items
print(dict.items())
print(f"=="*27)
#keys
print(dict.keys())
print(f"=="*27)
#values
print(dict.values())
print(f"=="*27)

# get function is used to get the soecific column
d=dict.get("names")
print(d)