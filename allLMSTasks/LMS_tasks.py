                                #    TASK 1

# 1. Think of a real-life problem you encounter daily (like remembering grocery items).
# Write down the steps as if you were programming a solution for it.
# For example, ‘Create a list of items, check each item in the pantry, remove items you already have,’ and so on.
# This task will get you into the habit of breaking down problems into steps



# grocery=["banana","sugar","tomato","paste","soap","egg"]
# items_in_pantry=["tomato","banana"]
# to_purchase=[]

# for i in grocery:
#     if i not in items_in_pantry:
#         to_purchase.append(i)
# print("things to purchase are:",to_purchase)


                        # TASK 3 
# name=input("enter your name:")
# age=int(input("enter your age:"))
# print(f"Hi {name},you are {age} years of old")            


#                      #TASK 4
# 1. "Write a Python program that: Takes two numbers as input from the user.
# Checks if the first number is greater than the second. If True, adds 10 to the first number; otherwise, subtracts 5.
# Finally, print the updated value of the first number                      


# a=int(input("enter the first number:"))
# b=int(input("enter the second number:"))
# if a>b:
#     a+=10
# else:
#     a-=5
# print(a)


        # TASK 8:
# second part:-
# Write a program to check if a number is positive, negative, or zero, using an if-elif-else structure.


# a=int(input("enter a number:"))
# if a>=0:
#     if a==0:
#         print(f"{a} is neither positive nor negative,it is zero")
#     else:
#         print(f"{a} is positive ")
# else:
#     print(f"{a} is negative")




                    #TASK 9 

            # EXERCISE 3:-
#             Multiplication Table Use nested loops to create a multiplication table for numbers 1 to 5.

# list=[1,2,3,4,5]
# for num in range(1,11):
#     print(list*num)


         

"""
                  Task 5:-         

1. Create a program that asks the user for their name, age, and favorite number.
Use type casting to make sure age and number are stored as integers.
Display a message using print() and f-strings that includes their information

"""

# name=str(input("Enter your name : "))
# age=int(input("Enter your age : "))
# favorite_number=int(input("Enter your favorite number : "))
# print(f"My name is {name} and I am {age} years old.My favourite number is {favorite_number}.")




""" 
                     TASK 8:-

 Create a program that asks for a student's score and
 then assigns a grade based on their score using if, elif, and else. 
 If their score is above 95, also congratulate them with a 'High Distinction' message."
Another Exercise: "Write a program to check if a number is positive, negative, or zero, using an if-elif-else structure.


"""
    
# mark=int(input("Enter your mark : "))
# if mark>=90:
#     if mark>=95:
#         print("Congratulations you have 'High Distinction'")
#     else:
#         print("You got A grade")
# elif mark>=80:
#     print("You got B grade")
# elif mark>=70:
#     print("You got C grade")
# else:
#     print("You are failed")       



# number=int(input("Enter the number: "))
# if number==0:
#     print("The number is zero!")
# elif number>0:
#     print(f"{number} is a positive number")
# else:
#     print(f"{number} is a negative number")





"""  1. Exercise 1: Sum of Numbers Write a program to calculate the sum of numbers from 1 to 10 using a for loop """

# sum=0
# for i in range(1,11):
#     sum+=i
# print(f"Sum of numbers is : ",sum)
    
""" 2: Filter Even Numbers Write a program to print only even numbers from a list """
 
# number_list=[1,2,3,4,5,6,7,8,9,22,13,45,67] 
# even_numbers=[]
# for num in number_list:
#     if num%2==0:
#         even_numbers.append(num)
# print(even_numbers)


# number_list=[1,2,3,4,5,6,7,8,9,22,13,45,67] 
# print("Even numbers in the list are:")
# for num in number_list:
#         if num%2==0:
#                 print(num)

"""  Exercise 3: Multiplication Table Use nested loops to create a multiplication table for numbers 1 to 5."""

# for i in range(1,6):
#     for j in range(1,11):
#         mul=i*j
#         print(f" {i} * {j} = {mul}")




""".                     TASK 10

 Exercise 1: Password Validation Write a program that repeatedly asks the user for a password until the correct one
 (python123) is entered. Use else to print a success message when the loop completes.

"""


"""                         using while loop                                     """

# password=input("enter your password: ")
# while password!="python123":
#     print("Incorrect password,try again!")
#     password=input("enter your password again: ")
# else:
#     print("You have successfully logged in")



"""                           using for loop                           """


# correct_password = "python123"

# for attempt in range(3):
#     password = input("Enter your password: ")
#     if password == correct_password:
#         print("You have successfully logged in")
#         break
#     else:
#         print("Incorrect password. Try again.")

# else:
#     print("Too many failed attempts. Access denied.")




""" Exercise 2: Find a Number Write a program that searches for a specific number in a list.
 Use a loop and else to print whether the number was found or not"""


# number_list=[13,45,1,2,5,7,1,115,8,9,0]
# number=int(input("Enter the number: "))

# for num in number_list:
#     if number==num:
#         print(f"{number} is in the list")
#         break
# else:
#         print(f"{number} not found in the list")


""" using for loop and in 


number_list = [13, 45, 1, 2, 5, 7, 1, 115, 8, 9, 0]
number = int(input("Enter the number: "))

if number in number_list:
    print(f"{number} is in the list")
else:
    print(f"{number} not found in the list")

"""


"""                   using while loop         """

# number_list = [13, 45, 1, 2, 5, 7, 1, 115, 8, 9, 0]

# while True:
#     number = int(input("Enter the number: "))
#     if number in number_list:
#         print("found")
#         break
#     else:
#         print("not found, try again")

        
        
"""

 Exercise 3: Simple Guessing Game Write a program where the user has to guess a secret number (e.g., 7).
 If the guess is correct, print a success message. 
 If the loop ends without the correct guess, print a failure message
 
 """

# num=int(input("guess the secret number: "))
# secret_number=7
# while num!=secret_number:
#     print("wrong!,guess again")
#     num=int(input("guess the secret number: "))
# else:
#  print("wow,you guessed it right")




# secret_number=7
# max_try=3


# for attempt in range(max_try):
#     guess=int(input("guess the secret number: "))

#     if guess==secret_number:
#         print("wow,you guessed it right")
#         break
#     else:
#         print("wrong!,guess again")
# else:
#         print("too many attempts,better luck next time! ")



# for i in range(4):
#     for k in range(6):
#         print("*",end=" ")
#     print()



# for i in range(5):
#     for j in range(5):
#         if j==0 or j==4 or i==0 or i==4:
#             print("*",end=" ")
#         else:
#              print(" ",end=" ")
#     print()



# for i in range(5,0,-1):
#     for j in range(1,1+i):
#         print(j,end=" ")
#     print()


# 3. Write a program to print a reverse number pyramid starting from 5.

# rows=5
# for row in range(rows):
#     print(" "*(rows-row-1)+"* "*(row+1))
    
# for row in range(rows):
#     print(" "*(row+1)+"* "*(rows-row-1))


# for row in range(5):
#     for num in range(5,0,-1):
    


# for row in range(5):
#     print(" "*row,end="")
#     for num in range(5,row,-1):
#         print(num,end=" ")
#     print()



# 1. Create a function calculate_total(price, tax=5) that calculates the total cost after adding tax

# def calculate_total(price,tax=5):
#     return price+(5+(tax/100))
# print("Total cost after adding tax : ",calculate_total(100))


# 2. Write a function that modifies a global list by adding new items


# g_list=["anu","manu","sanu",4,6]
# def modify_list():
#     g_list.append("rani")
# modify_list()
# print(g_list)


# 1. Write a recursive function to reverse a string.

# text="Write a recursive function to reverse a string"
# def reverse_string(text):
#     if len(text)==0:
#         return text
#     else:
#         return reverse_string(text[1:]) + text[0]
# print(reverse_string(text))




# . Create a lambda function to find the square of a number

# square=lambda x:x**2
# print(square(5))


# 1. Create a list of 5 of your favorite foods. 
# Use a for loop to print each item with the sentence: ‘I love eating _____.’

# favorite_foods=["mandhi","biriyani","porotta","appam","shawarma"]
# for food in favorite_foods:
#     print(f"I love eating {food}")

# 1. Generate squares of numbers from 1 to 10 using list comprehension

# squares=[x**2 for x in range(1,11)]
# print(squares)

# 2. Extract all vowels from the string 'Python Programming is fun!

# string="Python Programming is fun!"
# vowels=[letter for letter in string if letter in 'aeiou']
# print("vowels in the string are :",vowels)


# for letter in string:
#     if letter in 'aeiou':
#      print(letter)



# num=[]
# for i in range(1,21):
#     num.append(i)
# print(num)

# integer_list=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
# even_numbers=[num for num in range(1,21) if num%2==0]
# print("Even numbers in the list are :",even_numbers)


# even_numbers = list(filter(lambda n: n % 2 == 0, range(1, 21)))
# print(even_numbers)


# pg.1
# message="python programming is fun"
# print(message[0],message[-1])


# pg.2
# message="python programming is fun"
# print("reversed message:",message[::-1])

# pg.3

# count=0
# for i in text:
#     if i=="m":
#         count+=1
# print(count)
      

# pg.4
# message="python programming is fun"
# print("new message:",message.replace(" ","_"))

# for i in message:
#     if i==" ":
#         print("_",end="")
#     else:
#         print(i,end="")

# pg.5
# string=str(input("type the string:"))
# print(string==string[::-1])

# if string==string[::-1]:
#     print(True)
# else:
#     print(False)


# 1. Create a dictionary mapping student names to their grades using zip().

# students=["Fahiz","Abay","Jalal","Anudev"]
# marks=[55,42,70,80]
# print(dict(zip(students,marks)))



# 2. Combine two lists of numbers using zip() and calculate their sum.

# list1=[1,2,3,4,5]
# list2=[6,7,8,9,7]
# combined_list=list(zip(list1,list2))
# print("combined list:",combined_list)
# sum=[(i+j) for i,j in combined_list]
# print("Sums:",sum)

    
# 3. Unzip a zipped object into individual lists.
# zipped_object={'Fahiz': 55, 'Abay': 42, 'Jalal': 70, 'Anudev': 80}
# students,marks=zip(*zipped_object.items())
# students=list(students)
# marks=list(marks)
# print(students)
# print(marks)


# 1. Create a tuple with the names of the days of the week.
#  Access specific elements, slice the tuple, and find the index of 'Wednesday

# days=("monday","tuesday","wednesday","thursday","friday","saturday","sunday")
# print(days[1])     # accessing
# print(days[2:])     # slicing
# print(days.index("wednesday"))       #index position



# 2. Create a set of unique student names from a list.
# Then perform union, intersection, and difference operations on two sets of numbers.
# Finally, check if one set is a subset of another



# (i):-
# students_namelist=["fahiz","abhay","jalal","fahiz","jalal","anudev"]
# unique_names=set(students_namelist)
# print(unique_names)

# (ii):-
# num_set1={2,3,45,6,1,2,5,68}
# num_set2={9,76,43,5,3,6,8,72}

# print("union:",num_set1|num_set2)
# print("intersection:",num_set1 & num_set2)
# print("symmetric difference:",num_set1 - num_set2)

# (iii):-
# num_set1={2,3,45,6,1,2,5,68}
# num_set2={9,76,43,5,3,6,8,72}
# print(num_set1.issubset(num_set2))

# 1. Create a nested list and make a shallow copy. Modify the inner list and observe the changes.
# import copy 
# nested_list=[[1,2,3,4],["anu","manu","sanu"],["apple","banana","jackfruit"]]
# shallow_copy=copy.copy(nested_list)
# shallow_copy[1][1]="rani"
# shallow_copy[2][0]="guava"
# shallow_copy[1].append("chinju")
# shallow_copy.append(["car","bike"])
# print(nested_list)
# print(shallow_copy)

# 2. Write a Python program that prompts the user for input and handles possible errors
#  (e.g., entering a string instead of a number).

# while True:
#     try:
#         a=int(input("enter a number: "))
#         b=int(input("enter a number: "))
#         print("sum = ",a+b)
#         break
#     except:
#         print("Please enter numbers only!")


# 1. Task 1: Open a text file and print its content line by line using a loop.
# Task 2: Count the number of lines in a file.


# with open("personal work/textfile.txt","r")as file:
#     for line in file:
#         print(line.strip())

# count=0
# with open("personal work/textfile.txt","r")as file:
#     for line in file:
#         count+=1
# print("Number of lines=",count)

# 3. Task: Copy an image or binary file from one location to another.


# with open("personal work/images/1.jpeg","rb")as source_image:
#     content=source_image.read()
#     with open("personal work/images/2.jpeg","wb") as destination:
#         destination.write(content)


# 1. Create a Person class with attributes name and age.
#  Then, create an Employee class that inherits from Person and adds employee_id.
#  Override the __init__ method in Employee using super().

# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# class Employee(Person):
#     def __init__(self, name, age,employee_id):
#         super().__init__(name, age)
#         self.employee_id=employee_id
# employee_1=Employee("Fahiz",22,"ID0012")
# print(employee_1.name,employee_1.age,employee_1.employee_id)


        
# 1. Create a BankAccount class with private attributes account_number and balance.
#  Implement: Getter and setter methods to access and modify balance safely.


# class BankAccount:
#     def __init__(self,account_number,balance):
#         self.__account_number=account_number
#         self.__balance=balance

        

# 3. Implement method overriding by creating a Shape class and subclasses Circle and Square.

# class Shape:
#     def draw(self):
#         print("drawing a shape")

# class Circle(Shape):
#     def draw(self):
#         print("drawing a circle")

# class Square(Shape):
#     def draw(self):
#         print("drawing a square")
    
# C = Circle()
# C.draw()

# S = Square()
# S.draw()
    
# 2. Create a Book class with a count attribute and a 
# class method to return the total number of books created


# class Book:
#     count=0
#     def __init__(self,name):
#         self.name=name
#         Book.count+=1
#     @classmethod
#     def total_books(cls):
#             return f"Total Books={cls.count}"
# title1=Book("wings of fire")
# title12=Book("Harry Potter series")
# title3=Book("Game of thrones")
# print(Book.total_books())
        
        
# 2. Task: Create a module with functions to calculate the area of basic shapes (circle, rectangle, triangle).
#  Task: Import the module and use its functions in another script.



# import taskmodule


# print(f"Area of circle = {taskmodule.circle(5)} cm^2")
# print(f"Area of rectangle ={taskmodule.rectangle(5,6)} cm^2")
# print(f"Area of rectangle ={taskmodule.triangle(6,5)} cm^2")

# 3. Task: Create a package math_operations with modules for basic arithmetic operations (add, subtract, multiply, divide). 
# Task: Import and use the package in another script.


# from taskpackage import arithmatic

# print("Sum=",arithmatic.add(10,15))
# print("Substraction=",arithmatic.substract(50,55))
# print("Multiplication=",arithmatic.multiply(34,6))
# print("Division=",arithmatic.divide(50,5))



# 1. Write a Python program that: Uses map() to double numbers in a list.
# Uses filter() to remove odd numbers. Uses reduce() to find the sum of the remaining numbers.



# num_list=[1,4,6,3,7,8]
# print(list(map(lambda x:x*2 ,num_list)))

# even_numbers=(list(filter(lambda x:x % 2 == 0,num_list)))
# print(even_numbers)

# from functools import reduce

# print((reduce(lambda x , y:x + y ,even_numbers)))


# 1. Task 1: Write a program to validate an email address using regex.
# Task 2: Extract all phone numbers from a string. Task 3: Replace all occurrences of a specific word with another word.


# TASK 1:-

# import re

# def email_validation(email):
#     email_pattern = r'^[\w\.-]+@[a-zA-Z]+\.[a-zA-Z]{2,}$'
#     if re.match(email_pattern,email):
#         return "Email validated successully"
#     else:
#         return "Please enter a valid email"


# print(email_validation("username@gmail.com"))
# print(email_validation("username@gm.ail.com"))

# Task 2:-

# import re

# num_pattern = r"\d{10}"
# string="hi there my phone number is 9778128644 and you can also contact me in 9876543210 too"

# print(re.findall(num_pattern,string))

# Task 3:-


# import re

# text = "i am great at communicating in english,but i am not great at communicating in tamil "

# replace = re.sub(r"great","weak",text)
# print(replace)






# task 7:-
# (i):-
# git init
# git add .
# git commit -m "First commit - Added countdown timer project"
# git remote add origin https://github.com/MuhammedFahizM/LMS_Task.git 
# git branch -M main
# git push -u origin main

# (ii):-
# git add count_down_timer.py 
# git commit -m "Updated version of task"
# git push origin main


# (iii):-
# git clone https://github.com/MuhammedFahizM/LMS_Task.git
# cd LMS_Task
# git add.
# git commit -m "Cloned version of task"
# git push origin main






# class BankAccount:
#     def __init__(self, account_number: str, opening_balance: float = 0.0):
#         self.__account_number = str(account_number)
#         self.__balance = 0.0
#         self.balance = opening_balance  # triggers the @balance.setter validation

#     @property
#     def account_number(self) -> str:
#         """Read-only property (no setter provided)."""
#         return self.__account_number

#     @property
#     def balance(self) -> float:
#         """Getter as a property: use like `acct.balance`."""
#         return self.__balance

#     @balance.setter
#     def balance(self, amount: float) -> None:
#         """Setter with validation: use like `acct.balance = 123.45`."""
#         if not isinstance(amount, (int, float)):
#             raise TypeError("Balance must be a number (int or float).")
#         if amount < 0:
#             raise ValueError("Balance cannot be negative.")
#         self.__balance = float(amount)

#     def deposit(self, amount: float) -> None:
#         if not isinstance(amount, (int, float)):
#             raise TypeError("Deposit amount must be a number.")
#         if amount <= 0:
#             raise ValueError("Deposit amount must be positive.")
#         self.__balance += float(amount)

#     def withdraw(self, amount: float) -> None:
#         if not isinstance(amount, (int, float)):
#             raise TypeError("Withdrawal amount must be a number.")
#         if amount <= 0:
#             raise ValueError("Withdrawal amount must be positive.")
#         if amount > self.__balance:
#             raise ValueError("Insufficient funds.")
#         self.__balance -= float(amount)


# acct = BankAccount("IND-002", 300)
# print(acct.balance)     # 300.0
# acct.balance = 1200     # looks like a simple assignment, but runs validation
# print(acct.balance)     # 1200.0






# class BankAccount:
#     def __init__(self, account_number, opening_balance=0.0):
#         self.__account_number = account_number
#         self.__balance = 0.0
#         self.set_balance(opening_balance)

#     def get_balance(self):
#         return self.__balance

#     def set_balance(self, amount):
#         if amount < 0:
#             raise ValueError("Balance cannot be negative.")
#         self.__balance = amount
        

#     def deposit(self, amount):
#         if amount <= 0:
#             raise ValueError("Deposit must be positive.")
#         self.__balance += amount
        

#     def withdraw(self, amount):
#         if amount <= 0:
#             raise ValueError("Withdrawal must be positive.")
#         if amount > self.__balance:
#             raise ValueError("Insufficient funds.")
#         self.__balance -= amount

# account=BankAccount("KLGB001",500)
# print(account.get_balance())

# account.deposit(100)
# print(account.get_balance())

# account.set_balance(1000)
# print(account.get_balance())



# class Matrix:
#     def __init__(self, data):
#         """
#         Initialize the matrix.
#         data should be a list of lists, e.g. [[1, 2], [3, 4]]
#         """
#         self.data = data
#         self.rows = len(data)
#         self.cols = len(data[0])

#     def __mul__(self, other):
#         """
#         Overload * operator to multiply two matrices (self * other).
#         """
#         if self.cols != other.rows:
#             raise ValueError("Matrix dimensions do not match for multiplication.")

#         # Create a result matrix filled with 0s
#         result = [[0 for _ in range(other.cols)] for _ in range(self.rows)]

#         # Matrix multiplication logic
#         for i in range(self.rows):
#             for j in range(other.cols):
#                 for k in range(self.cols):
#                     result[i][j] += self.data[i][k] * other.data[k][j]

#         return Matrix(result)  # return a new Matrix object

#     def __repr__(self):
        
#         return f"{self.data}"


# # -------- TESTING MATRIX MULTIPLICATION --------
# A = Matrix([[1, 2], [3, 4]])
# B = Matrix([[5, 6], [7, 8]])

# C = A * B  # Uses overloaded __mul__
# print("Matrix A:", A)
# print("Matrix B:", B)
# print("A * B =", C)  # Output: [[19, 22], [43, 50]]








# TASK:1:-
# class Matrix:
#     def __init__(self,data):
#         self.data=data

#     def __mul__(self,other):
#         m1=self.data
#         m2=other.data

        
#         if len(m1[0])!=len(m2):
#             raise ValueError ("Cannot do matrix operation for this order of matrix")
        

#         rows=len(m1)
#         cols=len(m2[0])
#         result = [[0 for _ in range(cols)] for _ in range(rows)]


#         for i in range(rows):
#             for j in range(cols):
#                 for k in range(len(m2)):
#                     result[i][j]+=(m1[i][k] * m2[k][j])
                    
#         return Matrix(result)
            

# A=Matrix([[1,2],[3,4]])
# B=Matrix([[5,6],[7,8]])
# C=A*B
# print(C.data)


# TASK:2:-
# class Book:
#     def __init__(self,title,author,pages):
#         self.title=title
#         self.author=author
#         self.pages=pages

#     def __gt__(self,other):
#         book1_pages=self.pages
#         book2_pages=other.pages
#         return self.pages>other.pages

# book1=Book("Title A","Author A",300)
# book2=Book("Title B","Author B",250)

# print(book1>book2)

# if self.pages > other.pages:
        #     return f"{book1_pages} has more number of pages than {book2_pages}"
        # else:
        #     return f"{book2_pages} has more number of pages than {book1_pages}"

# 2. Task 1: Write a program to create a log file that records user activities (e.g., login/logout timestamps).
# Task 2: Append additional data to the same file and check its updated content.



# from datetime import datetime
# current_time=datetime.now()

# time_stamp=current_time.strftime("%Y-%m-%d %H:%M:%S")


# with open("log.txt","w") as log_file:
#     log_file.write(f"{time_stamp} User logged in\n")

# with open("log.txt","a") as logout_file:
#     logout_file.write(f"{time_stamp} User logged out\n")


# with open("log.txt","r") as file:
#     content=file.read()
#     print(content)


        
# 2. Task 1: Create a decorator to log the execution time of a function. 
# Task 2: Write a decorator to check user permissions before executing a function.



# import time

# def my_function():
#     time.sleep(2)
#     print("Function finished ")

# start = time.time()
# my_function()
# end = time.time()

# print(end - start)



# Task 1:-
# import time

# def execution_time(func):
#     def wrapper(*args,**kwargs):
#      start = time.time()
#      func(*args,**kwargs)
#      end = time.time()
#      print("Execution time:",end - start)
     
#     return wrapper


# @execution_time
# def my_function():
#    time.sleep(2)
#    print("Function finished")
# my_function()


# @execution_time
# def add(a,b):
#    return a + b

# print(my_function(10,11))

# 


# task 2:-

# user_role="guest"

# def check_permission(func):
#    def wrapper(*args,**kwargs):
#         if user_role == "admin":
#           func(*args,**kwargs)
#         else:
#             print("permission denied")
      
#    return wrapper


# @check_permission

# def access_right():
#    print("You have full access to the process!")
# access_right()






































