"""encapsulation"""
class bankaccount:
    def __init__(self):
        self.__balance=50000


    def deposit(self,amount):
       if amount>0:
           self.__balance+=amount

    def withdraw(self,amount):
        if self.__balance>amount:
            self.__balance-=amount

    def show_balance(self):
        print(f"Balance:{self.__balance}")

b1=bankaccount()
b1.deposit(50000)
b1.withdraw(31100)
b1.show_balance()

#===========================================================================================

class company:
    def __init__(self):
        self.__salary=5000

    def deposite(self,amount):
        if amount>0:
            self.__salary+=amount
        
    def withdraw(self,amount):
        if amount<self.__salary:
            amount-=self.__salary
    
    def display_com(self):
        print(f"Salary:{self.__salary}")

c1=company()
c1.deposite(1000)
c1.withdraw(1000)
c1.display_com()

#=====================================================================================
"""atm balance chack"""
class ATM:
    def __init__(self):
        self.__password=1234

    def change_pass(self,new_pass):
        if new_pass!=self.__password:
            print(f"password changed successfully")
        else:
            print(f"password is not changed")

    def display_pass(self):
        print(f"password:{self.__password}")

a1=ATM()
a1.change_pass(1236)

#===========================================================================
"""car speed"""

class car:
    def __init__(self):
        self.__speed=0

    def accelerator(self):
        self.__speed+=20

    def breaks(self):
        self.__speed-=10

    def display_speed(self):
        print(f"speed:{self.__speed}")

c1=car()
c1.accelerator()
c1.breaks()
c1.display_speed()

#=========================================================================================
"""mobile battery"""

class mobile:
    def __init__(self):
        self.__battery=100

    def use_phone(self):
        self.__battery-=90

    def charge(self):
        self.__battery+=50

    def show_battery(self):
        print(f"battery:{self.__battery}")

m1=mobile()
m1.use_phone()
m1.charge()
m1.show_battery()

#==============================================================================================
"""online shoping cart"""
class shoping:
    def __init__(self):
        self.__total=0

    def add_items(self,items):
        self.__total+= items

    def display_shopping(self):
        return self.__total
    
s1=shoping()
s1.add_items(300)
s1.add_items(500)
print(s1.display_shopping())

#=================================================================================================
"""voting eligibility"""

class voting:
    def __init__(self):
        self.__age=0

    def get_age(self,age):
        if age>18:
            self.__age=age

    def eligible(self):
        if self.__age>18:
            print("you are eligible to vote")
        else:
            print("you are miner in age")


v1=voting()
v1.get_age(19)
v1.eligible()

#==========================================================================================

class user:
    def __init__(self):
        self.__password=1234

    def login(self,password):
        if password==self.__password:
            print(f"Login successfully")
        else:
            print(f"login failed")

u=user()
u.login(1234)
u.login(4567)

#==============================================================================================

