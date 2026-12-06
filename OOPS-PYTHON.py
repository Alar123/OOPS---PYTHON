################ OOPS #####################
'''
class =  Blueprint of a object
object = instance of a class

class=collection of similar types of objects
object=Anything present in the world

eg:-
className:- Chair
ObjectName:- cream_Color_Chair
Behavior:- sit,place an item
Atttribute:- Color,dimensions

Syntax:-
========
class className:
      #Attribute
      #Behavior
'''
'''
class Python:
      topic='OOPS'
      date_started='26/10/2026'

ob=Python()
print(ob.topic)
print(Python.topic)
print(Python.date_started)
print(id(Python))
print(dir(Python))
'''
#Create a class called Mammal, with minimum 2 properties and 3 objects
#and display all the properties wrt objects
'''
class Mammal:
    leg=2
    eyes=2
Human=Mammal()
animal=Mammal()
whale=Mammal()

print(Human.leg,Human.eyes)
print(animal.leg,animal.eyes)
print(whale.leg,whale.eyes)
'''
# 1. To add for class
'''
class Python:
    topic='OOPS'
    date_started='26/10/2026'

ob=Python()
Python.timing='9 to 11'
print(Python.timing)
print(Python.topic)
print(Python.date_started)
'''
#2. To add for specific object
'''
class Python:
    topic='OOPS'
    date_started='26/10/2026'

ob=Python()
ob.timing='9 to 11'
print(ob.timing)
'''
# Modification of the values
#1.modification of Generic value(class.Attribute=new_value)
'''
class Python:
    topic="OOPS"
    date_started='26/12/2022'
ob=Python()
Python.topic="Adv Python"
print(Python.topic)
print(ob.topic)
'''
#2.modification of specific value
'''
class Python:
    topic="Adv Python"
    date_started='26/12/2026'

ob=Python()
ob.topic="Core Python"
print(ob.topic)
print(Python.topic)
'''
#
'''
__dict__ --->Elements which are stored
dir---> all the elements

constructor / Initializor
--> It is used for initializing the object (starting the object)
__init__ --> initializor

->It is a sepcial method which is used for initializing the object.
method = Function inside the class.
'''
#Types of constructor
#====================
#1)Default constructor
#The constructor which is defined by giving pre-defined value.
#eg->
'''
class NareshIT:
    def __init__(self):
        print("Student must appear for counselling")
ob=NareshIT()
'''
#self:- It is used for storing the temporary values assigned for a object.
#2)User-defined constructor
'''
The constructor defined by where the values are provided by the user through input statment.

a) parameterized constructor
b) Non-parameterized constructor

a) parameterized constructor
> The costructor which are defined along with the parameters(variables).
'''
#eg:-
'''
class NareshIT:
    def __init__(self,course,duration,location):
        self.course=course
        self.duration=duration
        self.location=location
#a=input("Enter any course:")
#b=input("Enter the duration of course:")
#c=input("Enter the location:")
ob1=NareshIT(input(),input(),input())
print(ob1.course,ob1.duration,ob1.location)
'''
#Non-parameterized constructor
'''
> The constructor which will take user-input without the help of parameters.
'''
#eg:-
'''
class NareshIT:
    def __init__(self):
        self.course=input("Enter any course:")
        self.duration=input("Enter the duration of course:")
        self.location=input("Enter the loaction:")

ob1=NareshIT()
print(ob1.course,ob1.duration,ob1.location)
'''
############  METHOD - Fucntion present inside the class #####33
'''
There are 3 Types:-
a) Object Method / Instance Method
b) Class Method / Generic Method
c) Static Method / Constant Method
'''
#a) Object Method / Instance Method
'''
A method which helps to display or modify the elements(attribute)
present for a specific object.

syntax:-
========
ClassName.MethodName(ObjectName,Values)
                (OR)
ObjectName.MethodName(Values)
'''
#eg:-
'''
class NareshIT:
    owner="Naresh Sir"
    location="Ameerpet"

    def __init__(self):
        self.topic=input("Enter any topics:")
    def disp(self):
        print(self.topic)
    def ch_topic(self,new):
        self.topic=new

ob1=NareshIT()
ob1.disp()
ob1.ch_topic('Adv Python')
ob1.disp()
'''
#eg-
'''
class SBI:
    branch="Ameerpet"
    manager="Vinayak"
    def __init__(self,name,acno,mobile,email):
        self.name=name
        self.acno=acno
        self.mobile=mobile
        self.email=email
    def disp(self):
        print(self.email)
    def ch_email(self,new):
        self.email=new

name=input("Enter customer name:-")
acno=int(input("Enter acc. no.:-"))
mobile=int(input("Enter mobile number:-"))
email=input("Enter email:-")
ob1=SBI(name,acno,mobile,email)
ob1.ch_email("alar@123")
ob1.disp()


object method
============================================
- This method which is used to access and displaying the members of a object.
- self is a parameter which is used to store temporary value.
- This method can access directly

class method
============================================
- This method which is used to access and displaying the members of a class.
- cls is a parameter which is used to store temporary value.
- This method cannot be accessed directly , hence we have to add a decorator.

Syntax - className.MethodName(Values)
'''
#eg:-
'''
class NareshIT:
    owner="Naresh Sir"
    location="Ameerpet"
    
    def __init__(self):
        self.topic=input("Enter any topics:")
    def disp(self):
        print(self.location)
    @classmethod
    def ch_location(cls,new):
        cls.location=new

ob1=NareshIT()
ob1.disp()
ob1.ch_location("Bhubaneswar")
ob1.disp()
'''
#eg:-
'''
class Numbers:
    def natural_numbers():
        for i in range(1,11):
            print(i)
    def natural_number(self):
        for i in range(1,11):
            print(i)
ob = Numbers()
Numbers.natural_numbers()
ob.natural_number()
'''
#Static Method / Constant Method
'''
- The method which is completely constatnt during the project.
- It is independent of class and object members, hence no arguments are used.
'''
#eg:-
'''
class Exam:
    sub="Python"
    timing="2 to 5"
    @staticmethod
    def check_result(name,marks):
        if marks >= 35:
            print(f"passed the exam.")
        else:
            print(f"failed the exam.")

std1 = Exam()
std1.check_result(input("Enter name:-"),int(input("Enter the marks:-")))
'''
#eg:-
'''
class NareshIT:
    loc="Ameerpet"
    def __init__(self):
        self.course=input("Enter any course:")
        self.fees=int(input("Enter fees of respective course:"))
    def details(self):
        print(f"course is {self.course} and fees is {self.fees}",end=' ')
        print(f"Location for your classes is {self.loc}")
    def ch_fees(self,new):
        self.fees=new
    @classmethod
    def ch_loc(cls,new):
        cls.loc=new
    @staticmethod
    def common_sub():
        print("Common subject is Aptitude")

ob1=NareshIT()

ob1.details()
ob1.ch_fees(20000)
NareshIT.ch_loc("JNTU")
ob1.details()
'''
# Create a class called FourWheeler, where it has 3 generic properties and a constructor which has 2 specific properties.
#Create all the methods like display, update and create atleast 2 static method for a given class.
'''
class FourWheeler:
    fuel_type="Diseal"
    vehicle_type="EV"
    number_of_wheels=4
    def __init__(self):
        self.brand=input("Name of the brand:")
        self.model=input("Name of the model:")
    def display(self):
        print(f"The name of my car is {self.brand} and company {self.model}",end=' ')
        print(f"The fuel type is {self.fuel_type} , vehicle type is {self.vehicle_type} and number of wheel {self.number_of_wheels}")
    def update1(self,new):
        self.brand=new
    def update2(self,new):
        self.model=new
    @staticmethod
    def vehicle_info():
        print("These vehicle's top speed is 120km/h")
    @staticmethod
    def safety_info():
        
        print("These vehicles have 4 air bags")

ob1 = FourWheeler()

ob1.display()
ob1.update1(input("Name of the brand:"))
ob1.update2(input("Name of the model:"))
ob1.vehicle_info()
ob1.safety_info()
ob1.display()
ob1.vehicle_info()
ob1.safety_info()        
'''
#Level 1: Class and Object
#Q1. Student Management System
#You are developing a student management system.

#Create a class Student with the following requirements:
#- Create two objects: s1 and s2.
#- Store student name, roll number and marks.
#- Display the details of both students.
#Expected output:
#Student Name: Rahul
#Roll Number: 101
#Marks: 85

#Student Name: Priya
#Roll Number: 102
#Marks: 92
'''
class Student:
    def __init__(self):
        self.name=input("Enter name of students:-")
        self.roll_num=int(input("Enter roll number:-"))
        self.mark=int(input("Enter the mark of each student:-"))
s1=Student()
s2=Student()

print("Student Name: ",s1.name)
print("Roll Number: ",s1.roll_num)
print("Marks: ",s1.mark)

print("Student Name: ",s2.name)
print("Roll Number: ",s2.roll_num)
print("Marks: ",s2.mark)
'''
#Q2. Employee Management

#A company has multiple employees.
#Create a class Employee with:
#- A class variable company = "TCS".
#- Create three employee objects.
#- Each employee should have a different name and salary.
#- Display the employee name, salary and company name.
#Question: If you change the company name using the class, will it affect all objects?
'''
class Employees:
    company="TCS"
    def __init__(self):
        self.name=input("Enter any name:")
        self.salary=int(input("Enter salaries of each employee:"))
        self.company=input("Enter company name:")

ob1=Employees()
ob2=Employees()
ob3=Employees()

print(ob1.name,ob1.salary,ob1.company)
print(ob2.name,ob1.salary,ob2.company)
print(ob3.name,ob1.salary,ob3.company)
'''
#Level 2: Constructor (_init_)
#Q3. Bank Account System
#You are developing a banking application.
#Create a class BankAccount.
#Requirements:
#- Use a parameterized constructor.
#- Initialize account holder name, account number and balance.
#- Create two different bank account objects.
#- Display account details.
#Expected output:
#Account Holder: Rahul
#Account Number: 12345
#Balance: 50000
#Account Holder: Priya
#Account Number: 67890
#Balance: 75000
'''
class BankAccount:
    def __init__(self,h_name,a_num,balance):
        self.h_name=h_name
        self.a_num=a_num
        self.balance=balance


a=input("Enter a holder name:")
b=int(input("Enter account number:"))
c=int(input("Enter balance:"))


e=input("Enter a holder name:")
f=int(input("Enter account number:"))
g=int(input("Enter balance:"))


ob1=BankAccount(a,b,c)
ob2=BankAccount(e,f,g)

print(f"Balance :{ob1.h_name}")
print(f"Balance :{ob1.a_num}")
print(f"Balance :{ob1.balance}")

print(f"Balance :{ob2.h_name}")
print(f"Balance :{ob2.a_num}")
print(f"Balance :{ob2.balance}")
'''
#Q4. Mobile Shop
#A mobile shop maintains mobile details.
#Create a class Mobile with:
#- Brand
#- Model
#- Price
#Requirements:
#1. Use a constructor to initialize these values.
#2. Create three mobile objects.
#3. Create an instance method display() to display mobile details.
#4. Create an instance method discount() that reduces the price by 10%.
#Question: Why do we use self.price instead of just price?
'''
class Mobile:
    def __init__(self):
        self.brand=input("Enter Brand name:")
        self.model=input("Enter model name:")
        self.price=int(input("Enter prices:"))

    def display(self):
        print(f"Brand is {self.brand} , model is {self.model} and Price is {self.price}")
    def discount(self):
        d=self.price*(10/100)
        dis=self.price - d
        print(f"The total discount is {dis}")

ob1 = Mobile()
ob1.display()
ob1.discount()
'''
#Q5. ATM Machine
#Create a class ATM.
#Requirements:
#- Constructor initializes account holder name and balance.
#- Create an instance method deposit(amount).
##- Create an instance method withdraw(amount).
#- Create an instance method check_balance().
#- Deposit should increase the balance.
#- Withdrawal should decrease the balance.
#- If withdrawal amount is greater than the balance, display "Insufficient Balance".
#Example:
#a1 = ATM("Rahul", 5000)a1.deposit(2000)a1.withdraw(1000)a1.check_balance(
#Expected output:
#Deposited: 2000
#Withdrawn: 1000
#Available Balance: 6000

'''
class ATM:
    def __init__(self):
        self.name=input("Enter name:")
        self.balance=int(input("Enter balance:"))
      
    def deposite(self):
        amount=int(input("Enter amount for deposite:"))
        self.balance=self.balance+amount
        print(f"Deposited: {amount}")
    def withdraw(self):
        amount=int(input("Enter amount for withdraw:"))
        if self.balance < amount:
            print("Insufficeint Balance")
        else:
            self.balance=self.balance-amount
            print(f"Withdrawn :{amount}")
    def check_balance(self):
        print(f"Available Balance:{self.balance}")

ob1=ATM()
ob1.deposite()
ob1.withdraw()
ob1.check_balance()
'''
#Q6. Shopping Cart
#An online shopping application maintains product information.
#Create a class Product.
#Requirements:
#- Constructor initializes product name, price and quantity.
#- Create an instance method calculate_total() that calculates price × quantity.
#- Create an instance method update_quantity() that modifies the quantity.
#- Create an instance method display().
#Example:
#p1 = Product("Laptop", 50000, 2)
#Expected output:
#Product: Laptop
#Price: 50000
#Quantity: 2
#Total: 100000
'''
class Product:
    def __init__(self,name,price,quantity):
        
        self.name=name
        self.price=price
        self.quantity=quantity
    def display(self):
        print(f"Product :{self.name}")
        print(f"Price :{self.price}")
        print(f"Quantity :{self.quantity}")
        
    def update_quantity(self,new):
        self.quantity=new
        print(f"Changed Quantity:{self.quantity}")
    def calculate_total(self):
        total=self.price*self.quantity
        print(f"Total :{total}")
    
ob1 = Product("Laptop", 50000, 2)
ob1.display()
ob1.update_quantity(int(input("ENter changed quantity")))
ob1.calculate_total()
'''
#Level 4: Class Method (@classmethod)
#Q7. College Management System
#A college has many students, and all students belong to the same college.
#Create a class Student.
##Requirements:
##- Class variable: college = "ABIT".
#- Constructor accepts student name and roll number.
#- Create an instance method display() to display student details.
#- Create a class method change_college() to modify the college name.
#Example:
##s1 = Student("Rahul", 101)s2 = Student("Priya", 102)Student.change_college("IIT")s1.display()s2.display(
#Expected output:
#Rahul 101 IIT
#Priya 102 IIT
#Interview question: Why do we use cls in a class method instead of self?
'''
class Student:
    college = "ABIT"
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    def display(self):
        print(self.name,self.roll,self.college)
    @classmethod
    def change_college(self,new):
        self.college=new

ob1 = Student("Rahul",101)
ob2 = Student("Priya",102)
Student.change_college("IIT")
ob1.display()
ob2.display()
'''
#Q8. Employee Salary Management
#A company wants to increase the salary of all employees.
#Create a class Employee.
#Requirements:
#- Class variable company = "Infosys".
#- Class variable increment = 10.
#- Constructor initializes employee name and salary.
#- Instance method display() displays employee details.
#- Class method change_increment() modifies the increment percentage.
#Example:
#e1 = Employee("Rahul", 30000)e2 = Employee("Priya", 40000)Employee.change_increment(20)
#Your task: Display the updated salary of both employees.
'''
class Employee:
    com="Infosys"
    inc=10
    def __init__(self,name,salary):
        
        self.name=name
        self.salary=salary

    def display(self):
        newSalary=self.salary+((self.salary*self.inc)/100)
        print(self.name,self.com,newSalary)
    @classmethod
    def change_increment(cls,new):
        cls.inc=new

ob1=Employee("Rahul",30000)

Employee.change_increment(20)

ob1.display()
'''
#Level 5: Constructor + Instance Method + Class Method
#Q9. Movie Ticket Booking System
#You are developing a movie ticket booking application.
#Create a class Movie.
#Requirements:
#- Class variable theatre = "PVR".
#- Constructor accepts movie name, ticket price and number of tickets.
#- Instance method calculate_bill() calculates the total ticket price.
#- Instance method display() displays movie details.
#- Class method change_theatre() changes the theatre name.
#Example:
#m1 = Movie("Avatar", 250, 3)m2 = Movie("Avengers", 300, 2)Movie.change_theatre("INOX")m1.display()m2.display()
#Expected output:
#Movie: Avatar
#Theatre: INOX
#Total Bill: 750

#Movie: Avengers
#Theatre: INOX
#Total Bill: 600
'''
class Movie:
    theatre="PVR"
    def __init__(self,M_name,tk_price,num_tk):
        
        self.M_name=M_name
        self.tk_price=tk_price
        self.num_tk=num_tk

    def calculate_bill(self):
        total=self.tk_price*self.num_tk
        return total

    def display(self):
        print(f"Movie: {self.M_name}")
        print(f"Theatre: {self.theatre}")
        print(f"Total bill: {self.calculate_bill()}")
    @classmethod   
    def change_theatre(cls,new):
        cls.theatre=new

ob1=Movie("Avatar", 250, 3)
Movie.change_theatre("INOX")
ob1.display()
'''
#Q10. Library Management System
#Create a class Library.
#Requirements:
#- Class variable library_name = "Central Library".
#- Constructor accepts book name, author and availability.
#- Instance method borrow_book() changes availability to "Borrowed".
#- Instance method return_book() changes availability to "Available".
#- Class method change_library_name() changes the library name.
#- Instance method display() displays all details.
'''
class Library:
    li_name="Central Library"

    def __init__(self,b_name,b_author,availibility):

        self.b_name=b_name
        self.b_author=b_author
        self.availibility=availibility

    def borrow_book(self):
        self.availibility="Borrowed"
    def return_book(self):
        self.availibility="Available"
    @classmethod
    def change_library_name(cls,new):
        cls.li_name=new
    def display(self):
        print(f"Book Name: {self.b_name}")
        print(f"Author: {self.b_author}")
        print(f"Library Name: {self.li_name}")
        print(f"Availibility: {self.availibility}")

ob1 = Library("Python Programming","Guido Van Rossun","Available")
ob2 = Library("Java Programming","James Gosling","Available")
#ob1.borrow_book()
Library.change_library_name("City Library")
#ob1.display()
ob2.display()
'''
#Level 6: Interview Challenge
#Q11. Student Registration System
#Create a class Student with the following requirements:
#1. Class variable college_name = "ABIT".
#2. Class variable total_students = 0.
#3. Constructor accepts name, roll number and marks.
#4. Every time an object is created, increase total_students by 1.
#5. Instance method display() displays individual student details.
#6. Class method get_total_students() displays the total number of students.
#7. Class method change_college() modifies the college name.
#Example:
#s1 = Student("Rahul", 101, 85)s2 = Student("Priya", 102, 90)s3 = Student("Amit", 103, 78)Student.get_total_students()Student.change_college("IIT")s1.display()s2.display()s3.display()
#Expected total:
#Total Students: 3
'''
class Student:
    c_name="ABIT"
    total_Students=0
    def __init__(self,name,roll,mark):
        self.name=name
        self.roll=roll
        self.mark=mark

        Student.total_Students+=1

    def display(self):
        print(f"Student Name: {self.name}")
        print(f"Student roll_no: {self.roll}")
        print(f"Student mark: {self.mark}")
        print(f"College name: {self.c_name}")
        print()
    @classmethod
    def get_total_students(cls):
        print(f"Total Students :{cls.total_Students}")
    @classmethod
    def change_college(cls,new):
        cls.c_name=new

ob1=Student("Alarjyoti",21,86)
ob2=Student("Shbham",20,95)
ob3=Student("Smarak",23,88)

Student.change_college("GIFT")
Student.get_total_students()
ob1.display()
ob2.display()
ob3.display()
'''
#Q2. Car Rental System
#Create a class Car.
#Requirements:
##- Class variable: company = "ABC Rentals".
#- Constructor accepts car name, registration number and rent per day.
#- Instance method calculate_rent(days) calculates total rent.
#- Instance method display() displays car details.
#Example:
#c1 = Car("BMW", "OD02AB1234", 5000)c1.calculate_rent(3)
#Expected rent: 15000
#Company: ABC Rentals
#Car Name: BMW
#Registration Number: OD02AB1234
#Rent Per Day: 5000
#Total Rent: 15000
'''
class Car:
    company="ABC Rentals"
    def __init__(self,name,regi,rent_p_day):
        self.name=name
        self.regi=regi
        self.rent_p_day=rent_p_day
    def calculate_rent(self,days):
        total=self.rent_p_day*days
        return total
    def display(self,days):
        print(f"Company: {self.company}")
        print(f"Car Name: {self.name}")
        print(f"Registration Number: {self.regi}")
        print(f"Rent Per Day: {self.rent_p_day}")
        print(f"Total Rent: {self.calculate_rent(days)}")

ob1= Car("BMW", "OD02AB1234", 5000)
ob1.calculate_rent(3)
ob1.display(3)
'''
#OR
'''
class Car:
    company="ABC Rentals"
    def __init__(self,name,regi,rent_p_day,days):
        self.name=name
        self.regi=regi
        self.rent_p_day=rent_p_day
        self.days=days
    def calculate_rent(self):
        total=self.rent_p_day*self.days
        return total
    def display(self):
        print(f"Company: {self.company}")
        print(f"Car Name: {self.name}")
        print(f"Registration Number: {self.regi}")
        print(f"Rent Per Day: {self.rent_p_day}")
        print(f"Total Rent: {self.calculate_rent()}")

ob1= Car("BMW", "OD02AB1234", 5000,3)
ob1.calculate_rent()
ob1.display()  
'''
#Level 2 – Instance Methods and Constructors
#Q3. Bank Account Management
#Create a class BankAccount.
#Requirements:
#- Constructor accepts account holder, account number and balance.
#- Instance method deposit(amount).
#- Instance method withdraw(amount).
#- Instance method check_balance().
#- Prevent withdrawal if the balance is insufficient.
#Additional condition: Don't allow negative deposit amounts.
#Deposit Successful
#Withdrawal Successful
#Balance: 9000
'''
class BankAccount:
    def __init__(self,ahname,ac_num,bala):
        self.ahname=ahname
        self.ac_num=ac_num
        self.bala=bala
        
    def deposite(self,amount):
        self.bala=self.bala+amount
        print(f"Total Deposited balance: {amount}")
    def withdraw(self,amount):
        if self.bala < amount:
            print("Insufficient balance")
        else:
            self.bala=self.bala-amount
            print(f"Withdraw balance:{amount}")
    def check_balance(self):
        print(f"Total Balance: {self.bala}")

ob1 = BankAccount("Alarjyoti",12345,1000)
ob1.deposite(2000)
ob1.check_balance()
ob1.withdraw(500)
ob1.check_balance()
'''
#Q4. Employee Attendance System
#Create a class Employee.
#Requirements:
#- Constructor accepts employee name and employee ID.
#- Initialize working_days = 0 for every employee.
#- Instance method mark_attendance() increases working days by 1.
#- Instance method display() displays employee details and total working days.
#Create two employees and mark attendance separately.
#Employee Name: Rahul
#Employee ID: 101
#Working Days: 2
#Employee Name: Priya
#Employee ID: 102
#Working Days: 1
'''
class Employee:
    def __init__(self,ename,emp_id):
        self.ename=ename
        self.emp_id=emp_id
        self.work_days=0

    def mark_attendance(self):
        self.work_days+=1

    def display(self):
        print(f"Employee Name: {self.ename}")
        print(f"Employee Id: {self.emp_id}")
        print(f"Working Days: {self.work_days}")

ob1 = Employee("Rahul",101)
ob2 = Employee("Priya",102)
ob1.mark_attendance()
ob1.display()
ob2.mark_attendance()
ob2.display()
'''
#Level 3 – Class Variables and Class Methods
#Q5. Company Employee Counter
#Create a class Employee.
#Requirements:
#- Class variable company_name = "Infosys".
#- Class variable total_employees = 0.
#- Constructor accepts employee name and salary.
#- Every time an employee object is created, increase the employee count.
#- Create a class method change_company() to change the company name.
#- Create a class method get_total_employees() to display the total employees.
#- Create an instance method display().
#Company: Infosys
#Name: Rahul
#Salary: 30000
#Company: Infosys
#Name: Priya
#Salary: 40000
#Company: TCS
#Name: Rahul
#Salary: 30000
#Total Employees: 2
'''
class Employee:
    c_name="Infosys"
    t_emp=0

    def __init__(self,e_name,e_sal):
        self.e_name=e_name
        self.e_sal=e_sal

        Employee.t_emp+=1
    @classmethod
    def change_company(cls,new):
        cls.c_name=new
    @classmethod
    def get_total_employees(cls):
        print(f"Total Employees: {cls.t_emp}")
        print()
    def display(self):
        print(f"Compnay: {self.c_name}")
        print(f"Name: {self.e_name}")
        print(f"Salary: {self.e_sal}")
        print()

ob1 = Employee("Rahul",10000)
ob2 = Employee("Priya",20000)

Employee.change_company("TCS")
ob1.display()
ob2.display()


ob1.display()
Employee.get_total_employees()        
'''
#Q6. Online Shopping System
#Create a class Shopping.
#Requirements:
#- Class variable platform = "Amazon".
#- Class variable delivery_charge = 50.
#- Constructor accepts product name, price and quantity.
#- Instance method calculate_bill() calculates the total bill including delivery charge.
#- Class method change_delivery_charge() changes delivery charges.
#- Class method change_platform() changes the platform name.
#- Instance method display() displays product details.
'''
Platform: Amazon
Product Name: Laptop
Price: 50000
Quantity: 2
Delivery Charge: 50
Total Bill: 100050
-------------------
Platform: Amazon
Product Name: Mobile
Price: 20000
Quantity: 1
Delivery Charge: 50
Total Bill: 20050

After Changing Class Variables:
Platform: Flipkart
Product Name: Laptop
Price: 50000
Quantity: 2
Delivery Charge: 100
Total Bill: 100100
'''
'''
class Shoping:
    plat="Amazon"
    del_charge= 50

    def __init__(self,p_name,price,quantity):
        self.p_name=p_name
        self.price=price
        self.quantity=quantity

    def calculate_bill(self):
        total=(self.price*self.quantity)+self.del_charge
        return total
    @classmethod
    def change_delivery_charge(cls,new):
        cls.del_charge=new
    @classmethod
    def change_platform(cls,new):
        cls.plat=new

    def display(self):
        print(f"Platform : {self.plat}")
        print(f"Product Name :{self.p_name}")
        print(f"Price :{self.price}")
        print(f"Quantity :{self.quantity}")
        print(f"Delivery Charge :{self.del_charge}")
        print(f"Total Bill :{self.calculate_bill()}")


        
ob1 = Shoping("Refrigeretor",35000,5)

Shoping.change_delivery_charge(10)
Shoping.change_platform("Flipkart")

ob1.display()
'''
#7. University Admission System
#Create a class University.
#Requirements:
##- Class variable university_name = "BPUT".
#- Class variable total_admissions = 0.
#- Constructor accepts student name, course and admission fee.
##- Every new admission increases the total admission count.
#- Instance method display() displays student details.
#- Instance method update_course() changes the student's course.
#- Class method change_university() changes the university name.
#- Class method get_total_admissions() displays total admissions.
'''
University Name: BPUT

Student Name: Rahul
Course: Computer Science
Admission Fee: 50000

Student Name: Amit
Course: Mechanical
Admission Fee: 45000

Total Admissions: 2

After Updating Course:
Student Name: Rahul
Course: Data Science
Admission Fee: 50000

After Changing University:
University Name: ABC University

Total Admissions: 2
'''
'''
class University:
    
    university_name = "BPUT"
    total_admissions = 0

    def __init__(self,s_name,course,fee):
        self.s_name=s_name
        self.course=course
        self.fee=fee
        University.total_admissions+=1

    def display(self):
        print(f"University Name: {self.university_name}")
        print(f"Student Name: {self.s_name}")
        print(f"course: {self.course}")
        print(f"Admission Fee: {self.fee}")
        print()

    def update_course(self,new):
        self.course=new
    @classmethod
    def change_university(cls,new):
        cls.university_name=new
    @classmethod
    def get_total_admissions(cls):
        print(f"Total Admissions: {cls.total_admissions}")
        print()

ob1 = University("Rahul","Java",12000)
ob2 = University("Priya","DATA SCIENCE",5000)
ob1.display()
ob2.display()
ob1.update_course("Data Science")
ob2.update_course("PYTHON")
University.change_university("UTKAL UNIVERSITY")
University.get_total_admissions()

ob1.display()
ob2.display()
'''
#Q8. ATM Management System
#Create a class ATM.
#Requirements:
#- Class variable bank_name = "SBI".
#- Class variable total_transactions = 0.
#- Constructor accepts account holder and initial balance.
#- Instance method deposit(amount).
#- Instance method withdraw(amount).
#- Instance method check_balance().
#- Every successful deposit or withdrawal increases total transactions by 1.
#- Class method get_total_transactions().
#- Class method change_bank_name().
#Important: Failed transactions must not increase the transaction count.
'''
Bank Name: SBI
Account Holder: Rahul
Initial Balance: 10000

Deposit Amount: 2000
Deposit Successful!

Current Balance: 12000

Withdrawal Amount: 3000
Withdrawal Successful!

Current Balance: 9000

Withdrawal Amount: 15000
Insufficient Balance!

Current Balance: 9000

Total Transactions: 2

After Changing Bank Name:
Bank Name: HDFC

Total Transactions: 2
'''
'''
class ATM:
    bank_name = "SBI"
    total_transactions = 0
    def __init__(self,a_h_name,in_balance):
        self.a_h_name=a_h_name
        self.in_balance=in_balance
    def deposit(self,amount):
        self.in_balance=self.in_balance+amount
        ATM.total_transactions+=1
        print(f"Deposited Amount:{amount} ")
        
    def withdraw(self,amount):
        if self.in_balance < amount:
            print(f"Insufficient Balanced")
            
        else:
            self.in_balance=self.in_balance-amount
            ATM.total_transactions+=1
            print(f"Withdraw :{amount}")
            print()
    def display(self):
        print(f"Bank Name:{self.bank_name}")
        print(f"Account Holder: {self.a_h_name}")
        print(f"Initial Balance:{self.in_balance}")
        print()

    def check_balance(self):
        print(f"Current Balance: {self.in_balance}")
        print()
        
    @classmethod
    def et_total_transactions(cls):
        print(f"Total transaction:{cls.total_transactions}")
        print()
    @classmethod
    def change_bank_name(cls,new):
        cls.bank_name=new

ob1 = ATM("Rahul",1000)
ob2 = ATM("Priya",2000)
print("Before Transaction")
print()

ob1.display()
ob2.display()

print("Deposited Amount")
print()
ob1.deposit(2000)
ob2.deposit(3000)

print("Withdrawn Amount")
print()
ob1.withdraw(500)
ob2.withdraw(1000)

print("Current Balance")
print()
ob1.check_balance()
ob2.check_balance()

ATM.change_bank_name("HDFC")
ATM.et_total_transactions()

print("After Transaction")
ob1.display()
ob2.display()
'''
#9. Hotel Room Booking System
#Hard
#Create a class Hotel.
#Requirements:
#1. Class variable hotel_name = "Grand Palace".
#2. Class variable total_rooms = 20.
#3. Class variable booked_rooms = 0.
#4. Constructor accepts customer name, room number and number of days.
#5. Instance method calculate_bill() calculates the bill (₹2000 per day).
#6. Instance method cancel_booking() cancels the booking.
#7. Class method change_hotel_name() changes the hotel name.
#8. Class method available_rooms() displays available rooms.
#9. Don't allow booking if no rooms are available.
#Test your program with multiple objects.
'''
Hotel Name: Grand Palace
Customer Name: Rahul
Room Number: 101
Number of Days: 2
Total Bill: 4000

-------------------------

Hotel Name: Grand Palace
Customer Name: Amit
Room Number: 102
Number of Days: 3
Total Bill: 6000

-------------------------

Hotel Name: Grand Palace
Customer Name: Priya
Room Number: 103
Number of Days: 1
Total Bill: 2000

Available Rooms: 17

-------------------------

After Cancelling Booking:

Rahul's booking cancelled successfully!

Available Rooms: 18

-------------------------

After Changing Hotel Name:

Hotel Name: Royal Palace

Available Rooms: 18
'''
'''
class Hotel:
    hotel_name = "Grand Palace"
    total_rooms = 20
    booked_rooms = 0

    def __init__(self,cus_name,room_number,num_days):

        if self.booked_rooms < self.total_rooms:
            self.cus_name=cus_name
            self.room_number=room_number
            self.num_days=num_days
            self.status=1

            Hotel.booked_rooms+=1
            print(f"Booking Successfully!!!")
        else:
            self.status=0
            print(f"Sorry , no rooms are available!!!!")

    def calculate_bill(self):
        if self.status == 1:
            bill = 2000*self.num_days
            return bill
           # print(f"Total bill: {bill}")
        else:
            return 0

    def cancel_booking(self):
        if self.status == 1:
            Hotel.booked_rooms-=1
            self.status=0

            print(f"Booking Cancelled Sucessfully")
        else:
            print("Alraedy Unavailable")
    @classmethod
    def change_hotel_name(cls,new):
        cls.hotel_name=new
    @classmethod
    def available_rooms(cls):
        print(f"Avaialibility of room :{cls.total_rooms-cls.booked_rooms}")
        print()
    def display(self):
        print(f"Hotel Name: {self.hotel_name}")
        print(f"Customer Name: {self.cus_name}")
        print(f"Room Number: {self.room_number}")
        print(f"Number of Days: {self.num_days}")
        print(f"Total Bill: {self.calculate_bill()}")
        print()
        

ob1 = Hotel("Mr Saranjib",10,2)
ob2 = Hotel("Mr Swadhin",11,3)
ob3 = Hotel("Mr Sankar",5,5)


ob1.display()
ob2.display()
ob3.display()

ob1.calculate_bill()
ob2.calculate_bill()
ob3.calculate_bill()


ob1.cancel_booking()
ob2.cancel_booking()
ob3.cancel_booking()

Hotel.change_hotel_name("Hotel chulbuli")
Hotel.available_rooms()

ob1.display()
ob2.display()
ob3.display()
'''
#Q10. School Management System
#Very Hard
#Create a class School.
#Requirements:
#- Class variable school_name = "DAV Public School".
#- Class variable total_students = 0.
#- Class variable total_teachers = 0.
#Create constructors and methods to support two types of objects:
#Student objects:
#- Student name
#- Roll number
#- Marks
#Teacher objects:
#- Teacher name
#- Teacher ID
#- Subject
#Your program should:
#- Maintain separate student and teacher counts.
#- Display student information.
#- Display teacher information.
#- Change school name using a class method.
#- Display total students and teachers using class methods.
'''
class School:
    school_name = "DAV Public School"
    total_students = 0
    total_teachers = 0

    def __init__(self,name,role,roll=0,marks=0,teacher_id=0,sub=""):
        self.name=name
        self.role=role

        if role == 'student':
            self.roll=roll
            self.marks=marks

            School.total_students += 1
        elif role == 'teacher':
            self.teacher_id=teacher_id
            self.sub=sub

            School.total_teachers += 1

    def display(self):
        
  '''  
    

    

    
    
    
        
    































#l=[1,2]
#m=[1,2]
#m.append(m)
#print(m[2][2][0])
#Error
#print(m[2][2][2][2])
#print(m)#[]
#[1,2,[1,2]]
#print(m[2])
#[[1,2]]
#print(m[1])
#print(m)
#[1,2,[...]]
#[1,2,[1,2]]
#m=[1,2]
#m=[1,2,[1,2]]
#[1,2,[....]]
#m=[1,2]
#m.append(m)
#print(m)






























        
        






