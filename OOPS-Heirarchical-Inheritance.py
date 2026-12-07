######################################     Heirarchical Inheritance ######################
'''
->In this inheritance , Exactaly one parent class with Multiple child class can be found.
Syntax
======
class ParentClass:
        Attributes
class ChildClass(ParentClass):
        Attribute
class ChildcLAss(ParentClass):
        Attributes
:
:
:
class ChildcLass N(ParentClass):
        Attributes
'''
#eg:-
'''
class A:
    a=10
    b=20
class B(A):
    c=20
    d=50
class C(A):
    e=67
    g=45

ob=C()
print(ob.a,ob.b,ob.e,ob.g)
ob1 = B()
print(ob1.a,ob1.b,ob1.c,ob1.d)
'''
#eg:-
'''
class Bank:
    loc="Hyd"
    name="SBI"
    def __init__(self):
        self.manager=input("Enter manager Name:")
        self.managerno=int(input("Enter manager no:"))
    def disp1(self):
        print(f"Bank name is {self.name}")
        print(f"and it is situated in {self.loc}")
        print(f"manager name is {self.manager}")
        print(f"His contact number is {self.managerno}")
class SavingAccount(Bank):
    def __init__(self):
        super().__init__()
        self.cname=input("Enter your customer name:")
        self.cmno=int(input("Enter customer mobile no:"))
    def disp2(self):
        super().disp1()
        print(f"Your name is {self.cname} and contact number {self.cmno}")
class CurrentAccount(Bank):
    def __init__(self):
        super().__init__()
        self.bname=input("Business Name:")
        self.bmno=int(input("Enter bnmo:"))
    def disp3(self):
        super().disp1()
        print(f"Business Name: {self.bname} and {self.bmno}")

ob1=CurrentAccount()
ob2=SavingAccount()

ob1.disp3()
print()

ob2.disp2()
'''
#PART 8: Hierarchical Inheritance – Constructor Chaining
#71. Create a parent class Animal with a constructor.
#Create child classes Dog and Cat, each with its own constructor.
#Demonstrate constructor execution.
'''
class Animal:
    def __init__(self):
        print("Animal Constructor")
class Dog(Animal):
    def __init__(self):
        super().__init__()
        print("Dog Constructor")
class Cat(Animal):
    def __init__(self):
        super().__init__()
        print("Cat Constructor")

ob = Dog()
print("=====================================")
o = Cat()
'''
#72. Create a parent class Person with a parameterized constructor.
#Create child classes Student and Teacher.
#Initialize parent properties using super().
'''
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
class Student(Person):
    def __init__(self,name,age,sname):
        super().__init__(name,age)
        self.sname=sname
class Teacher(Person):
    def __init__(self,name,age,tname):
        super().__init__(name,age)
        self.tname=tname
ob = Student("Alarjyoti",21,"LKJH")
ob1 = Teacher("Alarjyoti",21,"Dr Rajesh")
print(ob.name,ob1.name,ob.sname)
print(ob.age,ob1.age,ob1.tname)
'''
#73. Create a parent class Vehicle with a constructor accepting brand.
#Create child classes Car and Bike with their own constructors.
#74. Create a parent class Employee with employee ID. Create child classes Developer and Tester, each accepting their own additional information.
#75. Create a parent class Shape with a constructor accepting colour. Create child classes Circle and Rectangle with their own dimensions.

#76. Create a parent class BankAccount with account number.
#Create child classes SavingsAccount and CurrentAccount and initialize their additional properties.
'''
class BankAccount:
    def __init__(self,ano):
        self.ano=ano
    def disp(self):
        print(f"Bank Name is {self.ano}")
class SavingsAccount(BankAccount):
    def __init__(self,ano,bname):
        super().__init__(ano)
        self.bname=bname
    def disp1(self):
        super().disp()
        print(f"Bank Name is {self.bname}")
class CurrentAccount(BankAccount):
    def __init__(self,ano,abname):
        super().__init__(ano)
        self.abname=abname
    def disp2(self):
        super().disp()
        print(f"Another Bank name is {self.abname}")
ob1 = CurrentAccount("1234","HDFC")
ob2 = SavingsAccount("9876","SBI")

ob1.disp2()
ob2.disp1()
'''
#77. Create a parent class Device with a constructor accepting brand.
#Create child classes Laptop and Mobile and initialize their specifications.
'''
class Device:
    def __init__(self):
        self.brand=input("Enter brand Name:")
    def disp(self):
        print(f"Brand Name is {self.brand}")
class Laptop(Device):
    def __init__(self):
        super().__init__()
        self.lbrand=input("Enter Your Laptop brand:")
    def disp1(self):
        super().disp()
        print(f"Laptop Brand name is {self.lbrand}")
class Mobile(Device):
    def __init__(self):
        super().__init__()
        self.mbrand=input("Enter your mobile brand name:")
    def disp2(self):
        super().disp()
        print(f"MObile brand name is {self.mbrand}")

ob = Mobile()
ob1=Laptop()

ob.disp2()
ob1.disp1()
'''
#78. Create a parent class College with a constructor accepting college name.
#Create child classes EngineeringStudent and MedicalStudent.
'''
class College:
    def __init__(self):
        self.c_name=input("Enter College Name:")
    def disp1(self):
        print(f"College Name:{self.c_name}")
class EngineeringStudent(College):
    def __init__(self):
        super().__init__()
        self.s_name=input("Enter Student Name:")
    def disp2(self):
        super().disp1()
        print(f"Student Name is {self.s_name}")
class MedicalStudent(College):
    def __init__(self):
        super().__init__()
        self.m_name=input("Enter Medical Name:")
    def disp3(self):
        super().disp1()
        print(f"Medical Name is {self.m_name}")
ob = MedicalStudent()
ob1 = EngineeringStudent()

ob.disp3()
ob1.disp2()
'''
#79. Create a parent class Food with a constructor accepting food name.
#Create child classes Pizza and Burger with their prices.
#80. Create a parent class Company with a constructor accepting company name.
#Create child classes Manager and Developer with their respective designations.
######################################################################
#Q81. Hospital Management System
#Scenario: A hospital maintains common information about patients and doctors.
#Create the following classes:
#- Hospital: Initialize hospital name and location.
#- Patient(Hospital): Initialize patient name and disease.
#- Doctor(Hospital): Initialize doctor name and specialization.
#Requirements:
#1. Use hierarchical inheritance.
#2. Use super() for constructor chaining.
#3. Display all information using separate methods.
#Expected Output:
#--- Patient Details ---
#Hospital Name: Apollo Hospital
#Location: Hyderabad
#Patient Name: Rahul
#Disease: Fever
#--- Doctor Details ---
#Hospital Name: Apollo Hospital
#Location: Hyderabad
#Doctor Name: Amit
#Specialization: Cardiologist    
'''
class Hospital:
    def __init__(self):
        self.hname=input("Enter Hospital Name:")
        self.loc=input("Enter any location:")
    def disp(self):
        print(f"hospital name: {self.hname}")
        print(f"Loaction : {self.loc}")
class Patient(Hospital):
    def __init__(self):
        super().__init__()
        self.pname=input("Enter pattient name:")
        self.de=input("Enter Disease:")
    def disp1(self):
        super().disp()
        print(f"Pateint Name is {self.pname}")
        print(f"Disease: {self.de}")
class Doctor(Hospital):
    def __init__(self):
        super().__init__()
        self.d=input("Doctor Name:")
        self.spe=input("Enter Specialization:")
    def disp2(self):
        super().disp()
        print(f"Doctor Name {self.d}")
        print(f"Specialization: {self.spe}")
        print()
ob = Doctor()
ob1 = Patient()

ob.disp2()
ob1.disp1()
'''
#Q82. Employee Payroll Management
#Scenario: A company maintains employee details and calculates salaries for different employee types.
#Create classes:
#- Employee: Initialize employee ID and name.
#- PermanentEmployee(Employee): Initialize basic salary and bonus.
#- ContractEmployee(Employee): Initialize working hours and hourly rate.
#Requirements:
#1. Use hierarchical inheritance.
#2. Use super() for constructor chaining.
#3. Permanent employee salary = basic salary + bonus.
#4. Contract employee salary = working hours × hourly rate.
#Expected Output:
#--- Permanent Employee ---
#Employee ID: 101
#Name: Rahul
#Basic Salary: 30000
#Bonus: 5000
#Total Salary: 35000
#--- Contract Employee ---
#Employee ID: 102
#Name: Amit
#Working Hours: 160
#Hourly Rate: 200
#Total Salary: 32000
'''
class Employee:
    def __init__(self,empid,name):
        self.empid=empid
        self.name=name
    def disp(self):
        print(f"Employee ID : {self.empid}")
class PermanentEmployee(Employee):
    def __init__(self,empid,name,sal,bonus):
        super().__init__(empid,name)
        self.sal=sal
        self.bonus=bonus
    def disp1(self):
        super().disp()
        print(f"Salary : {self.sal}")
        print(f"bonus : {self.bonus}")
        print(f"Total Salary: {self.sal + self.bonus}")
class ContractEmployee(Employee):
    def __init__(self,empid,name,wh,hr):
        super().__init__(empid,name)
        self.wh=wh
        self.hr=hr
    def disp2(self):
        super().disp()
        print(f"Wroking Hour {self.wh}")
        print(f"Hours rate {self.hr}")
        print(f"Total Salary :{self.wh *self.hr}")
        print()

ob = PermanentEmployee(101,"Rahul",30000,5000)
ob1 = ContractEmployee(102,"Amit",160,200)

print("============Permanent Employee============")
ob.disp1()
print("============ContractEmployee==============")
ob1.disp2()
'''
#Q84. Online Shopping System
#Scenario: An online shopping application sells electronics and clothing.
#Create classes:
#- Product: Initialize product ID and product name.
#- Electronics(Product): Initialize warranty period and price.
#- Clothing(Product): Initialize size and price.
#Requirements:
#1. Use hierarchical inheritance.
#2. Use constructor chaining.
#3. Display product information.
#4. Apply a 10% discount on the original price.
#Expected Output:
#--- Electronics ---
#Product ID: 101
#Product Name: Laptop
#Warranty: 2 Years
#Original Price: 50000
#Discount: 5000
#Final Price: 45000
#--- Clothing ---
#Product ID: 102
#Product Name: T-Shirt
#Size: L
#Original Price: 1000
#Discount: 100
#Final Price: 900
'''
class Product:
    def __init__(self):
        self.pid=int(input("Enter Product id:"))
        self.pname=input("Enter product Name:")
    def disp(self):
        print(f"Product ID: {self.pid}")
        print(f"Product NAme: {self.pname}")
class Electronics(Product):
    def __init__(self):
        super().__init__()
        self.wp=input("Warrenty Period: ")
        self.price=int(input("Enter Price of Product:"))
    def disp1(self):
        super().disp()
        print(f"Warrenty :{self.wp}")
        print(f"Original Price: {self.price}")
        print(f"Discount : {self.price*(10/100)}")
        print(f"Final Price: {self.price - self.price*(10/100) }")
class Clothing(Product):
    def __init__(self):
        super().__init__()
        self.size=input("Enter size of cloth:")
        self.cprice=int(input("Enter Cloth price:"))
    def disp2(self):
        super().disp()
        print(f"Size:{self.size}")
        print(f"Cloth Price:{self.cprice}")
        print(f"Discount :{self.cprice*(10/100)}")
        print(f"Final Price: {self.cprice - self.cprice*(10/100)}")

ob1 = Electronics()
ob2 = Clothing()

print("============= Electronics =============")
ob1.disp1()
print("============= Clothing ================")
ob2.disp2()
'''
#Q85. Student Result Management System
#Scenario: A college manages engineering and medical students separately.
#Create classes:
#- Student: Initialize student name and roll number.
#- EngineeringStudent(Student): Initialize three subject marks.
#- MedicalStudent(Student): Initialize three subject marks.
#Requirements:
#1. Use hierarchical inheritance.
#2. Use super() for constructor chaining.
#3. Calculate total and percentage.
#4. Display Pass if all subjects have at least 40 marks; otherwise Fail.
#Expected Output:
#--- Engineering Student ---
#Name: Rahul
#Roll Number: 101
#Physics: 80
#Mathematics: 90
#Programming: 85
#Total Marks: 255
#Percentage: 85.0%
#Result: Pass
#--- Medical Student ---
#Name: Amit
#Roll Number: 102
#Biology: 35
#Chemistry: 70
#Physics: 80
#Total Marks: 185
#Percentage: 61.67%
#Result: Fail
'''
class Student:
    def __init__(self):
        self.sname=input("Enter Student name:")
        self.roll=int(input("Enter Roll number:"))
    def disp(self):
        print(f"Name:{self.sname}")
        print(f"Roll number:{self.roll}")
class EngineeringStudent(Student):
    def __init__(self):
        super().__init__()
        self.sub1=int(input("Enter subject 1 mark:"))
        self.sub2=int(input("Enter subject 2 mark:"))
        self.sub3=int(input("Enter subject 3 mark:"))
    def disp1(self):
        super().disp()
        total1=600
        total_mark1=self.sub1+self.sub2+self.sub3
        print(f"Physics: {self.sub1}")
        print(f"Mathematics: {self.sub2}")
        print(f"Programming: {self.sub3}")
        print(f"Total Marks: {total_mark1}")
        print(f"Percentage :{(total_mark1/total1)*100}")
        if self.sub1>40 and self.sub2>40 and self.sub3>40:
            print("Result:pass")
        else:
            print("Result:fail")
class MedicalStudent(Student):
    def __init__(self):
        super().__init__()
        self.sub11=int(input("Enter subject 1 mark:"))
        self.sub12=int(input("Enter subject 2 mark:"))
        self.sub13=int(input("Enter subject 3 mark:"))
    def disp2(self):
        super().disp()
        total2 = 600
        total_mark=self.sub11 + self.sub12 + self.sub13
        print(f"Biology: {self.sub11}")
        print(f"Chemistry : {self.sub12}")
        print(f"Physics: {self.sub13}")
        print(f"Total Marks: {total_mark}")
        print(f"Percentage:{(total_mark/total2)*100}")

        if self.sub11>40 and self.sub12>40 and self.sub13>40:
            print(f"Result:Pass")
        else:
            print(f"Result:Fail")
        
ob1 = EngineeringStudent()
ob2 = MedicalStudent()

print("========== EngineeringStudent")
ob1.disp1()
print("========== MedicalStudent")
ob2.disp2()
'''
#Q86. Banking Management System
#Scenario: A bank provides savings accounts and current accounts.

#Create classes:
#- Bank: Initialize bank name and branch.
#- SavingsAccount(Bank): Initialize account holder name, balance and interest rate.
#- CurrentAccount(Bank): Initialize account holder name, balance and overdraft limit.
#Requirements:
#1. Use hierarchical inheritance.
#2. Use super() for constructor chaining.
#3. Savings account should calculate 5% interest on balance.
#4. Current account should allow withdrawal up to its overdraft limit.
#5. Display updated account balance.
#Expected Output:
#--- Savings Account ---
#Bank Name: SBI
#Branch: Hyderabad
#Account Holder: Rahul
#Balance: 50000
#Interest Rate: 5%
#Interest Amount: 2500
#Updated Balance: 52500

#--- Current Account ---
#Bank Name: SBI
#Branch: Hyderabad
#Account Holder: Amit
#Balance: 20000
#Overdraft Limit: 10000
#Withdrawal Amount: 25000
#Remaining Balance: -5000
'''
class Bank:
    def __init__(self):
        self.bname=input("Enter Bank Name:")
        self.branch=input("Enter Branch Name:")
    def disp(self):
        print(f"Bank Name:{self.bname}")
        print(f"Branch:{self.branch}")
class SavingsAccount(Bank):
    def __init__(self):
        super().__init__()
        self.hname=input("Enter Holder Name:")
        self.bala=int(input("Enter Balance:"))
        self.ir=float(input("Enter interest rate:"))
    def disp1(self):
        super().disp()
        upd=self.bala*(5/100)
        print(f"Account Holder: {self.hname}")
        print(f"Balance: {self.bala}")
        print(f"Interest rate :{self.ir}%")
        print(f"Interest Amount : {upd}")
        print(f"Updated balance :{self.bala+upd}")
class CurrentAccount(Bank):
    def __init__(self):
        super().__init__()
        self.sname=input("Enter Holder Name:")
        self.bala1=int(input("Enter balance:"))
        self.ol=int(input("Enter over limit:"))
    def disp2(self):
        super().disp()
        print(f"Account Holder:{self.sname}")
        print(f"Balance:{self.bala1}")
        print(f"Overdraft Limit:{self.ol}")
        withdraw=int(input("Enter Withdrawal Amount:"))

        print(f"Withdrawal Amount:{withdraw}")
        if withdraw <= self.bala1 + self.ol:
            self.bala1 = self.bala1 - withdraw
            print("Remaining Balance:", self.bala1)
        else:
            print("Insufficient Balance: Overdraft Limit Exceeded")
        
    
ob1=SavingsAccount()
ob2 = CurrentAccount()

ob1.disp1()
ob2.disp2()

'''
#Q87. University Examination System
#Scenario: A university conducts examinations for undergraduate and postgraduate students.
#Create classes:
#- University: Initialize university name.
#- UGStudent(University): Initialize student name, semester and marks.
#- PGStudent(University): Initialize student name, semester and marks.
#Requirements:
#1. Use hierarchical inheritance.
#2. Use constructor chaining with super().
#3. Calculate total and percentage.
#4. Display the grade based on percentage:
#Percentage	Grade
#90 or above	A+
#80–89	A
#70–79	B
#60–69	C
#Below 60	D
#Expected Output:
#--- UG Student ---
#University: BPUT
#Student Name: Rahul
#Semester: 6
#Total Marks: 450
#Percentage: 90.0%
#Grade: A+
#--- PG Student ---
#University: BPUT
#Student Name: Amit
#Semester: 2
#Total Marks: 410
#Percentage: 82.0%
#Grade: A
'''
class University:
    def __init__(self):
        self.uname=input("Enter your name:")
    def disp(self):
        print(f"University:{self.uname}")
class UGStudent(University):
    def __init__(self):
        super().__init__()
        self.sname=input("Enter Student name:")
        self.sem=int(input("Semester :"))
        self.mark=int(input("Enter marks:"))
    def disp1(self):
        super().disp()
        print(f"Student Name:{self.sname}")
        print(f"Semester:{self.sem}")
        print(f"Total mark:{self.mark}")
        total=600
        p=(self.mark/total)*100
        print(f"Percentage:{p}")
        if p>=90:
            print("Grade :A+")
        elif 80<=p<90:
            print("Grade :A")
        elif 70<=p<80:
            print("Grade :B")
        elif 60<=p<70: 
            print("Grade :C")
        else:
            print("Grade :D")

class PGStudent(University):
    def __init__(self):
        super().__init__()
        self.sname=input("Enter Student name:")
        self.sem=int(input("Semester :"))
        self.mark=int(input("Enter marks:"))
    def disp2(self):
        super().disp()
        print(f"Student Name:{self.sname}")
        print(f"Semester:{self.sem}")
        print(f"Total mark:{self.mark}")
        total=600
        p=(self.mark/total)*100
        print(f"Percentage:{p}")
        if p>=90:
            print("Grade :A+")
        elif 80<=p>90:
            print("Grade :A")
        elif 70<=p<80:
            print("Grade :B")
        elif 60<=p<70: 
            print("Grade :C")
        else:
            print("Grade :D")
ob1 = UGStudent()
ob2 = PGStudent()

print("========UGStudent========")
ob1.disp1()
print("=========PGStudent========")
ob2.disp2()
'''
#Q88. Employee Attendance and Bonus System
#Scenario: A company calculates bonuses differently for managers and developers.
#Create classes:
#- Company: Initialize company name and location.
#- Manager(Company): Initialize manager name, salary and working days.
#- Developer(Company): Initialize developer name, salary and working days.
#Requirements:
#1. Use hierarchical inheritance.
#2. Use super() for constructor chaining.
#3. Manager receives a 20% bonus if working days are at least 25.
#4. Developer receives a 10% bonus if working days are at least 25.
#5. Otherwise, no bonus is provided.
#6. Calculate final salary.
#Expected Output:
#--- Manager Details ---
#Company: Infosys
#Location: Hyderabad
#Name: Rahul
#Salary: 50000
#Working Days: 26
#Bonus: 10000
#Final Salary: 60000
#--- Developer Details ---
#Company: Infosys
#Location: Hyderabad
#Name: Amit
#Salary: 40000
#Working Days: 24
#Bonus: 0
#Final Salary: 40000
'''
class Company:
    def __init__(self):
        self.cname=input("Enter company Name:")
        self.loc=input("Enter location:")
    def disp(self):
        print(f"Company Name:{self.cname}")
        print(f"Location: {self.loc}")
class Manager(Company):
    def __init__(self):
        super().__init__()
        self.mname=input("Enter Manager name:")
        self.sal=int(input("Enter Salary:"))
        self.wd=int(input("Working Days:"))
    def disp1(self):
        super().disp()
        print(f"Name : {self.mname}")
        print(f"Salary : {self.sal}")
        print(f"Working Days:{self.wd}")
        if self.wd >= 25:
            bonus = self.sal*(20/100)
        else:
            bonus=0
        
        print(f"Bonus:{bonus}")
        
        print(f"Final Salary:{self.sal + bonus}")

class Developer(Company):
    def __init__(self):
        super().__init__()
        self.dname=input("Enter Developer name:")
        self.sal1=int(input("Enter Salary:"))
        self.wd1=int(input("Working Days:"))
    def disp2(self):
        super().disp()
        print(f"Name : {self.dname}")
        print(f"Salary : {self.sal1}")
        print(f"Working Days:{self.wd1}")
        if self.wd1 >= 25:
            bonus1 = self.sal1*(20/100)
        else:
            bonus1=0
        print(f"Bonus:{bonus1}")
        print(f"Final Salary:{self.sal1 + bonus1}")

ob1 = Manager()
ob2 = Developer()

print("========== Manager Details===========")
ob1.disp1()
print("============Developer Details=============")
ob2.disp2()
'''
#Q89. Hotel Room Booking System
#Scenario: A hotel provides standard rooms and luxury rooms.
#Create classes:
#- Hotel: Initialize hotel name and location.
#- StandardRoom(Hotel): Initialize room number and price per day.
#- LuxuryRoom(Hotel): Initialize room number, price per day and additional service charges.
#Requirements:
#1. Use hierarchical inheritance.
#2. Use constructor chaining.
#4. Standard room has no additional charges.
#5. Luxury room includes additional service charges of ₹1,000 per day.
#Expected Output:
#--- Standard Room ---
#Hotel: Taj Hotel
#Location: Hyderabad
#Room Number: 101
#Price Per Day: 2000
#Number of Days: 3
#Total Bill: 6000
#--- Luxury Room ---
#Hotel: Taj Hotel
#Location: Hyderabad
#Room Number: 201
#Price Per Day: 5000
#Service Charges Per Day: 1000
#Number of Days: 3
#Total Bill: 18000

'''
class Hotel:
    def __init__(self):
        self.hname=input("Enter Hotel name:")
        self.loc=input("Enter Location:")
    def disp(self):
        print(f"Hotel:{self.hname}")
        print(f"Location:{self.loc}")
class StandardRoom(Hotel):
    def __init__(self):
        super().__init__()
        self.rno=int(input("Enter Romm no:"))
        self.price_p_d=int(input("Enter your Price:"))
        self.n_d=int(input("Enter Number of days:"))
    def disp1(self):
        super().disp()
        print("Stnadard ROOM")
        print(f"Room No:{self.rno}")
        print(f"Price Per Day:{self.price_p_d}")
        print(f"Number of days:{self.n_d}")
        print(f"Total bill:{self.n_d * self.price_p_d}")
        print()
class LuxuryRoom(Hotel):
    def __init__(self):
        super().__init__()
        self.rno1=int(input("Enter Romm no:"))
        self.price_p_d1=int(input("Enter your Price:"))
        self.n_d1=int(input("Enter Number of days:"))
        self.ser1=int(input("Enter services charge:"))
    def disp2(self):
        super().disp()
        print("Luxury ROOM")
        print(f"Room No:{self.rno1}")
        print(f"Price Per Day:{self.price_p_d1}")
        print(f"Service Charges Per Day:{self.ser1}")
        print(f"Number of days:{self.n_d1}")
        print(f"Total bill:{(self.n_d1 * self.price_p_d1)+self.ser1}")
        print()

ob1 = StandardRoom()
ob2 = LuxuryRoom()

ob1.disp1()
ob2.disp2()
'''
#Q90. E-Commerce Delivery Management System
#Scenario: An e-commerce company provides standard and express delivery services.
#Create classes:
#- Delivery: Initialize order ID and customer name.
#- StandardDelivery(Delivery): Initialize delivery days and delivery charge.
#- ExpressDelivery(Delivery): Initialize delivery hours and delivery charge.
#Requirements:
#1. Use hierarchical inheritance.
#2. Use super() for constructor chaining.
#3. Display delivery details.
#4. Calculate the final amount = product price + delivery charge.
#5. If product price is above ₹5,000, provide free standard delivery.
#6. Express delivery should always charge the delivery fee.
#Expected Output:
#--- Standard Delivery ---
#Order ID: 101
#Customer Name: Rahul
#Product Price: 8000
#Delivery Days: 5
#Delivery Charge: 0
#Final Amount: 8000
#--- Express Delivery ---
#Order ID: 102
#Customer Name: Amit
#Product Price: 8000
#Delivery Hours: 24
#Delivery Charge: 500
#inal Amount: 8500
'''
class Delivery:
    def __init__(self):
        self.oid=int(input("Enter Order id:-"))
        self.cname=input("Enter Customer Name:-")
        self.price=int(input("Enter Product price:-"))
    def disp(self):
        print(f"Order ID:{self.oid}")
        print(f"Customer Name:{self.cname}")
class StandardDelivery(Delivery):
    def __init__(self):
        super().__init__()
        self.dd=input("Enter Delivery date:")
        self.dc=int(input("Enter Delivery charge:"))
    def disp1(self):
        super().disp()
        print(f'Delivery days:{self.dd}')
        print(f"Delivery Charge:{self.dc}")
        print(f"Final Amount:{self.price+self.dc}")
class ExpressDelivery(Delivery):
    def __init__(self):
        super().__init__()
        self.dh=input("Enter delivery hours:")
        self.dc1=int(input("Enter delivery charge:"))
    def disp2(self):
        super().disp()
        print(f"Delivery Hours:{self.dh}")
        print(f"Delivery Charg:{self.dc1}")
        print(f"Final Amount:{self.price+self.dc1}")


ob1=StandardDelivery()
ob2=ExpressDelivery()

print("===========StandardDelivery===========")
ob1.disp1()
print("============ExpressDelivery============")
ob2.disp2()
'''

            


























        






