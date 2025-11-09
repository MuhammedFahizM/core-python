# # create a function-based simple calculator that adds, subtracts, multiplies, or divides two numbers based on user input


print("==========================FUNCTION BASED CALCULATOR==========================")


a=int(input("enter the first number: "))
b=int(input("enter the second  number: "))


print("""
CHOOSE YOUR OPERATOR:-
---------------------- 
             
1=Addition
2=Substraction
3=Multiplication
4=Division
5=Modulus
6=Exponential
7=Floor division
""")


choice=int(input("Enter your choice: "))

def calculator(a,b,choice):
    if choice==1:
        return a+b
    elif choice==2:
        return a-b
    elif choice==3:
        return a*b
    elif choice==4:
        if b!=0:
            return a/b
        else:
            return "Can't divide by zero!"
    elif choice==5:
        return a%b
    elif choice==6:
        return a**b
    elif choice==7:
        return a//b
    else:
        return "Invalid choice!"



result=calculator(a,b,choice)
print("Your answer is :",result)


# print("Your answer is :",calculator(a,b,choice))

# print(calculator(a,b,choice))








    #   ? generate squares of numbers from 1 to 10 using list comprehension 

# squares=[x**2 for x in range(1,11)]
# print(squares)


    #   ? Extract all vovels from the string "Python programmin is fun"

# string="python programming is fun"
# for char in string:
#     if char in 'aeiou':
#         print(char)

# vowels=[char for char in "python programming is fun" if char in 'aeiou']
# print(vowels)




        # ?filter out even numbers from 1-20
# even_numbers=[i for i in range(1,20) if i%2==0]
# print(even_numbers)

# num=[i**2 if i%2==0 else i**3 for i in range(10,20)]    #syntax: result=[expr1 if condition1 else expr2 
#                                                                         for item in iterable]
# print(num)


        #  ?Extract the first and last character of a string
# string="Python programming is fun"
# print(string[0])
# print(string[-1])

        #   ? Reverse of a string
# string="Python programming is fun"

# print(len(string))

# print(string[-1:-26:-1])


             # ?count occureneces of a specific character


# string="Python programming is fun"
# for char in string:
#     count=string.count(char)
#     print(f"count of {char} is:",count)


        #    ? replace spaces with underscore:-

# string="Python programming is fun"
# a=string.split()
# print("_".join(string))

           # ? check if a string is palindrome:-
# string="Python programming is fun"
# if string==string[-1::-1]:
#       print(f"{string} is palindrome")
# else:
#       print(f"{string} is not palindrome")






