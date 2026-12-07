#####################  MULTI - LEVEL - Inheritance   #######################
'''
- 'n' number of parent class and 'n' number of child classes are present.
- In this inheritance , all the classes will have 'n' number of child classes, which
- is sharing the properties with their child class.

syntax:-
========
class ParentClass1:
        #Attributes
class Childclass1/ParentClass2(ParentClass1):
        #Attribute
class ChildClass2/ParentClass3(parentClass2/ChildClass1):
        #Attribute
.
.
.
class ChildClass N / ParentClasss N+1 (Parent Class N-1/ChildClass N):
        #Attribute
'''
#eg-
'''
class A:
    a=10
    b=20
class B(A):
    c=79
    d=56
class C(B):
    e=90
    f=54
ob = C()
print(ob.a,ob.b,ob.c,ob.d,ob.e,ob.f)
'''
#PART 3: Multilevel Inheritance
#21. Create three classes Grandfather, Father and Son.
#Demonstrate multilevel inheritance and access all three methods using a Son object.
'''
class GrandFather:
    def show1(self):
        print("This is Grandfather class")
class Father(GrandFather):
    def show2(self):
        print("This is Father")
class Son(Father):
    def show3(self):
        print("This is son")
ob=Son()
ob.show1()
ob.show2()
ob.show3()
'''
#22. Create classes Animal, Mammal and Dog.
#Display methods from all three classes using a Dog object.
'''
class Animal:
    def show1(self):
        print("This is main Parent")
class Mammal(Animal):
    def show2(self):
        print("This is the Mammal")
class Dog(Mammal):
    def show3(self):
        print("This is Dog")
ob=Dog()
ob.show1()
ob.show2()
ob.show3()
'''
#23. Create classes Person, Employee and Manager. Display details from all three levels.
'''
class Person:
    def show1(self):
        print("This is person")
class Employee(Person):
    def show2(self):
        print("This is Employee")
class Manager(Employee):
    def show3(self):
        print("This is manager")
ob=Manager()
ob.show1()
ob.show2()
ob.show3()
'''
#24. Create classes Vehicle, Car and ElectricCar. Display information from all three classes.
#25. Create classes LivingThing, Animal and Dog. Demonstrate multilevel inheritance.
#26. Create classes University, College and Student. Display university, college and student details.
'''
class University:
    def disp1(self):
        print("THIS IS ABC UNIVERSITY")
class College(University):
    def disp2(self):
        print("This XYZ college under in ABC university")
class Student(College):
    def disp3(self):
        print("There are 300 students are studied")
ob = Student()
ob.disp1()
ob.disp2()
ob.disp3()
'''
#27. Create classes Company, Department and Employee. Access all methods using an Employee object.
#28. Create classes Device, Computer and Laptop. Display details from each class.
#29. Create classes Shape, Polygon and Rectangle. Display the properties of all three levels.
#30. Create classes Food, VegetarianFood and Fruit. Demonstrate multilevel inheritance.




################       PART 4: Multilevel Inheritance – Constructor Chaining




#Create classes A, B and C. Each class must have a constructor.
#Demonstrate constructor execution order using a C object.
'''
class A:
    def __init__(self):
        print("A class Constructor")
class B(A):
    def __init__(self):
        super().__init__()
        print("B class Constructor")
class C(B):
    def __init__(self):
        super().__init__()
        print("C class Constructor")

ob = C()
'''
#Create classes Grandfather, Father and Son.
#Each constructor must display its class name.
#Use super() to chain constructors.
'''
class GrandFather:
    def __init__(self):
        print("GrandFather")
class Father(GrandFather):
    def __init__(self):
        super().__init__()
        print("Father")
class Son(Father):
    def __init__(self):
        super().__init__()
        print("Son")
ob = Son()
'''
#Create classes Person, Employee and Manager.
#Initialize name, employee ID and department through constructor chaining.
'''
class Person:
    def __init__(self,name):
        self.name=name
class Employee(Person):
    def __init__(self,name,emp_id):
        super().__init__(name)
        self.emp_id=emp_id
class Manager(Employee):
    def __init__(self,name,emp_id,depart):
        super().__init__(name,emp_id)
        self.depart=depart
ob = Manager("Alarjyoti",12345,"Finance")
print(ob.name,ob.emp_id,ob.depart)
'''
#Create classes Vehicle, Car and ElectricCar.
#Initialize brand, model and battery capacity using super().
'''
class Vehicle:
    def __init__(self,brand):
        self.brand=brand
class Car(Vehicle):
    def __init__(self,brand,model):
        super(Car,self).__init__(brand)
        self.model=model
class Electronics(Car):
    def __init__(self,brand,model,battery):
        super().__init__(brand,model)
        self.battery=battery
ob=Electronics("Toyato","Legendre","EV Type")
print(ob.brand,ob.model,ob.battery)
'''
#Create classes University, College and Student.
#Initialize university name, college name and student name through constructors.
#Create classes Animal, Mammal and Dog. Demonstrate constructor chaining and display animal type, mammal type and dog breed.
#Create classes Account, SavingsAccount and PremiumAccount. Initialize account number, interest rate and reward points.
#Create classes Product, ElectronicProduct and Laptop. Initialize product name, warranty and RAM size.
#Create classes Company, Department and Employee. Initialize company name, department name and employee name using constructor chaining.
#Create classes A, B and C. Each class must contain a constructor and a method.
#Demonstrate both constructor and method chaining.
'''
class A:
    def __init__(self):
        print("A Constructor")
    def show1(self):
        print("A mehtod")
class B(A):
    def __init__(self):
        super().__init__()
        print("B constructor")
    def show2(self):
        self.show1()
        print("B method")
class C(B):
    def __init__(self):
        super().__init__()
        print("C Constructor")
    def show3(self):
        self.show2()
        print("C Method")
ob = C()
ob.show3()
'''
#1.Hospital Management System
#Easy
#Create classes Hospital, Doctor and Surgeon.
#Requirements:
#- Hospital: Initialize hospital name.
#- Doctor: Initialize doctor name and specialization.
#- Surgeon: Initialize surgery type.
#- Use super() for constructor chaining.
#- Display all details.
#Expected Output:
#Hospital Name: Apollo Hospital
#Doctor Name: Rahul
#Specialization: Cardiology
#Surgery Type: Heart Surgery
'''
class Hospital:
    def __init__(self,h_name):
        self.h_name=h_name
        
    def disp1(self):
        print("Hospital Name: ",self.h_name)
        
class Doctor(Hospital):
    def __init__(self,h_name,d_name,special):
        super().__init__(h_name)
        self.d_name=d_name
        self.special=special

        
    def disp2(self):
        super().disp1()
        print("Doctor Name: ",self.d_name)
        print("Specialization: ",self.special)
        
class Surgeon(Doctor):
    def __init__(self,h_name,d_name,special,surg):
        super().__init__(h_name,d_name,special)
        self.surg=surg
        
    def disp3(self):
        super().disp2()
        print("Surgery Type: ",self.surg)
            
ob = Surgeon("Apollo Hospital","Rahul","Cardiology","Heart Surgery")
ob.disp3()
'''
#3. Banking Management System
#Easy
#Create classes Bank, Account and SavingsAccount.
#Requirements:
#- Bank: Initialize bank name.
#- Account: Initialize account number and account holder name.
#- SavingsAccount: Initialize minimum balance and interest rate.
#- Use super() to initialize attributes.
#Expected Output:
#Bank Name: SBI
#Account Number: 123456789
#Account Holder: Alarjyoti
#Minimum Balance: 2000
#Interest Rate: 7.5%
'''
class Bank:
    def __init__(self,b_name):
        self.b_name=b_name
    def disp1(self):
        print("Bank Name: ",self.b_name)
class Account(Bank):
    def __init__(self,b_name,ac_no,h_name):
        super().__init__(b_name)
        self.ac_no=ac_no
        self.h_name=h_name
    def disp2(self):
        super().disp1()
        print(f"Account Number: {self.ac_no}")
        print(f"Account Holder: {self.h_name}")
class SavingsAccount(Account):
    def __init__(self,b_name,ac_no,h_name,min_bala,ir):
        super().__init__(b_name,ac_no,h_name)
        self.min_bala=min_bala
        self.ir=ir
    def disp3(self):
        super().disp2()
        print(f"Minimum Balance: {self.min_bala}")
        print(f"Interest Rate: {self.ir}")
ob = SavingsAccount("SBI",1234,"Alarjyoti",15000,8.6)
ob.disp3()
'''
#6. Employee Payroll Management
#Medium
#Create classes Person, Employee and Manager.
#Requirements:
#- Person: Initialize employee name and age.
#- Employee: Initialize employee ID and basic salary.
#- Manager: Initialize department name and bonus.
#- Use constructor chaining.
#- Calculate total salary = Basic Salary + Bonus.
#Expected Output:
#Employee Name: Alarjyoti
#Age: 23
#Employee ID: 101
#Basic Salary: 40000
#Department: IT
#Bonus: 10000
#Total Salary: 50000
'''
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def disp1(self):
        print(f"Employee Name: {self.name}")
        print(f"Age : {self.age}")
class Employee(Person):
    def __init__(self,name,age,emp_id,bs):
        super().__init__(name,age)
        self.emp_id=emp_id
        self.bs=bs
    def disp2(self):
        super().disp1()
        print(f"Employee ID: {self.emp_id}")
        print(f"Basic Salary: {self.bs}")
class Manager(Employee):
    def __init__(self,name,age,emp_id,bs,dep_name,bonous):
        super().__init__(name,age,emp_id,bs)
        self.dep_name=dep_name
        self.bonous=bonous
    def disp3(self):
        super().disp2()
        total = self.bs+self.bonous
        print(f"Department: {self.dep_name}")
        print(f"Bonus: {self.bonous}")
        print(f"Total Salary: {total}")

ob = Manager("Alarjyoti",23,101,40000,"IT",10000)

ob.disp3()
'''
#8. University Examination System
#Medium-Hard
#Create classes University, Student and Exam.
#Requirements:
#- University: Initialize university name.
#- Student: Initialize student name and roll number.
#- Exam: Initialize subject name and marks.
#- Use constructor chaining.
#- If marks are 40 or above, display Pass; otherwise, Fail.
#Expected Output:
#University Name: BPUT
#Student Name: Alarjyoti
#Roll Number: 101
#Subject: Python
#Marks: 85
#Result: Pass
'''
class University:
    def __init__(self,u_name):
        self.u_name=u_name
    def disp1(self):
        print(f"University Name: {self.u_name}")
class Student(University):
    def __init__(self,u_name,s_name,roll):
        super().__init__(u_name)
        self.s_name=s_name
        self.roll=roll
    def disp2(self):
        super().disp1()
        print(f"Student Name: {self.s_name}")
        print(f"Roll no: {self.roll}")
class Exam(Student):
    def __init__(self,u_name,s_name,roll,mark):
        super().__init__(u_name,s_name,roll)
        self.mark=mark
    def disp3(self):
        super().disp2()
        if self.mark > 40:
            print("Pass")
        else:
            print("fail")

ob = Exam("BPUT","Alarjyoti",101,86)
ob.disp3()
'''
#9. Food Delivery Application
#Hard
#Create classes Application, Restaurant and FoodOrder.
#Requirements:
#- Application: Initialize application name.
#- Restaurant: Initialize restaurant name and location.
#- FoodOrder: Initialize food item, quantity and price.
#- Use super() for constructor chaining.
#- Calculate total bill = Quantity × Price.
#Expected Output:
#Application Name: Swiggy
#Restaurant Name: Paradise Biryani
#Location: Hyderabad
#Food Item: Chicken Biryani
#Quantity: 2
#Price: 250
#Total Bill: 500
'''
class Application:
    def __init__(self,ap_name):
        self.ap_name=ap_name
    def disp1(self):
        print(f"Application Name: {self.ap_name}")
class Restaurant(Application):
    def __init__(self,ap_name,rest_name,loc):
        super().__init__(ap_name)
        self.rest_name=rest_name
        self.loc=loc
    def disp2(self):
        super().disp1()
        print(f"Restaurant Name: {self.rest_name}")
        print(f"Location: {self.loc}")
class FoodOrder(Restaurant):
    def __init__(self,ap_name,rest_name,loc,food,quan,price):
        super().__init__(ap_name,rest_name,loc)
        self.food=food
        self.quan=quan
        self.price=price
    def disp3(self):
        super().disp2()
        total=self.quan*self.price
        print(f"Food Item: {self.food}")
        print(f"Quantity: {self.quan}")
        print(f"Price: {self.price}")
        print(f"Total Bill: {total}")
        
ob = FoodOrder("Swiggy","Paradise Biryani","Hyderabad","Chicken Biryani",2,250)
ob.disp3()
'''















