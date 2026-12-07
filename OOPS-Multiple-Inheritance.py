###############           Multiple Inheritance             ########################
'''
-In this inheritance , more than one  parent class sharing the properties with  exactly one child classs.
Syntax
=====
class ParentClass1:
        #Attribute
class ParentClass2:
        #Attribute
class ParentClass3:
        #atrribute
...
class ChildClass(ParentClass1,ParentClass2,ParentClass3,....,ParentClass N)

        #Attribute

'''
# MRO()-When a child class inherits from two or more parent classes,
#and both parent classes have a method with the same name, Python needs to decide which method to execute.
#eg:-
'''
class A:
    a=10
    b=20
class B:
    c=40
    d=89
class C(A,B):
    x=90
    y=45
ob = C()
print(ob.a,ob.c,ob.y)
'''
#eg:-
'''
class Car:
    wheels=4
    def __init__(self):
        self.steering=input("Enter the type of steering:")
        self.seats=input("Enter how many seats are avaialble:")
    def disp1(self):
        print(f"Wheels are {self.wheels}")
        print(f"Steering are {self.steering}",end=' ')
        print(f"No of seats {self.seats}")
class Aircraft:
    machine = "Automated"
    def __init__(self):
        self.mileage=input("Enter mileage:")
        self.fuel_type=input("Enter the fuel type:")
    def disp2(self):
        print(f"the machine {self.machine}")
        print(f"Mileage type is {self.mileage}")
        print(f"Fuel type is {self.fuel_type}")
class FlyingCar(Car,Aircraft):
    def __init__(self):
        Car.__init__(self)
        Aircraft.__init__(self)
    def disp3(self):
        super().disp1()
        super().disp2()
ob = FlyingCar()
ob.disp3()
'''
#eg:-
'''
class A:
    def show(self):
        print("Class A")
class B:
    def show(self):
        print("Class B")
class C(A,B):
    pass

ob = C()
ob.show()
print(C.mro())
'''
'''
#48. Create classes Father and Mother, each with a constructor.
#Create a class Child and demonstrate constructor execution using super().

class Father:
    def __init__(self):
        self.f_name=input("Father Name:-")
    def disp1(self):
        print(f"Father Name:-{self.f_name}")
class Mother:
    def __init__(self):
        self.m_name=input("Mother Name:")
    def disp2(self):
        print(f"Mother Name:-{self.m_name}")
class Child(Father,Mother):
    def __init__(self):
        F.__init__()
        super().__init__()
    def disp3(self):
        super().disp1()
        super().disp2()
ob = Child()
ob.disp3()
'''
#49. Create classes A and B, each containing a constructor and a method.
#Create class C(A, B) and demonstrate constructor and method access.
#50. Create classes A and B with a method having the same name.
#Create class C(A, B) and identify which method gets executed.
#########################  ==================  ################################33

#51. Create classes A, B and C, where C inherits A and B.
#Display the MRO using C.mro().
'''
class A:
    def show1(self):
        print("Class A")
class B:
    def show2(self):
        print("Class B")
class C(A,B):
    def show3(self):
        print("Class C")
ob = C()
ob.show3()
print(C.mro())
'''
#52. Create classes Father and Mother, each having a constructor.
#Create class Child(Father, Mother) and observe constructor execution.
#53. Create classes A and B, each containing a method named display().
#Create class C(A, B) and demonstrate method resolution.
#54. Create classes A, B and C. Use super() in each constructor and demonstrate cooperative constructor chaining.

'''
class A:
    def __init__(self):
        print("A constructor")
        super
class B:
    def __init__(self):
        print("B constructor")
class C(A,B):
    def __init__(self):
        print("C constructor")
        
ob = C()
print(C.mro())
'''
#55. Create classes A and B, both having an info() method.
#Create class C(A, B) and display the MRO.
#56. Create classes Teacher and Artist.
#Create class Person(Teacher, Artist) and demonstrate method chaining using super().
#57. Create classes A, B, C and D,
#where D inherits B and C, and both B and C inherit A. Display the MRO.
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
ob=D()
ob.disp()
print(D.mro())
'''
#58. Create classes Father and Mother with different properties.
#Create class Child inheriting both and display all properties.
'''
class Father:
   def __init__(self):
       self.f_name=input("My Father's Name is :-")
       self.f_color=input("My Father's Color is:-")
   def disp1(self):
       print("FAther's name",{self.f_name})
       print("Color ",{self.f_color})
class Mother:
    def __init__(self):
        self.m_name=input("Mother name:")
        self.m_color=input("Mother color:")
    def disp2(self):
        print(self.m_name)
        print(self.m_color)
class Child(Father,Mother):
    def __init__(self):
        Father.__init__(self)
        Mother.__init__(self)
    def disp3(self):
        super().disp1()
        super().disp2()
ob = Child()
ob.disp3()
'''
#59. Create classes A, B and C. Each class must have a constructor using super().
#Demonstrate the execution order.
'''
class A:
    def __init__(self):
        print("A class")
        super().__init__()
class B:
    def __init__(self):
        print("B Class")
        super().__init__()
class C(A,B):
    def __init__(self):
        print("C class")
        super().__init__()

ob = C()
'''
#60. Create classes A, B and C with the same method name.
#Create class D(A, B, C) and identify which method executes.
'''
class A:
    def show(self):
        print("A class")
class B:
    def show(self):
        print("B class")
class C:
    def show(self):
        print("C class")
class D(A,B,C):
    def show(self):
        print("D class")

ob = D()
ob.show()
print(D.mro())
'''
#Q1. University Management System
#Scenario: A university maintains student and faculty information.
#Create three classes:
#- Student: Initialize student name and roll number.
#- Faculty: Initialize faculty name and department.
#- University: Initialize university name.
#Create a class Person(Student, Faculty, University).
#Requirements:
#1. Initialize all properties using constructors.
#2. Use multiple inheritance.
#3. Display all information using a single method.
#4. Demonstrate constructor chaining using super().
#Expected output:
#University: BPUT
#Student Name: Alarjyoti
#Roll Number: 101
#Faculty Name: Amit
#Department: Computer Science

#Parameterzied Constructor
'''
class Student:
    def __init__(self,s_name,roll):
        self.s_name=s_name
        self.roll=roll
class Faculty:
    def __init__(self,f_name,depart):
        self.f_name=f_name
        self.depart=depart
class University:
    def __init__(self,uname):
        self.uname=uname

class Person(Student,Faculty,University):
    def __init__(self,s_name,roll,f_name,depart,uname):
        Student.__init__(self,s_name,roll)
        Faculty.__init__(self,f_name,depart)
        University.__init__(self,uname)    
    def disp(self):
        print(self.s_name)
        print(self.roll)
        print(self.f_name)
        print(self.depart)
        print(self.uname)
ob=Person("Alarjyoti",123,"Rajesh Sir","PDS","NIT")
ob.disp()
'''
#Q2. Employee Salary Management
#Scenario: A company calculates employee salary using basic salary and bonus.
#Create classes:
#- BasicSalary: Initialize basic salary.
#- Bonus: Initialize bonus amount.
#- Employee(BasicSalary, Bonus): Calculate and display total salary.
#Requirements:
#1. Use multiple inheritance.
#2. Use super() for constructor chaining.
#3. Calculate total salary.
#Expected output:
#Basic Salary: 25000
#Bonus: 5000
#Total Salary: 30000
'''
class BasicSalary:
    def __init__(self):
        self.base=int(input("Enter your basic salary:"))

class Bonus:
    def __init__(self):
        self.bonous=int(input("Enter your bonus:"))
class Employee(BasicSalary,Bonus):
    def __init__(self):
        BasicSalary.__init__(self)
        Bonus.__init__(self)
    def disp(self):
        print(f"Basic Salary: {self.base}")
        print(f"Bonus: {self.bonous}")
        print(f"Total Salary: {self.base+self.bonous}")
        
        
ob= Employee()
ob.disp()
print(Employee.mro())
#OR
class BasicSalary:
    def __init__(self):
        super().__init__()
        self.base=int(input("Enter your basic salary:"))

class Bonus:
    def __init__(self):
        super().__init__()
        self.bonous=int(input("Enter your bonus:"))
class Employee(BasicSalary,Bonus):
    def __init__(self):
        super().__init__()
        #BasicSalary.__init__(self)
        #Bonus.__init__(self)
    def disp(self):
        print(f"Basic Salary: {self.base}")
        print(f"Bonus: {self.bonous}")
        print(f"Total Salary: {self.base+self.bonous}")
        
        
ob= Employee()
ob.disp()
print(Employee.mro())
'''
#Q5. Student Examination System
#Scenario: A student has academic information and examination marks.
#Create classes:
#- Student: Initialize student name and roll number.
#- Marks: Initialize three subject marks.
#- Result(Student, Marks): Calculate total and percentage.
#Requirements:
#1. Use multiple inheritance.
#2. Use constructor chaining.
#3. Calculate total marks and percentage.
#4. Display Pass if all subject marks are 40 or above; otherwise Fail.
#Expected output:
#Student Name: Alarjyoti
#Roll Number: 101
#Total Marks: 240
#Percentage: 80.0%
#Result: Pass
'''
class Student:
    def __init__(self):
        self.name=input("Enter Student Name:")
        self.roll=int(input("Enter any roll number:"))
class Mark:
    def __init__(self):
        self.sub1=int(input("Enter mark or subject 1:"))
        self.sub2=int(input("Enter mark or subject 2:"))
        self.sub3=int(input("Enter mark or subject 3:"))
class Result(Student,Mark):
    def __init__(self):
        Student.__init__(self)
        Mark.__init__(self)
    def disp(self):
        total=300
        total_mark=self.sub1 + self.sub2 + self.sub3
        print(f"Student Name:{self.name}")
        print(f"Roll no:{self.roll}")
        print(f"Total Mark: {total_mark}")
        print(f"PercentageL: {((total_mark)/total)*100}")

        if self.sub1>40 and self.sub2>40 and self.sub3>40:
            print("Pass")
        else:
            print("Fail")

ob = Result()
ob.disp()
'''
#Q7. Diamond Inheritance – Employee Management
#Scenario: An employee receives information from two different management classes.
#Create classes:
#- Person: Initialize employee name.
#- Department(Person): Initialize department name.
#- Salary(Person): Initialize salary.
#- Employee(Department, Salary): Display complete employee information.
#Requirements:
#1. Use diamond inheritance.
#2. Use super() in every constructor.
#3. Display the MRO using Employee.mro().
#4. Demonstrate that the common Person constructor executes only once.
#Expected output:
#Employee Name: Alarjyoti
#Department: IT
#Salary: 40000
'''
class Person:
    def __init__(self):
        self.emp_name=input("Employee Name:")
class Department(Person):
    def __init__(self):
        super().__init__()
        self.d_name=input("Enter Department Name:")
class Salary(Person):
    def __init__(self):
        super().__init__()
        self.sal=int(input("Enter Salary:"))
class Employee(Department,Salary):
    def __init__(self):
        super().__init__()

    def disp(self):
        print(f"Employee Name:{self.emp_name}")
        print(f"Department:{self.d_name}")
        print(f"Salary:{self.sal}")

ob=Employee()
ob.disp()
print(Employee.mro())
'''
#Q9. Hospital Management System – Constructor Chaining
#Scenario: A hospital manages patient, doctor and billing information.
#Create classes:
#- Patient: Initialize patient name and age.
#- Doctor: Initialize doctor name and specialization.
#- Billing: Initialize consultation fee and medicine charges.
#- Hospital(Patient, Doctor, Billing): Display all information and calculate the total bill.
#Requirements:
#1. Use multiple inheritance.
#2. Use super() in every constructor.
#3. Demonstrate constructor execution order.
#4. Calculate total bill.
#5. Display the MRO.
#Expected output:
#Patient Name: Rahul
#Age: 25
#Doctor Name: Amit
#Specialization: Cardiologist
#Consultation Fee: 1000
#Medicine Charges: 500
#Total Bill: 1500
'''
class Patient:
    def __init__(self):
       # super().__init__()
        self.p_name=input("Enter Patient Name:")
        self.age=int(input("Enter age of Patient:"))
        super().__init__()
class Doctor:
    def __init__(self):
        #super().__init__()
        self.d_name=input("Enter Doctor Name:")
        self.spe=input("Enter Doctor's Specialization:")
        super().__init__()
class Billing:
    def __init__(self):
        
        self.fee=int(input("consultation fee:"))
        self.charge=int(input("medicine charges:"))
        super().__init__()
class Hospital(Patient, Doctor, Billing):
    def __init__(self):
        super().__init__()

    def disp(self):
        print(f"Patient Name: {self.p_name}")
        print(f"Age:{self.age}")
        print(f"Doctor Name:{self.d_name}")
        print(f"Specialization:{self.spe}")
        print(f"Consultation Fee:{self.fee}")
        print(f"Medicine Charges:{self.charge}")
        print(f"Total Bill:{self.fee+self.charge}")
ob = Hospital()
ob.disp()
print(Hospital.mro())
'''
#OR
# Parameterized Constructor
'''
class Patient:
    def __init__(self,p_name,age,*args):
        super().__init__(*args)
        self.p_name=p_name
        self.age=age
class Doctor:
    def __init__(self,d_name,spe,*args):
        super().__init__(*args)
        self.d_name=d_name
        self.spe=spe
class Billing:
    def __init__(self,fee,charge,*args):
        super().__init__(*args)
        self.fee=fee
        self.charge=charge
class Hospital(Patient, Doctor, Billing):
    def __init__(self,p_name,age,d_name,spe,fee,charge):
        super().__init__(p_name,age,d_name,spe,fee,charge)
    def disp(self):
        print(f"Patient Name: {self.p_name}")
        print(f"Age:{self.age}")
        print(f"Doctor Name:{self.d_name}")
        print(f"Specialization:{self.spe}")
        print(f"Consultation Fee:{self.fee}")
        print(f"Medicine Charges:{self.charge}")
        print(f"Total Bill:{self.fee+self.charge}")
        
ob = Hospital("Rahul",23,"Mr Amit","Cardiology",1000,500)
ob.disp()
print(Hospital.mro())
'''
#Q10. Banking Transaction System – Advanced MRO
#Scenario: A banking application supports deposit, withdrawal and transaction history.#
#Create classes:
#- Account: Initialize account holder name and balance.
#- Deposit: Create a method to deposit money.
# Withdraw: Create a method to withdraw money.
#- Transaction(Account, Deposit, Withdraw): Display account details and perform transactions.
#Requirements:
#1. Use multiple inheritance.
##2. Use super() for constructor chaining.
#3. Implement deposit and withdrawal methods.
#4. Prevent withdrawal if the amount exceeds the available balance.
#5. Demonstrate method resolution using MRO.
#6. Override one method inside Transaction.
#Expected output:
#Account Holder: Alarjyoti
#Opening Balance: 10000
#Deposited: 5000
##Withdrawn: 3000
#Available Balance: 12000
'''
class Account:
    def __init__(self, name, balance, *args):
        super().__init__(*args)
        self.name = name
        self.balance = balance

    def display(self):
        print("Account Holder:", self.name)
        print("Opening Balance:", self.balance)


class Deposit:
    def __init__(self, *args):
        super().__init__(*args)

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Deposited:", amount)


class Withdraw:
    def __init__(self, *args):
        super().__init__(*args)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient Balance")


class Transaction(Account, Deposit, Withdraw):

    def __init__(self, name, balance):
        super().__init__(name, balance)

    # Method Overriding
    def display(self):
        print("Account Holder:", self.name)
        print("Opening Balance:", self.balance)


ob = Transaction("Alarjyoti", 10000)

ob.display()
ob.deposit(5000)
ob.withdraw(3000)

print("Available Balance:", ob.balance)

print("\nMRO:")
print(Transaction.mro())

'''

        
















        



