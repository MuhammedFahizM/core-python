"""      PROJECT 1  : FUNCTION BASED CALCULATOR :-
                                                                            """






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


