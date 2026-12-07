##################################   HYBRID INHERITANCE      #########################################
'''
- Combined more than one type of inheritance is called hybrid inheritance.
eg- SLI + MI
- SLI + HI
- MLI + MI
- MLI + HI
- MI + HI
'''
#eg-
'''
class A:
    a=12
class B(A):
    b=14
class C:
    c=15
class D:
    d=45
class E(B,C,D):
    e=18

ob = E()
print(ob.a,ob.b,ob.c,ob.d,ob.e)
'''
#eg-
'''
class A:
    a=10
class B(A):
    b=15
class C(A):
    b=20
class D(B,C):
    pass
ob = D()
print(ob.a,ob.b)
'''
#eg-
'''
class Mobile:
    def __init__(self):
        print(f"It is used for calling")
class Camera(Mobile):
    def __init__(self):
        super().__init__()
        print("It is used for clicking the photos")
class Video(Mobile):
    def __init__(self):
        super().__init__()
        print("Capturing the moment")
class SmartPhone(Camera,Video):
    def __init__(self):
        super().__init__()
        print("It cane be for any application")
ob = SmartPhone()
'''
#PART 9: Hybrid Inheritance
#Q81. Create classes A, B and C, where B and C inherit A.
#Create class D inheriting both B and C. Demonstrate hybrid inheritance.
'''
class A:
    print("A class")
class B(A):
    print("B class")
class C(A):
    print("C class")
class D(B,C):
    print("D class")

ob = D()
'''
#Q82. Create classes Person, Student and Employee.
#Create class WorkingStudent inheriting both Student and Employee.

#Q83. Create classes Vehicle, Car and Bike.
#Create class HybridVehicle inheriting Car and Bike.#

#Q84. Create classes A, B, C and D.
#Demonstrate a combination of multilevel and multiple inheritance.

#Q85. Create classes LivingThing, Animal and Plant.
#Create class SpecialOrganism inheriting Animal and Plant.

#Q86. Create classes Person, Student, Teacher and TeachingAssistant.
#Demonstrate hybrid inheritance.

#Q87. Create classes Device, Computer and Mobile.
#Create class SmartDevice inheriting Computer and Mobile.
'''
class Device:
    def disp1(self):
        print("Biriyani")
class Computer(Device):
    def disp2(self):
        super().disp1()
        print("Biriyani - 2")
class Mobile(Device):
    def disp3(self):
        super().disp1()
        print("Biriyani - 3")
class SmartDevice(Computer,Mobile):
    def disp4(self):
        super().disp3()
        print("Biriyani - 4")
        
ob = SmartDevice()
ob.disp3()
'''

#Q88. Create classes A, B, C, D and E.
#Design a hybrid inheritance structure and display methods from all accessible parent classes.
'''
class A:
    def disp(self):
        print("Class A")
class B(A):
    def disp(self):
        print("Class B")
class C(A):
    def disp(self):
        print("Class C")
class D(C,B):
    pass

    #def disp1(self):
    #    print("Class D")
class E(D):
    pass
    #def disp(self):
     #   print("Class E")

#ob = E()
ob1=D()
ob1.disp()
'''
#ob.disp1()
#ob.disp3()
#ob.disp4()
#ob.disp5()
###################
##################### PART 10: Advanced Inheritance Chaining Challenges

#Create a multilevel inheritance program with three classes.
#Each class must have a constructor and a method. Demonstrate complete constructor and method chaining.
'''
class A:
    def __init__(self):
        print("A constructor")
    def fun1(self):
        print("A class")
class B(A):
    def __init__(self):
        super().__init__()
        print("B Constructor")
    def fun2(self):
        super().fun1()
        print("B class")
class C(B):
    def __init__(self):
        super().__init__()
        print("C Constrcutor")
    def fun3(self):
        super().fun2()
        print("C class")
ob = C()

ob.fun3()
'''

#Create a multiple inheritance program where both parent classes contain constructors and methods.
#Use super() to demonstrate MRO-based chaining.
#Create a hierarchical inheritance program
#where one parent class has a constructor and three child classes have their own constructors.
#Create a hybrid inheritance program demonstrating
#the diamond problem and explain how Python’s MRO handles it.
#Create classes A, B, C and D. Override the same method in all classes and demonstrate
#which version executes.
'''
class A:
    def disp(self):
        print("A class")
class B(A):
    def disp(self):
        print("B class")
class C(B):
    def disp(self):
        print("C class")
class D(C):
    def disp(self):
        print("D class")

ob = D()
ob.disp()

A.disp(ob)
B.disp(ob)
C.disp(ob)
D.disp(ob)
'''
#Create a multilevel inheritance program where each child class
#adds one new property without losing parent properties.
'''
class A:
    def __init__(self,name):
        self.name=name
    def disp1(self):
        print(self.name)
class B(A):
    def __init__(self,name,age):
        super().__init__(name)
        self.age=age
    def disp2(self):
        super().disp1()
        print(self.age)
class C(B):
    def __init__(self,name,age,num):
        super().__init__(name,age)
        self.num=num
    def disp3(self):
        super().disp2()
        print(self.num)
ob = C("Alarjyoti",21,56)
ob.disp3()
'''
#Create a multiple inheritance program
#where two parent classes have methods with the same name. Demonstrate how changing the inheritance order changes the output.
'''
class A:
    def display(self):
        print("This is class A")
class B:
    def display(self):
        print("This is class B")
# First inheritance order: A, B
class C(A, B):
    pass
# Second inheritance order: B, A
class D(B, A):
    pass


obj1 = C()
obj1.display()

obj2 = D()
obj2.display()
'''
#Create a hybrid inheritance program
#using constructors, super(), method overriding and mro().
#Create an employee management program
#using multilevel and multiple inheritance.
#Include personal details, department details and job details.
'''
class Personal:
    def __init__(self,empid,name,age):
        self.empid=empid
        self.name=name
        self.age=age
    def disp1(self):
        print(self.empid)
        print(self.name)
        print(self.age)
class department(Personal):
    def __init__(self,empid,name,age,dept_name,location):
        super().__init__(empid,name,age)
        self.dept_name=dept_name
        self.location=location
    def disp2(self):
        print(self.dept_name)
        print(self.location)
class Job:
    def __init__(self,role,salary):
        self.role=role
        self.salary=salary
    def disp3(self):
        print(self.role)
        print(self.salary)
class Employee(department,Job):
    def __init__(self,empid,name,age,dept_name,location,role,salary):
        department.__init__(self,empid,name,age,dept_name,location)
        Job.__init__(self,
                     role,salary)
    def display(self):
        print("========Employee Details========")
        self.disp1()
        self.disp2()
        self.disp3()

ob = Employee(102,"Alarjyoti",22,"Sales","BBSR","Design Engineer",50000)

ob.display()
'''
#Design a complete real-life college management system
#using hybrid inheritance. Include University, College, Person, Student and Teacher classes.
#Demonstrate constructors, method overriding, super() and MRO.
'''
class University:
    def __init__(self,uname,uloc):
        self.uname=uname
        self.uloc=uloc
    def display(self):
        print(f"University :{self.uname}")
        print(f"Uni Loc:{self.uloc}")
class College(University):
    def __init__(self,uname,uloc,col_name,col_id):
        super().__init__(uname,uloc)
        self.col_name=col_name
        self.col_id=col_id
    def display(self):
        super().display()
        print(f"College Name:{self.col_name}")
        print(f"College Id:{self.col_id}")
class Person(College):
    def __init__(self,uname,uloc,col_name,col_id,name,age,gender):
        super().__init__(uname,uloc,col_name,col_id)
        self.name=name
        self.age=age
        self.gender=gender
    def display(self):
        super().display()
        print(f"Name:{self.name}")
        print(f"Age:{self.age}")
        print(f"gender:{self.gender}")
class Student(Person):
    def __init__(self,uname,uloc,col_name,col_id,name,age,gender,std_id,course):
        super().__init__(uname,uloc,col_name,col_id,name,age,gender)
        self.std_id=std_id
        self.course=course
    def display(self):
        super().display()
        print(f"Student Id:{self.std_id}")
        print(f"Course:{self.course}")
class Teacher(Person):
    def __init__(self,uname,uloc,col_name,col_id,name,age,gender,te_id,sub):
        super().__init__(uname,uloc,col_name,col_id,name,age,gender)
        self.te_id=te_id
        self.sub=sub
    def display(self):
        super().display()
        print(f"Teacher ID:{self.te_id}")
        print(f"subject:{self.sub}")

ob1= Student("BPUT","BBSR","GIFT",123,"Alarjyoti",22,"male",101,"CSE-AI")
ob2= Teacher("BPUT","BBSR","GIFT",123,"Miss Sanam Mam",34,"Female",105,"Civil")
print("=========Student Details=========")
ob1.display()
print("========Teacher Details=======")
ob2.display()
'''



























