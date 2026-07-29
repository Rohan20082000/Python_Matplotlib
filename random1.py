# import random

# print(random.random())

import random
fruits=["apple","banana","mango"]
numbers=[1,2,3,4]
cards=["a","b","c"]
print(random.random())
print(random.randint(1,10)) # random int between 1 to 10
print(random.randrange(0,20,2))  #random integer in range 0 to 20 with gap of 2
print(random.uniform(1,9))  #random float in range
print(random.choice(fruits))
print(random.choices(fruits, k=2))
print(random.sample(numbers,3))
print(random.shuffle(cards))

from datetime import datetime
from datetime import date
print(datetime.now())
print(datetime.now().today())    
print(datetime.now().time())    
print(datetime.now().year) 
print(datetime.now().month)  
print(datetime.now().minute)
print(datetime.now().second)    
print(datetime.now().hour)             
print(datetime.now().weekday())    

"""create your own date"""
d = date(2026, 7, 25)
print(d)

"""create your own datetime"""
n=datetime(2026,8,20,8,50,45)
print(n)

"""strftime"""
c=datetime.now()
print(c.strftime("%d-%b-%Y"))

"""strptime"""
f=("2026-08-20")
q=datetime.strptime(f,"%Y-%m-%d")
print(q)