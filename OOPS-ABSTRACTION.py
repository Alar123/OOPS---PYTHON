######################################## 2.Pillar -   Abstraction     ######################################
'''
Hiding the internal implementation and focousing on the procedure.

- abc --> abstract base classes (module)
- ABC --> Abstract Base Class(class)

@abstractmethod - This will help to prevent the data

1). Concrete Class:- A normal class without abstraction
2). Abstract Class:- A class which contains atleast one abstract method
3). Abstract method:- A method which will hide the data / process /implemenattaion

class Vehicle:
        gears='manual' #Concrete class
Synatx:
=======
from abc import ABC,abstractmethod
class ClassName1(ABC):    #abstract class
         #attributes / properties
         @abstractmethod
         def method_name(): #abstarct method
             pass

class ClassName2(ClassName1): #Concrete class
         #attributes/properties

concrete class
==============
- It is normal class without abstraction.
- It may contain any method except abstract method
- object can be created.

Abstract class
==============
- It is class which contains abstract method.
- It will contain only abstract method.
- object cannot be created.
'''
#eg:-
'''
from abc import ABC,abstractmethod

class Vehicle(ABC):
    rules="Driver should wear always seat belt"

    @abstractmethod
    def mechanism(self):
        pass
class Car(Vehicle):
    def mechanism(self):
        print(f"Working will be based on the condition of vehicle")

ob = Car()
ob.mechanism()
'''
#Note- For a class, there might be more than one abstract method, but the properties
#of method will be over-ridden by concrete class method.

#eg-
'''
from abc import ABC,abstractmethod
class Human(ABC):
    @abstractmethod
    def speak():
        pass
    @abstractmethod
    def walk():
        pass
    @abstractmethod
    def swim():
        pass
class Fish(Human):
    def swim(self):
        print("They will swim")
    def walk(self):
        pass
    def speak(self):
        pass

ob = Fish()
ob.swim()
ob.walk()
ob.speak()
'''
############################################################################################
#21. Online Payment Application                                                           ##
#Create an abstract class Payment with an abstract method process_payment().              ##
#Implement it in UPIPayment, CardPayment and NetBankingPayment.                           ##
############################################################################################
### (OR) ###
#Q21. Online Payment Application
#Create an abstract class Payment with an abstract method process_payment().
#- Payment: Initialize amount and transaction_id.
#- UPIPayment: Initialize upi_id.
#- CardPayment: Initialize card_holder_name and card_type.
#- NetBankingPayment: Initialize bank_name and account_holder_name.
#Requirements:
#1. Use abstraction and inheritance.
#2. Use constructors and super().
#3. Override process_payment() in all child classes.
#4. Display payment details and payment success messages.
#5. Create objects for all three child classes and call their methods.
#Expected Output
#========== UPI PAYMENT ==========
#Transaction ID: TXN101
#Amount: 2000
#UPI ID: alar@upi
#UPI Payment Successful!

#========== CARD PAYMENT ==========
#Transaction ID: TXN102
#Amount: 3000
#Card Holder Name: Rahul
#Card Type: Credit Card
#Card Payment Successful!

#========== NET BANKING PAYMENT ==========
#Transaction ID: TXN103
#Amount: 5000
#Bank Name: SBI
#Account Holder Name: Rahul
#Net Banking Payment Successful!
'''
from abc import ABC,abstractmethod

class Payment(ABC):
    def __init__(self):
        self.amount=int(input("Enter amount:"))
        self.tr_id=input("Enter Transaction id:")
    @abstractmethod
    def process_payment(self):
        print(f"Amount:{self.amount}")
        print(f"Transaction ID:{self.tr_id}")
    
class UPIPayment(Payment):
    def __init__(self):
        #super().__init__()
        self.upi_id=input("Enter UPI id:")
    def process_payment(self):
        #super().process_payment()
        print(f"UPI id:{self.upi_id}")
class CardPayment(Payment):
    def __init__(self):
        #super().__init__()
        self.card_holder_name=input("Enter card holder name:")
        self.card_type=input("Enter card card type:")
    def process_payment(self):
       # super().process_payment()
        print(f"card Holder Name:{self.card_holder_name}")
        print(f"Card Type:{self.card_type}")

class NetBankingPayment(Payment):
    def __init__(self):
        #super().__init__()
        self.bank_name=input("Enter Bank Name:")
        self.account_holder_name=input("Enter holder name:")
    def process_payment(self):
        #super().process_payment()
        print(f"Bank Name:{self.bank_name}")
        print(f"Account Holder Name:{self.account_holder_name}")

ob1 = UPIPayment()
ob2 = CardPayment()
ob3 = NetBankingPayment()
print("==========UPI Payemnt===========")
ob1.process_payment()
print("Payemnt Syccessfully!")
print()
print("=========Card Payment==========")
ob2.process_payment()
print("Payemnt Syccessfully!")
print()
print("============NetBAnking Payment============")
ob3.process_payment()
print("Payemnt Syccessfully!")
'''
#22. Ticket Booking System
#Create an abstract class Ticket with abstract methods book_ticket() and cancel_ticket().
#Implement them in BusTicket, TrainTicket and FlightTicket.
#########   OR
#Q22. Ticket Booking System – Abstraction
#Create an abstract class Ticket with abstract methods book_ticket() and cancel_ticket().
#- Ticket: Initialize ticket_id, passenger_name and ticket_price.
#- BusTicket: Initialize bus_name and seat_number.
#- TrainTicket: Initialize train_name and coach_type.
#- FlightTicket: Initialize airline_name and flight_number.
#Requirements:
#1. Use abstraction and inheritance.
#2. Use constructors and super().
#3. Implement book_ticket() and cancel_ticket() in all child classes.
#4. Display ticket details and booking/cancellation confirmation messages.
#5. Create objects for all three child classes and call both methods.
'''
========== BUS TICKET ==========
Ticket ID: BUS101
Passenger Name: Rahul
Ticket Price: 1200
Bus Name: Volvo Express
Seat Number: 15
Bus Ticket Booked Successfully!
Bus Ticket Cancelled Successfully!

========== TRAIN TICKET ==========
Ticket ID: TRN102
Passenger Name: Priya
Ticket Price: 1500
Train Name: Rajdhani Express
Coach Type: AC
Train Ticket Booked Successfully!
Train Ticket Cancelled Successfully!

========== FLIGHT TICKET ==========
Ticket ID: FLT103
Passenger Name: Alarjyoti
Ticket Price: 5500
Airline Name: IndiGo
Flight Number: 6E201
Flight Ticket Booked Successfully!
Flight Ticket Cancelled Successfully!
'''
'''
from abc import ABC,abstractmethod

class Ticket(ABC):
    def __init__(self):
        self.ticket_id=input("Enter tocket id")
        self.passenger_name=input("Enter passenger name:")
        self.ticket_price=int(input("Enter ticket price:"))
    @abstractmethod
    def book_ticket(self):
        print(f"Ticket ID:{self.ticket_id}")
        print(f"Passenger Name : {self.passenger_name}")
        print(f"ticket_price : {self.ticket_price}")
    @abstractmethod
    def cancel_ticket(self):
        pass
class BusTicket(Ticket):
    def __init__(self):
        super().__init__()
        self.bus_name=input("Enter BUS name:")
        self.seat_num=int(input("Enter Seat number:"))
    def book_ticket(self):
        super().book_ticket()
        print(f"Bus name:{self.bus_name}")
        print(f"Seat number:{self.seat_num}")
        print("Bus Ticket Booked Successfully!")
    def cancel_ticket(self):
        print("Bus Ticket Cancelled Successfully!")

class TrainTicket(Ticket):
    def __init__(self):
        super().__init__()
        self.train_name=input("Enter train name:")
        self.coach_type=input("Enter coach type:")
    def book_ticket(self):
        super().book_ticket()
        print(f"Train Name:{self.train_name}")
        print(f"Coach Type:{self.coach_type}")
        print("Train Ticket Booked Successfully!")
    def cancel_ticket(self):
        super().cancel_ticket()
        print("Train Ticket Cancelled Successfully!")
class FlightTicket(Ticket):
    def __init__(self):
        super().__init__()
        self.ar_name=input("Enter Airline Name:")
        self.Flight_num=input("Enter Flight name:")
    def book_ticket(self):
        super().book_ticket()
        print(f"Airline Name:{self.ar_name}")
        print(f"Flight number:{self.Flight_num}")
        print("Flight Ticket Booked Successfully!")

    def cancel_ticket(self):
        super().cancel_ticket()
        print("Flight Ticket Cancelled Successfully!")

ob1 = BusTicket()
ob2 = TrainTicket()
ob3 = FlightTicket()
print("=========BUS STATUS============")
ob1.book_ticket()
ob1.cancel_ticket()
print()
print("===========TRAIN STATUS==========")
ob2.book_ticket()
ob2.cancel_ticket()
print()
print("=========FLIGHT STATUS=======")
ob3.book_ticket()
ob3.cancel_ticket()
'''




        
 


















#23. Smart Home System
#Create an abstract class SmartDevice with abstract methods turn_on() and turn_off().
#Implement them in SmartLight, SmartFan and SmartAC.

#24. Employee Attendance System
#Create an abstract class Attendance with an abstract method calculate_attendance().
#Implement different attendance calculations for FullTimeEmployee and PartTimeEmployee.

#25. Food Ordering System
#Create an abstract class FoodItem with an abstract method calculate_price().
#Implement it in Pizza, Burger and Sandwich.


















