##################################       OOPS Pillar 3 - ENCAPSULATION       #########################################
'''
- It is a method of protecting and preveniting data.
- It is wrapping the data and method together in to a single unit or class.

ACCESS SPECIFIER
================
Access - Sharing
Specifier - Specified data

-> The property of sharing the data is called access specifier.
-> 3 ways:
1) public data
---------------
->The data can be accessed by any one.
2) Protected data
-----------------
-> The data which can be accessed by only authorized person.
3) Private data
---------------
-> The data which can be acceseed by only limited user like ownwer, editor,co-owner

Syntax of access specifier
==========================
1)public data
--------------
variable = value

def method_name():
        pass

2)Protected data
----------------
_variable=value

def _function_name():
        pass
'''
#eg-
'''
class Bank:
    name="SBI"
    loc="SR Nagar"
    _manager="Mr Alarjyoti"

    def __init__(self):
        self.person=input("Enter perosn name:")
        self._mob_no=int(input("Enter Mobile number:"))
    def _display(self):
        print(self.name,self.loc,self._manager)
        print(self.person,self._mob_no)
ob=Bank()
Bank._display(ob)
#ob._display()
#bank._
'''
'''
3)Private data
--------------
__variable=value

def __function_name():
        pass
'''
#eg-
'''
class Bank:
    name="SBI"
    loc="SR Nagar"
    #_manager="Alarjyoti"
    __mno=9078584622

    def __init__(self):
        self.person=input("Entyer person Name:")
        self.mob_no=int(input("Enter Mobile number:"))
        self.__age=int(input("Enter Age:"))
    def __display(self):
        print(self.name,self.loc,self.__mno)
        print(self.person,self.mob_no,self.__age)

ob = Bank()

ob.__display()
'''
#Error
#Over come to this method using name mangling 

#Name mangling
'''
Name mangaling is a mechnaism in python it changes the name of attributes and method and start that underscore of a ,method.
Syntax:-
1)ob._className__Property
2)ClassName._ClassName_property
(OR)
3)ob._ClassName__MethodName()
4)ClassName._ClassName__MethodName()
'''
'''
class Bank:
    name="SBI"
    loc="SR Nagar"
    _manager="Alarjyoti"
    __mno=9078584622

    def __init__(self):
        self.person=input("Entyer person Name:")
        self.mob_no=int(input("Enter Mobile number:"))
        self.__age=int(input("Enter Age:"))
    def __display(self):
        print(self.name,self.loc,self._manager,self.__mno)
        print(self.person,self.mob_no,self.__age)

ob = Bank()

ob._Bank__display()
#Bank._Bank__display()
'''
#Getter and Setter Method
#getter:-The method which will accept(to take) the values.
#setter:-The method which will set(fix) the values.
#eg:-
'''
class NareshIT:
    def __init__(self):
        self.add=input("Enter Address:")
        self._contact=int(input("Enter Contact number:"))
        self.__fees=0
    def get_fees(self):
        self.__fees=int(input("Enter fees:"))
    def set_fees(self):
        return self.__fees

class PlacementBatch(NareshIT):
    def __init__(self):
        super().__init__()
        self._students=int(input("Enter number of Students:"))
        self.course=input("Enter course:")
        self.__duration=""
    def get_duration(self):
        self.__duration=input("Enter Coruse duration:")
    def set_duration(self):
        return self.__duration
    def display1(self):
        self.get_fees()
        self.get_duration()
        print(self.set_fees())
        print(self.set_duration())
        print(self.add,self._contact)
        print(self._students,self.course)
ob = PlacementBatch()
ob.display1()
'''
#Q6. College Management System
#Create two classes:
#- College: Initialize college name, location and contact number.
#- Student(College): Initialize student name, roll number and course.
#Requirements:
#1. Use single inheritance.
#2. Use constructor chaining with super().
#3. Declare __fees as a private variable in the child class.
#4. Create getter and setter methods for fees.
#5. Display college and student details.
#Enter College Name: Naresh IT
#Enter College Location: Hyderabad
#Enter Contact Number: 9876543210####
#####################################
#Enter Student Name: Rahul                                          
#Enter Roll Number: 101                                                 
#Enter Course Name: Python Full Stack
#Enter Course Fees: 25000#
#--------- College Details ---------
#College Name: Naresh IT
#College Location: Hyderabad
#Contact Number: 9876543210#
#--------- Student Details ---------
#Student Name: Rahul
#Roll Number: 101
#Course Name: Python Full Stack
#Course Fees: 25000
'''
class College:
    def __init__(self):
        self.c_name=input("Enter College Name:")
        self.loc=input("Enter Location of this college:")
        self.co_num=int(input("Enter Contact number:"))
        
class Student(College):
    def __init__(self):
        super().__init__()
        self.std_name=input("Enter Student Name:")
        self.roll=int(input("Enter Roll number:"))
        self.course=input("Enter course name:")
        self.__fees=0

    def get__fees(self):
        self.__fees=int(input("Enter fees :"))
    def set__fees(self):
        return self.__fees
    def disp(self):
        self.get__fees()
        print("---------College Details--------")
        print(f"College Name:{self.c_name}")
        print(f"College Location:{self.loc}")
        print(f"Contact Number:{self.co_num}")
        print()

        print("--------Student Details-----------")
        print(f"Student Name:{self.std_name}")
        print(f"Roll number:{self.roll}")
        print(f"Course Name:{self.course}")
        
        print(f"Course fees:{self.set__fees()}")


ob2=Student()

ob2.disp()
'''
#Requirements:
#1. Create a parent class Product.
#2. Initialize the following product details:
 #  - Product ID
  # - Product Name
   #- Brand
   #- Product Price
#3. Create a child class Order(Product).
#4. Initialize the following order details:
 #  - Customer Name
 #  - Quantity
#5. Use single inheritance.
#6. Use constructor chaining with super().
#7. Declare __total_price as a private variable and initialize it to 0.
#8. Create a setter method set_total_price() to calculate and assign the total price.
#9. Create a getter method get_total_price() to return the total price.
#10. Display all product and order details along with the total price.
#3. Expected Output Type
#Enter Product ID: 101
#Enter Product Name: Laptop
#Enter Brand Name: Dell
#Enter Product Price: 45000
#Enter Customer Name: Rahul
#Enter Quantity: 2

#========== Product Details ==========
#Product ID: 101
#Product Name: Laptop
#Brand Name: Dell
#Product Price: 45000

#========== Order Details ==========
#Customer Name: Rahul
#Quantity: 2
#Total Price: 90000#
'''
class Product:
    def __init__(self):
        self.p_id=int(input("Enter Product ID:"))
        self.p_name=input("Enter Product name:")
        self.brand=input("Enter brand Name:")
        self.price=int(input("Enter Product Price:"))

class Order(Product):
    def __init__(self):
        super().__init__()
        self.c_name=input("Enter Customer Name:")
        self.q=int(input("Enter Quantity:"))
        self.__total_price=0

    def get__price(self):
        self.__total_price=self.price*self.q
    def set__price(self):
        return self.__total_price

    def display(self):
        self.get__price()
        print("============PRODUCT DETAILS===============")
        print(f"Product ID:{self.p_id}")
        print(f"Product Name:{self.p_name}")
        print(f"Brand Name:{self.brand}")
        print(f"Product Price:{self.price}")
        print()
        print(f"===========Order Details=================")
        print(f"Customer Name:{self.c_name}")
        print(f"Quantity:{self.q}")
        print(f"Total Price:{self.set__price()}")

ob = Order()

ob.display()
'''
'''
Property method
===============
- The process of accessing the elements same like getter and setter
- method but with same name and a decorator.

@property
def methodname(self):
        pass

@methodname.setter
def methodname(self,arguments):
        pass
'''
#eg:-
'''
class Person:
    
    def __init__(self):
        self.name='Poojita'
        self._age=22
        self.__mno=0
    @property
    def display1(self):
        return self.__mno
    @display1.setter
    def display1(self,number):
        self.__mno=number
    def read1(self):
        print(self.number)

ob = Person()
ob.number=1234
ob.read1()
'''
#eg-
'''
class Employee:
    def __init__(self):
        self.name=input("Enter Name:")
        self._age=int(input("Enter Age:"))
        self.__email=""

    @property
    def display(self):
        return self.__email
    @display.setter
    def display(self,email):
        self.__email=email
    def disp(self):
        print(f"Email :{self.email}")

ob = Employee()
ob.email="alarjyoti@1234"
ob.disp()
'''
#eg-
'''
class BankAccount:
    def __init__(self):
        self.name=input("Enter BankAccount:")
        self._acc_no=int(input("Enter account number:"))
        self.__balance=0

    @property
    def display(self):
        return self.__balance
    @display.setter
    def display(self,balance):
        self.__balance=balance

    def disp(self):
        print(f"Balance :{self.balance}")

ob = BankAccount()

ob.balance=12345678
ob.disp()
'''
        


    
    











































