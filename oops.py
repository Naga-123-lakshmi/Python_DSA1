#Encapsulation
# class A:
#     def __init__(self,name,age,gender):#constructor
#         self.name=name
#         self.age=age
#         self.gender=gender
#     def display(self):
#         print(self.__name)
#         print(self._age)
#         print(self.gender)
#     def setage(self,age):
#         self.__age=age

# a1=A("lucky",20,"female")
# print(a1.display())
# a1.setage(22)
# print(a1.dispaly())
######Abstraction################################
# from abc import ABC,abstractmethod
# class BankAccount(ABC):
#     def __init__(self,balance):
#         self.__balance=balance
#     def deposit(self,amount):
#         self.__balance+=amount
#     def withdraw(self,amount):
#         self.__balance-=amount
#     def getBalance(self):
#         return self.__balance
#     @abstractmethod
#     def interestcalc(self):
#         pass
# class SavingAccount(BankAccount):
#     def interestcalc(self):
#         return self.__balance*0.05
############POLYMORPHISM###########################
class Animal:
    print("Animal sound")
class Dog(Animal):
    def sound(self):
        print("Woof")
class Cat(Animal):
    def sound(self):
        print("Meow")
