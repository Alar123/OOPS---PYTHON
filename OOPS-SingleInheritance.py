#############        OOPS - 4 Pillars        ###################

#Inheritance:-
'''
- Sharing the properties from one class to another class.
- Parent class : class which is sharing the properties.
- child class  : class which is accpeting the shared properties.

- There are 5 types.
1)Single level Inheritance
2)Multi level Inheritance
3)Multiple Inheritance
4)Heirarchical inheritance
5)Hybrid Inheritance
(Back bone of the oops)

#Single level Inheritance
=========================
- In a Inheritance, when exactly one parent class with exactly one child class is present.
- shared property might be value, constructor and method.
Syntax
======
class ParentClass:
        parent class Attributes
class ChildClass(ParentClass):
        ParentClass Attribute(Not written)
        ChildClassAttribute
'''
#eg-
'''
class A:
    a=10
    b=20
class B(A):
    c=30
    d=40
ob=B()
print(A.a,A.b)
print(B.c,B.d,B.a,B.b)
print(B.__dict__)
print(B.__weakref__)
'''
'''
- Why 'Chaining' required?
- To connect parent class with child class in terms of constructor or method.

Chaining
========
Process of connecting (Inter-Linking) of the elements from one class to another class.

1)Constructor Chaining:-Process of calling  by the help of one constrcutor to another constructor.

2)Method Chaining:-Process of calling   by the help if one method to another method .

*)super()
=========
this method which is access / present the construtor / method of parent class from child class.

1)Constructor Chaining
======================
Syntax:
======
super().__init__(arguments)
'''
#eg-
'''
class Company:
    def __init__(self,name,loc,no_emp):
        self.name=name
        self.loc=loc
        self.no_emp=no_emp
class Employee(Company):
    def __init__(self,name,loc,no_emp,address,mobile):
       # super().__init__(name,loc,no_emp)
        #super(Employee,self).__init__(name,loc,no_emp)
        Company.__init__(self,name,loc,no_emp)
        self.address=address
        self.mobile=mobile

ob1 = Employee("Saranjib","Hyd",34,"Ameerpet",9078584622)
print(ob1.loc,ob1.mobile)
'''
############################     TYPES OF INHERITANCE WITH CHAINING
##############   PART 1: Single Inheritance
#1. Father and Son
#Create a class Father with a method father_details(). Create a class Son inheriting Father and display father details using a Son object.
'''
class Father:
    def father_details(self):
        self.f_name="Ramesh ch Tarai"
        self.f_occu="Farmer"
        self.add="Puri"
class Son(Father):
    pass

ob1 = Son()
ob1.father_details()
print(ob1.f_name,ob1.f_occu,ob1.add)
'''

#2. Animal and Dog
#Create a class Animal with an eat() method. Create a class Dog inheriting Animal and display both eating and barking.
'''
class Animal:
    def eat(self):
        self.a_name="Tiger"
        self.food_type="non-veg"
class Dog(Animal):
    def brak(self):
        self.d_name="Mitu"
        self.ba="roar"

ob1 = Dog()
ob1.eat()
ob1.brak()
print(ob1.a_name,ob1.food_type,ob1.d_name,ob1.ba)
'''
#3. Person and Student
#Create a class Person with name and age. Create a class Student inheriting Person and display student details.
'''
class Person:
    name="Alar"
    age=22
class Student(Person):
    pass
ob1 = Student()
print(ob1.name,ob1.age)
print(Student.name,Student.age)
'''
#4. Vehicle and Car
#Create a class Vehicle with brand and speed. Create a class Car inheriting Vehicle and display car details.
'''
class Vehicle:
    brand="Toyota"
    speed="110km/h"
class Car(Vehicle):
    pass
ob1=Car()
print(Car.brand,Car.speed)
'''
#5. Bank and Account
#Create a class Bank with a bank name. Create a class Account inheriting Bank and display account details.
'''
class Bank:
    name="SBI"
class Account(Bank):
    pass
ob1=Account()
print(Account.name)
'''
#6. Employee and Developer
#Create a class Employee with employee ID and name. Create a class Developer inheriting Employee and display developer details.
'''
class Employee:
    emp_id=101
    name="Harihar"
class Developer(Employee):
    pass
ob1=Developer()
print(ob1.emp_id,ob1.name)
'''
#7. Shape and Circle
#Create a class Shape with a method display_shape(). Create a class Circle inheriting Shape and display circle information.
'''
class Shape:
    def display(self):
        print("This is the shape.")
class Circle(Shape):
    def __init__(self):
        self.radius=int(input("Enter radius:"))
        self.color=input("Enter color")

    def display_circle(self):
        self.display()
        print(f"The radius is :{self.radius}")
        print(f'The color is :{self.color}')

ob1 = Circle()
ob1.display_circle()
'''
#8. Mobile and SmartPhone
#Create a class Mobile with a method call(). Create a class SmartPhone inheriting Mobile and add an internet browsing method.
'''
class Mobile:
    def call(self):
        print("This is my android")
class SmartPhone(Mobile):
    def internet_browsing(self):
        self.call()
        self.net_type=input("Enter My netwrok type:(4G/5G)")
        self.fold=input("This is foldable:(yes/no)")

        print(f"The network Type:{self.net_type}")
        print(f"The Foldable Type:{self.fold}")
        

ob1 = SmartPhone()
ob1.internet_browsing()
'''
#9. College and Department
#Create a class College with college name and location. Create a class Department inheriting College and display department details.
'''
class College:
    c_name="GIFT"
    loc="BBSR"
class Dept(College):
    def displ(self):
        self.no_emp=int(input("Enter number of Employee:"))
        self.dept_name=input("Department Name:")
        print(f"Number of Employees:{self.no_emp}")
        print(f"DEPRATMENT NAME:{self.dept_name}")
        print(f"College Name:{self.c_name}")
        print(f"Location:{self.loc}")
    
ob1=Dept()
ob1.displ()
'''
#10. Product and ElectronicProduct
#Create a class Product with product name and price. Create a class ElectronicProduct inheriting Product and display warranty details.
'''
class Product:
    p_name="Television"
    p_price=15000

class ElectronicProduct(Product):
    def warrnty_display(self):
        self.w_year=int(input("Enter How many years required for warrnty claiming:"))
        self.g_year=int(input("Enter How many years required for guarrnty claiming:"))
        print(f"Total Warranty year avaialble for this product.{self.w_year}")
        print(f"Total Gurranty year avaialble for this product.{self.g_year}")
        print(f'Product name is {self.p_name}')
        print(f"Product price is {self.p_price}")
ob1 = ElectronicProduct()
ob1.warrnty_display()
'''
#OR
'''
class Product:
    p_name="Television"
    p_price=15000

class ElectronicProduct(Product):

    def __init__(self):
        self.w_year=int(input("Enter How many years required for warrnty claiming:"))
        self.g_year=int(input("Enter How many years required for guarrnty claiming:"))
    def warrnty_display(self):
        print(f"Total Warranty year avaialble for this product.{self.w_year}")
        print(f"Total Gurranty year avaialble for this product.{self.g_year}")
        print(f'Product name is {self.p_name}')
        print(f"Product price is {self.p_price}")
ob1 = ElectronicProduct()
ob1.warrnty_display()
'''        
#PART 2: Single Inheritance – Constructor Chaining
#11. Create a parent class Father with a constructor displaying “Father Constructor”.
#Create a child class Son with a constructor displaying “Son Constructor”. Use a Son object.
'''
class Father:
    def __init__(self):
        print("Father Constructor")
class Son(Father):
    def __init__(self):
        print("Son Constructor")
ob1=Father()
'''
#12. Create a parent class Person with a parameterized constructor accepting name.
#Create a child class Student and call the parent constructor using super().
'''
class Person:
    def __init__(self,name,add):
        self.name=name
        self.add=add
class Student(Person):
    def __init__(self,name,add,course,mark):
        super().__init__(name,add)
        self.course=course
        self.mark=mark
ob1 = Student("Alarjyoti","BBSR","PYTHON",85)
print(ob1.name,ob1.add,ob1.mark)
'''
#13. Create a parent class Vehicle with a constructor accepting brand.
#Create a child class Car with a constructor accepting brand and model. Display both.
'''
class Vehicle:
    def __init__(self,brand):
        self.brand=brand
class Car(Vehicle):
    def __init__(self,brand,model):
        super().__init__(brand)
        self.model=model
ob1=Car("TOYOTA","LEGENDER")
print(ob1.brand,"\n",ob1.model)
'''
#14. Create a parent class Employee with a constructor accepting employee ID.
#Create a child class Manager with a constructor accepting employee ID and department. Use super().
'''
class Employee:
    def __init__(self,emp_id):
        self.emp_id=emp_id
class Manager(Employee):
    def __init__(self,emp_id,dept):
        super(Manager,self).__init__(emp_id)
        self.dept=dept
ob1=Manager(102,"FINANCE")
print(ob1.emp_id,ob1.dept)
'''
#15. Create a parent class Animal with a constructor displaying its initialization message.
#Create a child class Dog and demonstrate constructor chaining.
'''
class Animal:
    def __init__(self):
        print("Parent Constructor")
class Dog(Animal):
    def __init__(self):
        super().__init__()
        print("Child constructor")
ob=Dog()
'''
#16. Create a parent class BankAccount with account number and balance.
#Create a child class SavingsAccount with interest rate. Initialize all values using constructor chaining.
'''
class BankAccount:
    def __init__(self,ac_no,balance):
        self.ac_no=ac_no
        self.balance=balance
class SavingAccount(BankAccount):
    def __init__(self,ac_no,balance,rate_o_int):
        super().__init__(ac_no,balance)
        self.rate_o_int=rate_o_int
ob1=SavingAccount(12345,90000,6.7)
print(ob1.ac_no,ob1.balance,ob1.rate_o_int)
'''   
#17. Create a parent class College with a constructor accepting college name.
#Create a child class Student with student name. Display both details.
'''
class College:
    def __init__(self,c_name):
        self.c_name=c_name
class Student(College):
    def __init__(self,c_name,std_name):
        super().__init__(c_name)
        self.std_name=std_name
ob=Student("GIFY","Alarjypoti")
print(ob.c_name,ob.std_name)
'''
#18. Create a parent class Mobile with brand and price.
#Create a child class SmartPhone with operating system. Initialize using super().
'''
class Mobile:
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
class SmartPhone(Mobile):
    def __init__(self,brand,mobile,os):
        super().__init__(brand,mobile)
        self.os=os
ob=SmartPhone("VIVO","vivo x 200 fe","ANDROID")
print(ob.brand,ob.price,ob.os)
'''
#19. Create a parent class Company with company name.
#Create a child class Employee with employee name and salary. Demonstrate constructor chaining.
'''
class Company:
    def __init__(self,c_name):
        self.c_name=c_name
class Employee(Company):
    def __init__(self,c_name,employee,Salray):
        super().__init__(c_name)
        self.employee=employee
        self.Salray=Salray
ob1=Employee("MICROSOFT",12000,"500000 per employee")
print(ob1.c_name,ob1.employee,ob1.Salray)
'''
#20. Create a parent class Person with a constructor accepting name and age.
#Create a child class Teacher with subject and demonstrate complete constructor chaining.
'''
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
class Teacher(Person):
    def __init__(self,name,age,sub):
        super().__init__(name,age)
        self.sub=sub
ob=Teacher("Alrjyoti",23,"Python")
print(ob.name,ob.age,ob.sub)
'''













