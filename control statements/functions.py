# def my_function():
#     print("this is an example of function")
# my_function()        #function calling
 


# def sum():
#     print(456+95)
# sum()

  

# def display_message():
#     print("Remaind yourself:if it was easy,everyone would do it")
# display_message()



                # positional arguments:

# def greet(name):
#     print(f"hello,{name}")
# greet("alice")



# def sum(a,b):
#     c=a+b
#     return c
# d=sum(34,55)
# print(d)


# def sum(a,b):
#     a=int(input("enter a number:"))
#     b=int(input("enter a number:"))
    



              # default parameter:


# def greet(name="guest"):
#     print(f"hello,{name}!")
# greet()



            # keyword arguments:
 

# def introduce(name,age):
#     print(f"my name is {name} and i am {age} years of old.")
# introduce(age=25,name="bob")


# def operations(sum,product):
#     print(f,)
# operations()            !!!!!!!!!
    


# def calculate_total(price,tax=5):
#     return price+(price*tax/100)
# print(calculate_total(10))



                #    july 16:

            # return statements in function:

# def square_of_two_numbers(num):
#     return num*num
# print(square_of_two_numbers(4)) 



# def sum_of_two_numbers(num1,num2):
#     return num1+num2
# print(sum_of_two_numbers(12,32))


                 #multiple return values:

# def calculate(a,b):
#     return a+b,a-b
# print(calculate(5,3))



# mark=int(input("enter your mark:"))
# def get_grade(mark):
#     if mark>=90:
#         return "A"
#     elif mark>=80:
#         return "B"
#     elif mark>=70:
#         return "c"
#     else:
#         return "D"
# print(get_grade(mark))


x=10    #global variable
def my_function():
    x=5    #local variable
    print(x)
my_function()
print(x)




# count=0
# def increment():
#     global count
#     count+=1
# increment()
# print(count)


# r=int(input("Enter the radius:"))
# area=3.14*r*r
# def find_area():
#     global area
#     return area
# print(find_area())




# def temperature_conversion(celsius):
#     return (celsius*9/5)+32           #celsius to farenheight
# print(temperature_conversion(55))




# create a function-based sample calculator that adds



# def calculate_area(length,width):
#     """
# this function calculates area of rectangle
# arguments:
# length=input the length of the rectangle
# width=input the width of the rectangle
# returns:
# area of the rectangle
# """
#     return length*width
# print(calculate_area(1,2))