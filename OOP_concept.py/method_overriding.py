                       # method overriding:-

# class parent:
#     def show(self):
#         print("this is a parent class")
# class child(parent):
#     def show(self):
#         print("this is the child class")
# c=child()
# c.show()


             # using super() in inheritance:-

class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
class employee(person):
    def __init__(self, name, age,emp_id):
        super().__init__(name,age)
        self.emp_id=emp_id
e=employee("roshan",25,"E123")
print(e.name,e.age,e.emp_id)        



# class bankaccount:
#     def __init__(self,account_number,balance):
#         self.__account_number=account_number          #private attribute
#         self.__balance=balance                        #private attribute

#     def get_balance(self):
#         return self.__balance
    
#     def deposit(self,amount):
#         self.__balance+=amount
#         print(f"deposited {amount}.new balance: {self.__balance}")
#     def withraw(self,amount):
#         if amount<=self.__balance:
#             self.__balance-=amount
#             print(f"withdrawn {amount}.Remaining balance: {self.__balance}")
#         else:
#             print("insufficient balance!")

# account_details=bankaccount("KLG04014018300",2500)

# account_details.deposit(200)
# account_details.get_balance()
# account_details.withraw(200)
# account_details.get_balance()


















